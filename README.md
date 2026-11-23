<div align="center">
  <img src="docs/hero.svg" alt="Avoiex Sleetbound" width="100%">
</div>

# Avoiex // Sleetbound

A cohesive icy-teal rice for Hyprland: DMS, Kitty, OpenCode, btop,
Fastfetch, Starship, GRUB, and companion tooling for SDDM video loops.

The visual system is built around deep blue-black surfaces, icy steel-blue
borders, restrained teal accents, transparent terminals, and quiet motion.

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

## Included

- DMS dark/light custom theme and an optional glass-settings overlay.
- Kitty glass palette with `0.25` background opacity.
- Transparent OpenCode theme.
- btop, Starship, Fastfetch, and Hyprland color overrides.
- GRUB theme layout plus generators for the background, font, and selection assets.
- A stream builder that avoids Qt5 end-of-media stutter in SDDM.
- Backup-aware user config installer and restore scripts.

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
