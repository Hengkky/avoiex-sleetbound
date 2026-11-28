<div align="center">
  <img src="docs/hero.svg" alt="Avoiex Sleetbound" width="100%">
</div>

# Avoiex // Sleetbound

<div align="center">
  <strong>One visual language. From the first frame of boot to the last line in your terminal.</strong>
  <br><br>
  <a href="https://github.com/Hengkky/avoiex-sleetbound/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/Hengkky/avoiex-sleetbound/validate.yml?branch=main&amp;style=flat-square&amp;label=build&amp;color=70c8cf" alt="Build status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-a8cae6?style=flat-square" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/platform-Arch%20Linux-9cd7d2?style=flat-square" alt="Arch Linux">
</div>

## What is this?

**Avoiex Sleetbound** is a complete icy-teal visual theme for a Hyprland desktop.
Instead of collecting unrelated color schemes, it carries one consistent look
through the boot menu, desktop shell, terminal, system monitor, prompt, system
info, and coding interface.

It is a **theme pack and dotfiles collection**, not a Linux distribution and not
a replacement for your current setup. Install only the pieces you want, keep
your existing keybinds and workflow, and restore the previous files from an
automatic backup whenever needed.

The visual system is built around deep blue-black surfaces, icy steel-blue
borders, restrained teal signals, transparent glass, and quiet motion. The goal
is cinematic atmosphere without sacrificing readability.

## The full visual path

| Layer | What Sleetbound changes |
| --- | --- |
| **Boot** | GRUB layout, generated landscape treatment, font, and selection style |
| **Login helper** | Tool for building smoother continuous SDDM video loops |
| **Desktop** | DMS palette, glass surfaces, launcher, bar, popups, and Hyprland borders |
| **Terminal** | Kitty glass colors, Starship prompt, btop, and Fastfetch identity |
| **Code** | Transparent OpenCode theme with matching syntax, diff, and feedback colors |

## Preview

This is a clean Kitty showcase of the public Avoiex palette and component map.
It uses the actual repository theme, but intentionally contains no personal
wallpaper, chat history, or machine-specific data:

![Avoiex Sleetbound toolchain showcase](docs/screenshots/avoiex-toolchain.png)

The abstract header above is the project identity. The screenshot makes the
stack easier to understand at a glance: one palette carried from boot, through
login and the desktop shell, into terminal, monitoring, and code.

## Component gallery

These media-free previews show what each integration is responsible for. They
are rendered from the repository palette and configuration semantics, so they
stay safe to publish and do not pretend to be exact screenshots of every
application version. The Kitty showcase above is the real themed terminal;
these cards explain the rest of the system at a glance.

<table>
  <tr>
    <td align="center"><img src="docs/screenshots/tools/dms.svg" alt="DMS preview" width="100%"><br><strong>DMS</strong><br><sub>Bar, launcher, controls, and glass surfaces</sub></td>
    <td align="center"><img src="docs/screenshots/tools/kitty.svg" alt="Kitty preview" width="100%"><br><strong>Kitty</strong><br><sub>Terminal, cursor, tabs, and ANSI palette</sub></td>
    <td align="center"><img src="docs/screenshots/tools/opencode.svg" alt="OpenCode preview" width="100%"><br><strong>OpenCode</strong><br><sub>Syntax, diff, and coding surfaces</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screenshots/tools/btop.svg" alt="btop preview" width="100%"><br><strong>btop</strong><br><sub>Graphs, process states, and readable feedback</sub></td>
    <td align="center"><img src="docs/screenshots/tools/starship.svg" alt="Starship preview" width="100%"><br><strong>Starship</strong><br><sub>Prompt, branch, and installer status</sub></td>
    <td align="center"><img src="docs/screenshots/tools/fastfetch.svg" alt="Fastfetch preview" width="100%"><br><strong>Fastfetch</strong><br><sub>System identity and palette mark</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screenshots/tools/hyprland.svg" alt="Hyprland preview" width="100%"><br><strong>Hyprland</strong><br><sub>Focus borders, gaps, and workspaces</sub></td>
    <td align="center"><img src="docs/screenshots/tools/grub.svg" alt="GRUB preview" width="100%"><br><strong>GRUB</strong><br><sub>Boot menu layout and selection state</sub></td>
    <td align="center"><img src="docs/screenshots/tools/sddm-helper.svg" alt="SDDM helper preview" width="100%"><br><strong>SDDM helper</strong><br><sub>Login composition and loop-builder concept</sub></td>
  </tr>
</table>

Regenerate the safe gallery after changing the palette or component map:

```bash
python3 scripts/render-previews.py
```

## Tools at a glance

