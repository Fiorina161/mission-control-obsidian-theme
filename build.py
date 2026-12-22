#!/usr/bin/env python3
"""Generate the VS Code and iTerm2 themes from the colours in theme.css."""
import json
import plistlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RED_LAMP, GREEN, LAMP_TEXT = "#f8452e", "#6fe08a", "#14120a"
CLOCK = "#050706"
CLEAR = "#00000000"

PALETTE = {
    "light": dict(
        screen="#f3eedc", alt="#e9e3cd", ink="#1d211f", muted="#47504b", faint="#6f766f",
        head="#14332c", link="#14548a", select="#f5b4a8", accent="#1f6b54",
        enamel="#a9b7a9", enamel_dark="#8a9a8d", bezel="#2a302d", rule="#c9c5ae",
        red="#ac2a1e", orange="#a45008", yellow="#806200", green="#247038",
        cyan="#0e6a70", blue="#1c588c", purple="#6a4492", pink="#a43464",
        ansi=["#1d211f", "#ac2a1e", "#247038", "#806200", "#1c588c", "#6a4492", "#0e6a70", "#6b716b",
              "#565e59", "#c0392b", "#2b8043", "#8f6e00", "#2469a5", "#7d55a8", "#127d84", "#7d837d"],
    ),
    "dark": dict(
        screen="#0a0f10", alt="#121a1b", ink="#cfe3de", muted="#9bb3ae", faint="#6b827e",
        head="#f4fffc", link="#7fd3e6", select="#2c5259", accent=RED_LAMP,
        enamel="#3d4b45", enamel_dark="#2c3833", bezel="#070908", rule="#27332f",
        red="#ff6f5c", orange="#ff9e42", yellow="#facc54", green="#70d682",
        cyan="#6ed0d6", blue="#7ab2ec", purple="#bea0e8", pink="#f08eb6",
        ansi=["#3d4b45", "#ff6f5c", "#70d682", "#facc54", "#7ab2ec", "#bea0e8", "#6ed0d6", "#cfe3de",
              "#6b827e", "#ff9484", "#96e8a4", "#ffdc80", "#a0cbf5", "#d3bdf2", "#98e2e6", "#f4fffc"],
    ),
}


# ---------- VS Code ----------

