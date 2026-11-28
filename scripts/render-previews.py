#!/usr/bin/env python3
"""Render safe, media-free component previews for the README gallery."""

from __future__ import annotations

import html
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "screenshots" / "tools"

BG = "#071015"
DEEP = "#05090c"
SURFACE = "#10191e"
RAISED = "#172329"
HIGH = "#203038"
PRIMARY = "#9cd7d2"
SECONDARY = "#a8cae6"
ACCENT = "#70c8cf"
TEXT = "#eaf4f6"
MUTED = "#71868e"
GREEN = "#9bc49a"
YELLOW = "#e7c786"
RED = "#ed7182"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def t(x: int, y: int, value: str, size: int = 18, color: str = TEXT, weight: str = "400") -> str:
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{esc(value)}</text>'


def rect(x: int, y: int, width: int, height: int, fill: str, stroke: str = "none", radius: int = 0) -> str:
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>'


def line(x1: int, y1: int, x2: int, y2: int, color: str = HIGH, width: int = 1) -> str:
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>'


def circle(cx: int, cy: int, radius: int, fill: str) -> str:
    return f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="{fill}"/>'


def shell(title: str, subtitle: str, body: str, accent: str = ACCENT) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" viewBox="0 0 1200 700" role="img" aria-labelledby="title desc">
<title id="title">{esc(title)} preview</title><desc id="desc">{esc(subtitle)}</desc>
<rect width="1200" height="700" fill="{BG}"/>
<rect x="24" y="24" width="1152" height="652" rx="16" fill="{DEEP}" stroke="{SECONDARY}" stroke-opacity="0.65" stroke-width="2"/>
<circle cx="52" cy="51" r="6" fill="{RED}"/><circle cx="73" cy="51" r="6" fill="{YELLOW}"/><circle cx="94" cy="51" r="6" fill="{GREEN}"/>
{t(126, 58, title.upper(), 16, accent, "700")}
{t(960, 58, "AVOIEX / SLEETBOUND", 12, MUTED)}
{line(42, 82, 1158, 82, HIGH)}
{body}
</svg>
'''


def dms() -> str:
    body = [
        rect(42, 108, 1116, 42, SURFACE, HIGH, 8),
        t(63, 135, "AVOIEX", 16, PRIMARY, "700"),
        t(164, 135, "1  2  3", 14, MUTED),
        rect(212, 119, 108, 21, PRIMARY, "none", 10), t(231, 135, "workspace", 11, DEEP),
        t(830, 135, "12:18 PM   SAT 28", 13, TEXT), t(1045, 135, "63%   91%", 13, SECONDARY),
        rect(72, 190, 390, 390, SURFACE, HIGH, 12), t(98, 228, "COMMAND CENTER", 13, PRIMARY, "700"),
        t(98, 268, "Your desktop, in one signal.", 25, TEXT, "700"), t(98, 302, "Launchers, controls, and quiet glass surfaces.", 13, MUTED),
        rect(98, 350, 338, 58, RAISED, HIGH, 8), t(120, 386, "Search applications...", 14, MUTED),
        rect(98, 432, 156, 104, HIGH, "none", 8), t(120, 470, "NETWORK", 11, MUTED), t(120, 506, "CONNECTED", 17, GREEN, "700"),
        rect(272, 432, 164, 104, HIGH, "none", 8), t(294, 470, "AUDIO", 11, MUTED), t(294, 506, "JA11 / 25%", 17, PRIMARY, "700"),
        rect(500, 190, 618, 390, SURFACE, HIGH, 12), t(532, 228, "DMS / GLASS DESKTOP", 13, PRIMARY, "700"),
        rect(532, 256, 554, 112, RAISED, "none", 8), t(564, 298, "WELCOME BACK", 12, MUTED), t(564, 337, "A little clarity.", 30, TEXT, "700"),
        rect(532, 400, 264, 136, HIGH, "none", 8), t(558, 436, "NOTIFICATIONS", 11, MUTED), t(558, 477, "No new alerts", 19, TEXT),
        rect(822, 400, 264, 136, HIGH, "none", 8), t(848, 436, "SYSTEM", 11, MUTED), t(848, 477, "calm / ready", 19, GREEN, "700"),
    ]
    return shell("DMS", "Desktop shell preview with bar, launcher, controls, and glass surfaces.", "".join(body), PRIMARY)


def kitty() -> str:
    body = [
        rect(58, 112, 1084, 45, RAISED, HIGH, 8), t(92, 141, "1  kitty / avoiex-sleet", 14, TEXT), t(1010, 141, "↗", 20, PRIMARY),
        t(92, 206, "studio", 15, PRIMARY, "700"), t(154, 206, "at", 14, MUTED), t(184, 206, "sleetbound", 15, SECONDARY, "700"),
        t(92, 254, ">", 21, PRIMARY, "700"), t(126, 254, "fastfetch --config avoiex", 18, TEXT),
        t(92, 312, "AVOIEX  SLEETBOUND", 30, TEXT, "700"), t(92, 344, "one visual language / one quiet signal", 15, MUTED),
        line(92, 374, 1100, 374, HIGH), t(92, 418, "background", 15, MUTED), t(290, 418, "#071015", 15, TEXT),
        t(92, 458, "primary", 15, MUTED), rect(290, 439, 86, 26, PRIMARY), t(400, 458, "#9CD7D2", 15, PRIMARY),
        t(92, 498, "secondary", 15, MUTED), rect(290, 479, 86, 26, SECONDARY), t(400, 498, "#A8CAE6", 15, SECONDARY),
        t(92, 538, "accent", 15, MUTED), rect(290, 519, 86, 26, ACCENT), t(400, 538, "#70C8CF", 15, ACCENT),
        t(92, 610, ">", 21, PRIMARY, "700"), rect(126, 592, 10, 24, PRIMARY),
    ]
    return shell("Kitty", "Glass terminal preview using the repository ANSI palette and cursor colors.", "".join(body), PRIMARY)


def opencode() -> str:
    body = [
        rect(52, 106, 260, 548, SURFACE, HIGH, 8), t(76, 142, "EXPLORER", 12, MUTED, "700"),
        t(78, 190, "SLEETBOUND", 15, PRIMARY, "700"), t(92, 228, "README.md", 14, TEXT), t(92, 266, "palette/", 14, SECONDARY), t(108, 304, "avoiex-sleet.json", 13, MUTED),
        t(92, 344, "configs/", 14, SECONDARY), t(108, 382, "kitty/", 13, MUTED), t(108, 420, "hypr/", 13, MUTED), t(108, 458, "dms/", 13, MUTED),
        rect(340, 106, 808, 548, SURFACE, HIGH, 8), t(370, 142, "palette/avoiex-sleet.json", 13, MUTED),
        line(370, 166, 1118, 166, HIGH),
        *[t(370, y, f"{index:02d}", 13, MUTED) for index, y in enumerate(range(208, 568, 36), 1)],
        t(426, 208, "{", 16, TEXT), t(426, 244, '  "name": "Avoiex Sleet",', 16, PRIMARY), t(426, 280, '  "background": "#071015",', 16, SECONDARY),
        t(426, 316, '  "primary": "#9CD7D2",', 16, ACCENT), t(426, 352, '  "secondary": "#A8CAE6",', 16, SECONDARY), t(426, 388, '  "accent": "#70C8CF",', 16, PRIMARY),
        t(426, 424, '  "readability": "high",', 16, GREEN), t(426, 460, '  "motion": "quiet",', 16, YELLOW), t(426, 496, '  "surfaces": "glass"', 16, TEXT), t(426, 532, "}", 16, TEXT),
        rect(370, 588, 748, 42, RAISED, "none", 6), t(390, 615, "saved / theme valid / contrast pass", 13, GREEN, "700"),
    ]
    return shell("OpenCode", "Transparent coding interface preview with matching syntax and feedback colors.", "".join(body), SECONDARY)


def btop() -> str:
    body = [
        t(64, 130, "btop / AVOIEX SLEET", 17, PRIMARY, "700"), t(938, 130, "cpu 12%", 14, GREEN), t(1034, 130, "mem 63%", 14, SECONDARY),
        rect(62, 164, 516, 220, SURFACE, HIGH, 8), t(84, 198, "CPU", 13, MUTED, "700"), t(482, 198, "12.4%", 15, PRIMARY, "700"),
        line(84, 336, 554, 336, HIGH),
        '<polyline points="84,316 120,300 154,315 190,258 226,286 262,250 298,270 334,226 370,246 406,205 442,232 478,195 514,216 550,184" fill="none" stroke="' + PRIMARY + '" stroke-width="4"/>',
        rect(620, 164, 516, 220, SURFACE, HIGH, 8), t(642, 198, "MEMORY", 13, MUTED, "700"), t(1040, 198, "8.1 / 16 GiB", 15, SECONDARY, "700"),
        line(642, 336, 1112, 336, HIGH),
        '<polyline points="642,292 682,300 722,272 762,288 802,258 842,270 882,240 922,250 962,225 1002,242 1042,210 1082,228 1112,204" fill="none" stroke="' + SECONDARY + '" stroke-width="4"/>',
        rect(62, 414, 1074, 214, SURFACE, HIGH, 8), t(84, 448, "PROCESSES", 13, MUTED, "700"),
        t(84, 490, "PID   COMMAND                 CPU     MEM     STATE", 13, MUTED),
        t(84, 526, "1421  dms                     3.1%    420M    running", 14, TEXT), t(84, 562, "1561  kitty                   1.8%    210M    running", 14, PRIMARY),
        t(84, 598, "2108  hyprland                0.9%    190M    running", 14, SECONDARY),
    ]
    return shell("btop", "System monitor preview with icy graphs, readable states, and matching surfaces.", "".join(body), GREEN)


def starship() -> str:
    body = [
        rect(64, 112, 1072, 512, SURFACE, HIGH, 8), t(94, 156, "starship / prompt preview", 14, MUTED),
        t(94, 224, "~/Projects/avoiex-sleetbound", 25, TEXT, "700"),
        t(94, 270, "main", 15, SECONDARY, "700"), t(174, 270, "+2", 15, GREEN), t(224, 270, " 󰘬", 16, ACCENT),
        t(94, 336, "❯", 25, PRIMARY, "700"), t(140, 336, "git status --short", 20, TEXT),
        t(94, 384, "clean working tree", 16, GREEN),
        line(94, 424, 1098, 424, HIGH),
        t(94, 472, "❯", 25, PRIMARY, "700"), t(140, 472, "./scripts/install-user.sh --all", 20, TEXT),
        t(94, 518, "backup created", 16, GREEN), t(290, 518, "restore available", 16, SECONDARY),
        t(94, 584, "Avoiex / Sleetbound", 14, MUTED), t(900, 584, "safe by default", 14, YELLOW),
    ]
    return shell("Starship", "Shell prompt preview with branch, status, and safe installer feedback.", "".join(body), PRIMARY)


def fastfetch() -> str:
    body = [
        t(72, 150, "   /\\      AVOIEX", 22, PRIMARY, "700"), t(72, 186, "  /  \\     SLEETBOUND", 22, SECONDARY, "700"), t(72, 222, " /____\\    system identity", 22, ACCENT, "700"),
        t(72, 258, "/      \\", 22, PRIMARY, "700"),
        line(72, 292, 1128, 292, HIGH),
        t(72, 340, "OS", 14, PRIMARY, "700"), t(220, 340, "Arch Linux x86_64", 16, TEXT),
        t(72, 380, "WM", 14, PRIMARY, "700"), t(220, 380, "Hyprland", 16, TEXT),
        t(72, 420, "TERM", 14, PRIMARY, "700"), t(220, 420, "kitty", 16, TEXT),
        t(72, 460, "THEME", 14, PRIMARY, "700"), t(220, 460, "Avoiex Sleetbound", 16, SECONDARY),
        t(72, 500, "PALETTE", 14, PRIMARY, "700"), t(220, 500, "icy teal / steel blue", 16, ACCENT),
        t(72, 560, "████  ████  ████  ████  ████  ████", 22, PRIMARY),
    ]
    return shell("Fastfetch", "System identity preview using the Avoiex mark and shared terminal colors.", "".join(body), ACCENT)


def hyprland() -> str:
    body = [
        rect(62, 112, 1076, 46, SURFACE, HIGH, 8), t(88, 141, "1", 14, DEEP, "700"), rect(78, 123, 28, 24, PRIMARY, "none", 5), t(142, 141, "2", 14, MUTED), t(178, 141, "3", 14, MUTED), t(970, 141, "gaps  /  borders  /  focus", 13, MUTED),
        rect(84, 204, 480, 318, SURFACE, PRIMARY, 10), t(112, 242, "kitty", 14, PRIMARY, "700"), t(112, 286, "> fastfetch", 20, TEXT), t(112, 328, "Avoiex Sleetbound", 25, SECONDARY, "700"), t(112, 366, "focused / icy border / glass", 14, MUTED),
        rect(612, 204, 470, 190, RAISED, SECONDARY, 10), t(642, 242, "OpenCode", 14, SECONDARY, "700"), t(642, 288, "theme preview", 24, TEXT, "700"), t(642, 328, "quiet motion / clear focus", 14, MUTED),
        rect(612, 424, 470, 98, HIGH, ACCENT, 10), t(642, 462, "btop", 14, ACCENT, "700"), t(642, 500, "system monitor", 14, TEXT),
        t(84, 592, "Avoiex borders keep focus visible without shouting.", 15, MUTED),
    ]
    return shell("Hyprland", "Compositor preview showing focus borders, workspaces, gaps, and glass windows.", "".join(body), SECONDARY)


def grub() -> str:
    body = [
        rect(66, 112, 1068, 512, "#09151c", SECONDARY, 0),
        t(112, 176, "氷雨の旅路", 32, TEXT, "700"), t(114, 214, "AVOIEX / SLEETBOUND", 14, PRIMARY),
        line(112, 250, 1054, 250, HIGH), t(114, 294, "SELECT A DESTINATION", 14, SECONDARY),
        rect(106, 334, 610, 58, "#123c40", PRIMARY, 0), rect(106, 334, 10, 58, PRIMARY), t(144, 371, "A", 20, TEXT, "700"), t(190, 371, "ARCH LINUX", 20, TEXT),
        t(144, 438, "W", 20, SECONDARY), t(190, 438, "WINDOWS BOOT MANAGER", 20, TEXT), t(144, 504, ">", 20, SECONDARY), t(190, 504, "UEFI FIRMWARE SETTINGS", 20, TEXT),
        line(112, 548, 1054, 548, HIGH), t(114, 588, "UP / DOWN select   ENTER boot", 13, MUTED), t(900, 588, "SLEETBOUND", 13, PRIMARY),
    ]
    return shell("GRUB", "Boot menu preview using the Avoiex layout, selection state, and icy contrast.", "".join(body), PRIMARY)


def sddm() -> str:
    body = [
        rect(66, 112, 1068, 512, "#0a1117", HIGH, 0),
        t(494, 202, "ようこそ", 30, TEXT), t(484, 246, "01:03 PM", 34, TEXT, "700"), t(470, 278, "Avoiex / Sleetbound", 14, MUTED),
        rect(402, 326, 396, 44, "none", SECONDARY, 22), t(450, 354, "username", 15, TEXT), rect(402, 390, 396, 44, "none", SECONDARY, 22), t(450, 418, "password", 15, TEXT),
        rect(402, 458, 396, 46, ACCENT, "none", 23), t(558, 488, "Login", 17, DEEP, "700"), t(478, 548, "Session: Hyprland", 14, TEXT),
        rect(96, 578, 410, 10, HIGH, "none", 5), rect(96, 578, 210, 10, PRIMARY, "none", 5), t(96, 610, "extended loop", 13, PRIMARY), t(930, 610, "12x stream", 13, SECONDARY),
    ]
    return shell("SDDM helper", "Login preview and media-loop helper concept, without redistributing third-party artwork.", "".join(body), ACCENT)


PREVIEWS = {
    "dms.svg": dms,
    "kitty.svg": kitty,
    "opencode.svg": opencode,
    "btop.svg": btop,
    "starship.svg": starship,
    "fastfetch.svg": fastfetch,
    "hyprland.svg": hyprland,
    "grub.svg": grub,
    "sddm-helper.svg": sddm,
}


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for filename, renderer in PREVIEWS.items():
        (OUTPUT / filename).write_text(renderer(), encoding="utf-8")
    print(f"rendered {len(PREVIEWS)} previews in {OUTPUT}")


if __name__ == "__main__":
    main()