| Layer | Tool | Role in Sleetbound | Repository entry point |
| --- | --- | --- | --- |
| Boot | **GRUB** | Menu layout, landscape treatment, font, and selection states | [`themes/grub/`](themes/grub/) |
| Login | **SDDM + FFmpeg** | Helper for building a longer, smoother login video loop | [`tools/extend-sddm-loop.sh`](tools/extend-sddm-loop.sh) |
| Desktop shell | **DMS** | Bar, launcher, popups, widgets, and shared color surfaces | [`configs/dms/`](configs/dms/) |
| Compositor | **Hyprland** | Icy borders and compositor-side window styling | [`configs/hypr/`](configs/hypr/) |
| Terminal | **Kitty** | Glass terminal, cursor, borders, tabs, and ANSI palette | [`configs/kitty/avoiex-sleet.conf`](configs/kitty/avoiex-sleet.conf) |
| Prompt | **Starship** | Matching shell prompt and status accents | [`configs/starship/starship.toml`](configs/starship/starship.toml) |
| Monitor | **btop** | System monitor colors and readable state feedback | [`configs/btop/themes/avoiex-sleet.theme`](configs/btop/themes/avoiex-sleet.theme) |
| System identity | **Fastfetch** | Logo/portrait treatment and system information colors | [`configs/fastfetch/`](configs/fastfetch/) |
| Code | **OpenCode** | Editor chrome, syntax, diff, and feedback colors | [`configs/opencode/themes/avoiex-sleet.json`](configs/opencode/themes/avoiex-sleet.json) |
| Automation | **Bash + Python** | Backup-aware installers, restore flow, audits, and asset generation | [`scripts/`](scripts/) |

The project is a theme pack for an existing Arch Linux + Hyprland setup. It is
not a distribution, window manager, login manager, or replacement for any of
the tools above.

## Why use it?

- **Cohesive:** every component uses the same intentional palette.
- **Selective:** install one component or the complete user-level stack.
- **Safe:** replaced files are backed up and restore scripts are included.
- **Portable:** personal paths, credentials, device settings, and private media are excluded.
- **Media-conscious:** bring your own licensed wallpaper instead of receiving mystery assets.

## Palette

| Role | Color |
| --- | --- |
| Background | `#071015` |
| Surface | `#10191E` |
| Primary | `#9CD7D2` |
| Secondary | `#A8CAE6` |
| Teal accent | `#70C8CF` |
| Foreground | `#EAF4F6` |
| Muted | `#71868E` |
| Error | `#FF8A9A` |

Machine-readable versions live in [`palette/`](palette/).

## Repository contents

- DMS dark/light custom theme and an optional glass-settings overlay.
- Kitty glass palette with `0.25` background opacity.
- Transparent OpenCode theme.
- btop, Starship, Fastfetch, and Hyprland color overrides.
- GRUB theme layout plus generators for the background, font, and selection assets.
- A stream builder that avoids Qt5 end-of-media stutter in SDDM.
- Backup-aware user config installer and restore scripts.

If you are new to ricing, start with the user-level installer below. GRUB and
SDDM tooling are separate because they need extra care and, for GRUB, root access.

## Quick start

Install selected user-level components:

```bash
./scripts/install-user.sh dms kitty opencode btop starship fastfetch hypr
```

Or install every user-level component:

```bash
./scripts/install-user.sh --all
```

Apply the optional DMS glass settings without replacing the existing bar/widget
layout:

```bash
./scripts/apply-dms-settings.py
dms restart
```

Restore the latest user-level backup:

```bash
./scripts/restore-user.sh
```

## Activation notes

- Kitty: add `include avoiex-sleet.conf` to `~/.config/kitty/kitty.conf`.
- OpenCode: select `avoiex-sleet` in the OpenCode config or theme picker.
- btop: set `color_theme = "avoiex-sleet"`.
- Starship: ensure the shell initializes Starship normally.
- Hyprland: load `~/.config/hypr/avoiex-borders.lua` after generated DMS colors.
- Fastfetch: Kitty image protocol is expected for the bundled portrait mark.

## GRUB

The repository intentionally does not redistribute a third-party wallpaper.
Provide a landscape image you are allowed to use, then build the theme assets:

```bash
./themes/grub/prepare.sh /path/to/landscape.jpg
sudo ./themes/grub/install.sh
```

The installer backs up `/etc/default/grub` and `grub.cfg`, installs into
`/boot/grub/themes/avoiex-sleetbound`, and does not reboot.

Restore with:

```bash
sudo ./themes/grub/restore.sh
```

## SDDM loop tool

The customized SDDM QML and media are not distributed here because the direct
upstream theme has no declared license and the artwork rights are separate.
For a legally obtained short seamless loop, create a continuous 12-copy stream:

```bash
./tools/extend-sddm-loop.sh short-loop.mp4 extended-loop.mp4 12
```

This delays Qt5's hard decoder restart from every visual loop to the end of the
extended stream.

## Safety

- Installers back up files before replacing them.
- No script restarts SDDM or reboots the machine.
- Personal paths, credentials, logs, and machine backups are excluded.
- Run `./scripts/audit.sh` before publishing changes.

## Credits and licensing

See [`NOTICE.md`](NOTICE.md) for upstream and artwork notes. Repository-authored
configuration and scripts are licensed under the MIT License. Third-party works
are not relicensed by this repository.