def vscode_theme(mode):
    p = PALETTE[mode]
    screen, alt, ink, muted, faint = p["screen"], p["alt"], p["ink"], p["muted"], p["faint"]
    enamel, deep, bezel, rule = p["enamel"], p["enamel_dark"], p["bezel"], p["rule"]
    accent, select = p["accent"], p["select"]
    hover = ink + "14"

    colors = {
        "foreground": ink, "descriptionForeground": muted, "disabledForeground": faint,
        "errorForeground": p["red"], "icon.foreground": muted, "focusBorder": accent,
        "widget.border": bezel, "widget.shadow": "#00000040", "selection.background": select,
        "textLink.foreground": p["link"], "textLink.activeForeground": p["link"],
        "textBlockQuote.background": alt, "textBlockQuote.border": enamel,
        "textCodeBlock.background": alt, "textPreformat.foreground": ink,
        "sash.hoverBorder": accent,

        "editor.background": screen, "editor.foreground": ink,
        "editorLineNumber.foreground": faint, "editorLineNumber.activeForeground": accent,
        "editorCursor.foreground": accent,
        "editor.selectionBackground": select,
        "editor.inactiveSelectionBackground": select + "99",
        "editor.selectionHighlightBackground": select + "80",
        "editor.findMatchBackground": RED_LAMP + "66", "editor.findMatchHighlightBackground": RED_LAMP + "33",
        "editor.lineHighlightBackground": ink + "0a", "editor.lineHighlightBorder": CLEAR,
        "editorIndentGuide.background1": rule, "editorIndentGuide.activeBackground1": faint,
        "editorRuler.foreground": rule, "editorWhitespace.foreground": faint + "66",
        "editorBracketMatch.background": select, "editorBracketMatch.border": accent,
        "editorBracketHighlight.foreground1": muted,
        "editorBracketHighlight.foreground2": p["cyan"],
        "editorBracketHighlight.foreground3": p["yellow"],
        "editorGutter.addedBackground": p["green"], "editorGutter.modifiedBackground": p["blue"],
        "editorGutter.deletedBackground": p["red"],
        "editorError.foreground": p["red"], "editorWarning.foreground": p["orange"],
        "editorInfo.foreground": p["blue"],
        "editorWidget.background": alt, "editorWidget.border": enamel,
        "editorHoverWidget.background": alt, "editorHoverWidget.border": enamel,
        "editorSuggestWidget.background": alt, "editorSuggestWidget.border": enamel,
        "editorSuggestWidget.selectedBackground": select, "editorSuggestWidget.selectedForeground": ink,
        "editorStickyScroll.background": screen,
        "diffEditor.insertedTextBackground": p["green"] + "22",
        "diffEditor.removedTextBackground": p["red"] + "22",
        "peekView.border": enamel, "peekViewEditor.background": alt,
        "peekViewResult.background": alt, "peekViewTitle.background": alt,

        # Console enamel frame with lit pushbutton tabs
        "titleBar.activeBackground": deep, "titleBar.activeForeground": ink,
        "titleBar.inactiveBackground": deep, "titleBar.inactiveForeground": muted,
        "titleBar.border": bezel,
        "commandCenter.background": screen, "commandCenter.foreground": ink,
        "commandCenter.border": bezel,
        "activityBar.background": enamel, "activityBar.foreground": ink,
        "activityBar.inactiveForeground": ink + "99", "activityBar.border": bezel,
        "activityBar.activeBorder": RED_LAMP,
        "activityBarBadge.background": RED_LAMP, "activityBarBadge.foreground": LAMP_TEXT,
        "badge.background": RED_LAMP, "badge.foreground": LAMP_TEXT,
        "editorGroup.border": bezel,
        "editorGroupHeader.tabsBackground": enamel, "editorGroupHeader.tabsBorder": bezel,
        "tab.activeBackground": RED_LAMP, "tab.activeForeground": LAMP_TEXT,
        "tab.unfocusedActiveBackground": RED_LAMP + "b3", "tab.unfocusedActiveForeground": LAMP_TEXT,
        "tab.inactiveBackground": deep, "tab.inactiveForeground": ink,
        "tab.unfocusedInactiveBackground": deep, "tab.unfocusedInactiveForeground": ink,
        "tab.border": bezel,
        # VS Code's newer layout reads these for the lit tab
        "modernEditorTab.activeBackground": RED_LAMP,
        "modernEditorTab.activeForeground": LAMP_TEXT,
        "breadcrumb.background": screen, "breadcrumb.foreground": muted,
        "breadcrumb.focusForeground": ink,
        "sideBar.background": alt, "sideBar.foreground": ink, "sideBar.border": bezel,
        "sideBarTitle.foreground": muted,
        "sideBarSectionHeader.background": enamel, "sideBarSectionHeader.foreground": ink,
        "sideBarSectionHeader.border": bezel,

        # Mission clock
        "statusBar.background": CLOCK, "statusBar.foreground": RED_LAMP, "statusBar.border": enamel,
        "statusBar.noFolderBackground": CLOCK, "statusBar.noFolderForeground": RED_LAMP,
        "statusBar.debuggingBackground": "#8c2318", "statusBar.debuggingForeground": "#ffffff",
        "statusBarItem.remoteBackground": RED_LAMP, "statusBarItem.remoteForeground": LAMP_TEXT,

        "list.activeSelectionBackground": select, "list.activeSelectionForeground": ink,
        "list.inactiveSelectionBackground": ink + "24", "list.hoverBackground": hover,
        "list.highlightForeground": accent, "tree.indentGuidesStroke": rule,
        "input.background": screen, "input.foreground": ink, "input.border": enamel,
        "input.placeholderForeground": faint,
        "dropdown.background": screen, "dropdown.border": enamel,
        "checkbox.background": screen, "checkbox.border": enamel,
        "button.background": RED_LAMP, "button.foreground": LAMP_TEXT,
        "button.secondaryBackground": enamel, "button.secondaryForeground": ink,
        "quickInput.background": alt, "quickInputList.focusBackground": select,
        "quickInputList.focusForeground": ink, "pickerGroup.border": enamel,
        "menu.background": alt, "menu.foreground": ink, "menu.border": enamel,
        "menu.selectionBackground": select, "menu.selectionForeground": ink,
        "notifications.background": alt, "notifications.border": enamel,
        "scrollbarSlider.background": faint + "44",
        "scrollbarSlider.hoverBackground": faint + "66",
        "scrollbarSlider.activeBackground": faint + "88",

        "panel.background": screen, "panel.border": enamel,
        "panelTitle.activeForeground": ink, "panelTitle.inactiveForeground": muted,
        "panelTitle.activeBorder": RED_LAMP,
        "terminal.background": screen, "terminal.foreground": ink,
        "terminalCursor.foreground": accent, "terminal.selectionBackground": select,

        "gitDecoration.addedResourceForeground": p["green"],
        "gitDecoration.untrackedResourceForeground": p["green"],
        "gitDecoration.modifiedResourceForeground": p["blue"],
        "gitDecoration.deletedResourceForeground": p["red"],
        "gitDecoration.conflictingResourceForeground": p["orange"],
        "gitDecoration.ignoredResourceForeground": faint,
    }
    names = ("Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White")
    for i, name in enumerate(names):
        colors[f"terminal.ansi{name}"] = p["ansi"][i]
        colors[f"terminal.ansiBright{name}"] = p["ansi"][i + 8]

    def token(scopes, colour=None, style=None):
        settings = {}
        if colour:
            settings["foreground"] = colour
        if style:
            settings["fontStyle"] = style
        return {"scope": scopes, "settings": settings}

    tokens = [
        token(["comment", "punctuation.definition.comment"], faint, "italic"),
        token(["keyword", "storage", "storage.type", "storage.modifier"], p["pink"]),
        token(["keyword.operator", "punctuation", "meta.brace"], muted),
        token(["string", "string punctuation"], p["green"]),
        token(["constant", "constant.numeric", "constant.language", "constant.character.escape"], p["orange"]),
        token(["entity.name.function", "support.function"], p["yellow"]),
        token(["entity.name.type", "entity.name.class", "support.type", "support.class",
               "entity.other.inherited-class"], p["cyan"]),
        token(["variable", "meta.definition.variable"], ink),
        token(["variable.parameter"], ink, "italic"),
        token(["support.type.property-name", "meta.object-literal.key", "entity.name.tag"], p["blue"]),
        token(["entity.other.attribute-name"], p["yellow"]),
        token(["markup.heading", "entity.name.section"], p["head"], "bold"),
        token(["markup.bold"], None, "bold"),
        token(["markup.italic"], None, "italic"),
        token(["markup.quote"], muted),
        token(["markup.inline.raw", "markup.fenced_code"], p["cyan"]),
        token(["markup.underline.link"], p["link"]),
        token(["markup.inserted"], p["green"]),
        token(["markup.deleted"], p["red"]),
        token(["markup.changed"], p["orange"]),
        token(["invalid"], p["red"]),
    ]
    return {"name": f"Mission Control {mode.title()}", "type": mode,
            "semanticHighlighting": True, "colors": colors, "tokenColors": tokens}


def build_vscode():
    base = ROOT / "vscode"
    (base / "themes").mkdir(parents=True, exist_ok=True)
    for mode in PALETTE:
        target = base / "themes" / f"mission-control-{mode}-color-theme.json"
        target.write_text(json.dumps(vscode_theme(mode), indent=2) + "\n")

    package = json.loads((base / "package.json").read_text())
    manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Language="en-US" Id="{package['name']}" Version="{package['version']}" Publisher="{package['publisher']}"/>
    <DisplayName>{package['displayName']}</DisplayName>
    <Description>{package['description']}</Description>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
  <Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json"/></Assets>
</PackageManifest>
"""
    types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="json" ContentType="application/json"/>
  <Default Extension="vsixmanifest" ContentType="text/xml"/>
</Types>
"""
    (ROOT / "dist").mkdir(exist_ok=True)
    with zipfile.ZipFile(ROOT / "dist" / "mission-control-theme.vsix", "w", zipfile.ZIP_DEFLATED) as vsix:
        vsix.writestr("[Content_Types].xml", types)
        vsix.writestr("extension.vsixmanifest", manifest)
        for file in [base / "package.json", *sorted((base / "themes").glob("*.json"))]:
            vsix.write(file, f"extension/{file.relative_to(base)}")


# ---------- iTerm2 ----------

def iterm_colours(mode):
    p = PALETTE[mode]

    def colour(value):
        r, g, b = (int(value[i:i + 2], 16) / 255 for i in (1, 3, 5))
        return {"Color Space": "sRGB", "Red Component": r, "Green Component": g,
                "Blue Component": b, "Alpha Component": 1.0}

    named = {f"Ansi {i} Color": value for i, value in enumerate(p["ansi"])}
    named.update({
        "Background Color": p["screen"],
        "Foreground Color": p["ink"],
        "Bold Color": p["head"],
        "Cursor Color": p["accent"],
        "Cursor Text Color": p["screen"],
        "Cursor Guide Color": p["alt"],
        "Selection Color": p["select"],
        "Selected Text Color": p["ink"],
        "Link Color": p["link"],
        "Badge Color": p["accent"],
        "Tab Color": p["enamel"],
    })
    return {key: colour(value) for key, value in named.items()}


def build_iterm():
    base = ROOT / "iterm2"
    both = dict(iterm_colours("light"))  # unsuffixed keys: used without separate modes
    for mode in PALETTE:
        colours = iterm_colours(mode)
        (base / f"Mission Control {mode.title()}.itermcolors").write_bytes(plistlib.dumps(colours))
        both.update({f"{key} ({mode.title()})": value for key, value in colours.items()})
    (base / "Mission Control.itermcolors").write_bytes(plistlib.dumps(both))


if __name__ == "__main__":
    build_vscode()
    build_iterm()
