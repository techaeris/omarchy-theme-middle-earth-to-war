<div align="center">

<img src="assets/hero.webp" alt="Middle Earth: To War! Theme for Omarchy 4.6+ Hero Banner" width="100%" />

# Middle Earth: To War! for Omarchy

**A Riddermark & War of the Last Alliance dark desktop theme featuring 20 gilded battle chronicle plates by Dogan Ural for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-d9a441?style=for-the-badge&labelColor=101410)](https://omarchy.org/)
[![Mode: Dark](https://img.shields.io/badge/Mode-Dark-faf4e4?style=for-the-badge&labelColor=101410)](#color-palette--riddermark-contrast-matrix)
[![Hyprland](https://img.shields.io/badge/Hyprland-Gold%20%E2%86%92%20Green%2045%C2%B0-5fa85a?style=for-the-badge&labelColor=101410)](https://hyprland.org/)
[![Cursors](https://img.shields.io/badge/Cursors-Riddermark-f0c465?style=for-the-badge&labelColor=101410)](#custom-cursor-pack--riddermark)
[![License: MIT](https://img.shields.io/badge/License-MIT-75b8a8?style=for-the-badge&labelColor=101410)](LICENSE)
[![More Themes](https://img.shields.io/badge/Techaeris-Omarchy%20Themes-b38867?style=for-the-badge&labelColor=101410)](https://techaeris.com/omarchy-themes-github/)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-middle-earth-to-war
```

</div>

---

## Overview

**Middle Earth: To War!** (`middle-earth-to-war`) brings the warm gilded heraldry of **Rohan** and the epic chronicle of **The War of the Last Alliance** to **Omarchy 4.6+**. Anchored on **Deep Riddermark Pine-Charcoal** (`#101410`) and **Shadowed Valley** (`#0a0d0a`) surfaces with **Warm Cream / Parchment** (`#e8dec6`) and **Ivory Banner** (`#faf4e4`) typography, the palette pairs **Rohan Burnished Gold** (`#d9a441` / `#f0c465`), **Plains of Rohan Green** (`#5fa85a` / `#7ecc76`), **Forge Ember** (`#c95b3c` / `#e67855`), **Elven Steel Blue** (`#6e90b3` / `#8eb2d6`), **Horse-Lord Bronze** (`#b38867` / `#cf9f7c`), and **Misty Valley Sage** (`#75b8a8` / `#95d4c5`)—validated via `omarchy agent look theme` (`problems: none`).

> **20 Battle Chronicle Plates (Artwork by Dogan Ural):** Every wallpaper in [`backgrounds/`](backgrounds/) frames one of **Dogan Ural's** 20 portrait plates (*"Battles of Middle-earth — Chapter I: The War of the Last Alliance"*) at native `2880x1800` (16:10) WebP (`-quality 82`, stripped metadata) with strict 1:2 aspect containment (zero cropping or distortion), rich Rohan forest green (`#1f3324` / `#18291d`) outer fields, gilded gold borders, balanced chronicle & heraldic hanging banners, and visible `ART BY DOGAN URAL` attribution. **The MIT License does NOT apply to Dogan Ural's artwork** (see [`CREDITS.md`](CREDITS.md) and [`LICENSE`](LICENSE)).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` gilded active window borders (`#d9a441` → `#f0c465` → `#5fa85a`), Weathered Timber inactive borders (`#1f241c`), **Foot**, **Ghostty**, **Alacritty**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard lighting directly via Omarchy's template engine.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the bar, launcher, Omarchy menu, notifications, OSD, polkit prompts, background picker, and lockscreen with Deep Pine-Charcoal, Shadowed Valley, Gilded Bronze Wash selection (`#3a331d`), and Rohan Gold / Plains Green accents.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Rohan Gold / Plains Green / Misty Sage / Forge Ember telemetry graphs for `btop`, matching Chromium/Helium chrome (`16,20,16`), and `Yaru-yellow` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + [`hooks/60-gtk-css-sync`](hooks/60-gtk-css-sync)):** Cohesive `#101410` views, `#0a0d0a` sidebars & headerbars, `#3a331d` selection highlights, and Burnished Gold / Plains Green accents across GTK 3 & GTK 4 apps.
- **File Managers (Strata & Flea):** Live Omarchy sync plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **20 Rohan-Framed `2880x1800` Chronicle Wallpapers ([`backgrounds/`](backgrounds/)):** All 20 portrait plates by **Dogan Ural** preserved at exact 1:2 aspect ratio inside gilded Rohan forest green banner triptychs, cleanly regenerable via [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh).
- **Custom Cursor Pack ([`cursors/Riddermark/`](cursors/Riddermark/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 entries & symlinks) + native SVG Hyprcursor (`24` `.hlc` archives) featuring a sharp Pine-Charcoal / Ivory / Rohan Gold geometric spearhead pointer and an **8-frame rotating gilded sun/ring spinner**, backed by pre-flight visibility verification and safe `Adwaita` fallback in [`install.sh`](install.sh).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/RohanCenter.qml`](lock-designs/RohanCenter.qml) & [`lock-designs/RohanBanner.qml`](lock-designs/RohanBanner.qml)):** Centered gilded plaque with Ivory Banner serif clock (`RohanCenter.qml`) and asymmetric left-aligned hanging-banner HUD with gold border spine (`RohanBanner.qml`).
- **Fastfetch Telemetry Layout ([`fastfetch/`](fastfetch/)):** Rohan sun & spear emblem ASCII ([`fastfetch/to-war.txt`](fastfetch/to-war.txt)) paired with golds, creams, and greens system telemetry ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)).
- **Custom ASCII Screensaver ([`screensaver/to-war.txt`](screensaver/to-war.txt)):** Zero-wrap `68×20` UTF-8 block-art gilded banner/helm emblem with tracked-out `MIDDLE EARTH • TO WAR!` wordmark for `omarchy-screensaver` / `tte`.
- **Self-Contained Discord / Vencord Theme ([`vencord.theme.css`](vencord.theme.css)):** Full Riddermark palette mapped for Vencord, Vesktop, and BetterDiscord with zero external `@import` dependencies.

---

## Desktop Showcase

<div align="center">
  <img src="preview.png" alt="Middle Earth: To War! Desktop Showcase" width="100%" />
  <br />
  <em>Omarchy 4.6 desktop featuring Hero Plate 01 (<code>01-war-of-the-last-alliance.webp</code>), 45° gilded active window border, themed shell bar, Riddermark Fastfetch telemetry, and Rohan ANSI palette swatches</em>
</div>

---

## Color Palette — Riddermark Contrast Matrix

All foreground and semantic accent colors are validated against **Deep Riddermark Pine-Charcoal** (`#101410`) via `omarchy agent look theme` (`problems: none`). Body typography achieves **13.89:1 / 16.93:1 (WCAG AAA)**.

| Role | Name | Hex | Contrast on `#101410` |
| :--- | :--- | :---: | :---: |
| Background (`color0`) | Deep Riddermark Pine-Charcoal | `#101410` | — |
| Dark / Secondary Surface | Shadowed Valley | `#0a0d0a` | — |
| Raised Surface (`color8`) | Weathered Timber & Iron | `#1f241c` | — |
| Selection Background | Gilded Bronze Wash | `#3a331d` | `11.44:1` (`#faf4e4` on sel) |
| Foreground (`color7`) | Warm Cream / Parchment | `#e8dec6` | `13.89:1` (AAA) |
| Bright Foreground (`color15`) | Ivory Banner | `#faf4e4` | `16.93:1` (AAA) |
| Muted / Dark Foreground | Aged Stone | `#8e8a78` | `5.36:1` (AA) |
| Gold / Accent (`color3` / `color11`) | Rohan Burnished Gold | `#d9a441` / `#f0c465` | `8.27:1` / `11.32:1` (AAA) |
| Bright Green (`color2` / `color10`) | Plains of Rohan / Elven Cloak | `#5fa85a` / `#7ecc76` | `6.41:1` (AA) / `9.55:1` (AAA) |
| Forge Ember (`color1` / `color9`) | War Banner / Ember | `#c95b3c` / `#e67855` | `4.47:1` / `6.36:1` (AA) |
| Steel Blue (`color4` / `color12`) | Elven Steel / Dagorlad Sky | `#6e90b3` / `#8eb2d6` | `5.58:1` (AA) / `8.40:1` (AAA) |
| Bronze / Brass (`color5` / `color13`) | Horse-Lord Leather & Trim | `#b38867` / `#cf9f7c` | `5.87:1` (AA) / `7.88:1` (AAA) |
| Pale Sage / Cyan (`color6` / `color14`) | Misty Valley | `#75b8a8` / `#95d4c5` | `8.13:1` / `11.07:1` (AAA) |
| Hyprland Active Border | Gilded Gradient (`45deg`) | `#d9a441` → `#f0c465` → `#5fa85a` | — |

---

## 20-Plate Chronicle Gallery (`2880x1800` WebP • Artwork by Dogan Ural)

All **20 original portrait plates** by **Dogan Ural** (*"Battles of Middle-earth — Chapter I: The War of the Last Alliance"*) are preserved with strict 1:2 aspect containment inside [`backgrounds/`](backgrounds/). Click any thumbnail to view the full `2880x1800` WebP master.

<div align="center">

#### Hero Plate `01 / 20` — *The War of the Last Alliance* (Chapter I • Second Age • Art by Dogan Ural)

[![Plate 01 The War of the Last Alliance](assets/preview-01-war-of-the-last-alliance.webp)](backgrounds/01-war-of-the-last-alliance.webp)

</div>

| `PLATE 02 / 20`<br/>*March of the Last Alliance* | `PLATE 03 / 20`<br/>*Gil-galad of the Noldor* | `PLATE 04 / 20`<br/>*Elendil the Tall* |
| :---: | :---: | :---: |
| [![Plate 02 March of the Last Alliance](assets/preview-02-march-of-the-last-alliance.webp)](backgrounds/02-march-of-the-last-alliance.webp) | [![Plate 03 Gil-galad of the Noldor](assets/preview-03-gil-galad-high-king.webp)](backgrounds/03-gil-galad-high-king.webp) | [![Plate 04 Elendil the Tall](assets/preview-04-elendil-and-narsil.webp)](backgrounds/04-elendil-and-narsil.webp) |

| `PLATE 05 / 20`<br/>*Elrond Half-elven* | `PLATE 06 / 20`<br/>*The Elven Host United* | `PLATE 07 / 20`<br/>*The Armies of Sauron* |
| :---: | :---: | :---: |
| [![Plate 05 Elrond Half-elven](assets/preview-05-elrond-herald-of-war.webp)](backgrounds/05-elrond-herald-of-war.webp) | [![Plate 06 The Elven Host United](assets/preview-06-elven-host-united.webp)](backgrounds/06-elven-host-united.webp) | [![Plate 07 The Armies of Sauron](assets/preview-07-armies-of-sauron.webp)](backgrounds/07-armies-of-sauron.webp) |

| `PLATE 08 / 20`<br/>*The Plains of Dagorlad* | `PLATE 09 / 20`<br/>*The Elven Battle Line* | `PLATE 10 / 20`<br/>*Oropher's Charge* |
| :---: | :---: | :---: |
| [![Plate 08 The Plains of Dagorlad](assets/preview-08-plains-of-dagorlad.webp)](backgrounds/08-plains-of-dagorlad.webp) | [![Plate 09 The Elven Battle Line](assets/preview-09-elven-line-in-unison.webp)](backgrounds/09-elven-line-in-unison.webp) | [![Plate 10 Oropher's Charge](assets/preview-10-orophers-charge.webp)](backgrounds/10-orophers-charge.webp) |

| `PLATE 11 / 20`<br/>*Prince Thranduil* | `PLATE 12 / 20`<br/>*Siege of Barad-dûr* | `PLATE 13 / 20`<br/>*The One Ring of Power* |
| :---: | :---: | :---: |
| [![Plate 11 Prince Thranduil](assets/preview-11-thranduil-prince-to-king.webp)](backgrounds/11-thranduil-prince-to-king.webp) | [![Plate 12 Siege of Barad-dûr](assets/preview-12-siege-of-barad-dur.webp)](backgrounds/12-siege-of-barad-dur.webp) | [![Plate 13 The One Ring of Power](assets/preview-13-the-one-ring.webp)](backgrounds/13-the-one-ring.webp) |

| `PLATE 14 / 20`<br/>*Slopes of Mount Doom* | `PLATE 15 / 20`<br/>*The Fall of Elendil* | `PLATE 16 / 20`<br/>*The Dark Lord Turns* |
| :---: | :---: | :---: |
| [![Plate 14 Slopes of Mount Doom](assets/preview-14-sauron-on-mount-doom.webp)](backgrounds/14-sauron-on-mount-doom.webp) | [![Plate 15 The Fall of Elendil](assets/preview-15-fall-of-elendil.webp)](backgrounds/15-fall-of-elendil.webp) | [![Plate 16 The Dark Lord Turns](assets/preview-16-sauron-turns-to-isildur.webp)](backgrounds/16-sauron-turns-to-isildur.webp) |

| `PLATE 17 / 20`<br/>*The Shards of Narsil* | `PLATE 18 / 20`<br/>*Severing the One Ring* | `PLATE 19 / 20`<br/>*End of the Second Age* |
| :---: | :---: | :---: |
| [![Plate 17 The Shards of Narsil](assets/preview-17-shards-of-narsil.webp)](backgrounds/17-shards-of-narsil.webp) | [![Plate 18 Severing the One Ring](assets/preview-18-severing-the-ring.webp)](backgrounds/18-severing-the-ring.webp) | [![Plate 19 End of the Second Age](assets/preview-19-end-of-the-second-age.webp)](backgrounds/19-end-of-the-second-age.webp) |

<div align="center">

| `PLATE 20 / 20` — *Isildur's Choice* (*The Fate of Middle-earth*) |
| :---: |
| [![Plate 20 Isildur's Choice](assets/preview-20-isildur-claims-the-ring.webp)](backgrounds/20-isildur-claims-the-ring.webp) |

</div>

See [`CREDITS.md`](CREDITS.md) for the complete 20-plate chronicle index and Dogan Ural attribution.

---

## Custom Cursor Pack — `Riddermark`

<div align="center">
  <img src="assets/cursor-preview.webp" alt="Riddermark Custom Cursor Pack Preview" width="100%" />
</div>

The bundled **`Riddermark`** cursor pack ships both **multi-size XCursor** (`24`, `32`, `48` px, 94 entries & symlinks including `default`, `left_ptr`, `pointer`, `text`, `wait`, `progress`, `arrow`, `crosshair`, `help`, `move`, `not-allowed`, `grab`, `grabbing`, `hand1`, `hand2`, `col-resize`, `row-resize`) and **native SVG Hyprcursor** (`24` `.hlc` archives) with validated `index.theme` and `manifest.hl` metadata (`755` directories, `644` files):

- **Pointer (`default` / `left_ptr`):** Clean geometric spearhead/delta pointer with deep pine-charcoal fill (`#101410`), sharp ivory-cream edge (`#faf4e4`), and burnished Rohan gold inner chevron (`#d9a441`).
- **Animated Wait Spinner (`wait` / `progress`):** 8-frame rotating gilded sun/ring spinner cycling through Rohan Gold (`#d9a441`), Bright Gold (`#f0c465`), and Plains Green (`#5fa85a`).
- **Pre-Flight Visibility Safety:** [`install.sh`](install.sh) installs `Riddermark` into both `~/.icons/Riddermark/` and `~/.local/share/icons/Riddermark/`, validates every XCursor binary and `.hlc` archive with `file` and size checks, applies via `hyprctl setcursor Riddermark 24` and `gsettings`, and automatically falls back safely to `Adwaita` with a loud warning if any asset ever fails validation.

```bash
mkdir -p ~/.icons ~/.local/share/icons
cp -a cursors/Riddermark ~/.icons/Riddermark
cp -a cursors/Riddermark ~/.local/share/icons/Riddermark
hyprctl setcursor Riddermark 24
gsettings set org.gnome.desktop.interface cursor-theme "Riddermark"
```

---

## Lockscreen Explorer QML Presets

Two custom QML lockscreen presets are included in [`lock-designs/`](lock-designs/) for **Omarchy Lockscreen Explorer**:

| `RohanCenter.qml` — Centered Gilded Plaque | `RohanBanner.qml` — Hanging-Banner HUD |
| :---: | :---: |
| ![RohanCenter Lockscreen Preview](assets/lockscreen-rohan-center.webp) | ![RohanBanner Lockscreen Preview](assets/lockscreen-rohan-banner.webp) |
| Centered gilded pine-charcoal plaque (`#101410`) with Ivory Banner (`#faf4e4`) serif clock, Rohan Gold & Plains Green segmented framing, subtle sun-wheel rings, and centered watchword input. | Asymmetric bottom-left hanging-banner HUD suspended from a gilded spear-rod with bold gold & plains-green border spine, `BEACONS LIT` status strip, pointed pennant base, and watchword input. |

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/RohanCenter.qml lock-designs/RohanBanner.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

---

## Fastfetch Telemetry Layout

<div align="center">
  <img src="assets/fastfetch-preview.webp" alt="Middle Earth: To War! Fastfetch Preview" width="90%" />
</div>

[`fastfetch/to-war.txt`](fastfetch/to-war.txt) and [`fastfetch/config.jsonc`](fastfetch/config.jsonc) pair a **Rohan sun & spear emblem** ASCII crest with true-color burnished gold, warm cream, and plains green system telemetry.

```bash
mkdir -p ~/.config/fastfetch
cp fastfetch/config.jsonc fastfetch/to-war.txt ~/.config/fastfetch/
fastfetch
```

---

## Custom ASCII Screensaver

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="Middle Earth: To War! Custom ASCII Screensaver Preview" width="88%" />
</div>

[`screensaver/to-war.txt`](screensaver/to-war.txt) renders a zero-wrap `68×20` UTF-8 block-art **gilded helm & twin hanging banners** emblem paired with a tracked-out `MIDDLE EARTH • TO WAR!` wordmark engineered for `omarchy-screensaver` / `tte`.

```bash
cp ~/.config/omarchy/branding/screensaver.txt ~/.config/omarchy/branding/screensaver.txt.bak.$(date +%Y%m%d-%H%M%S)
cp screensaver/to-war.txt ~/.config/omarchy/branding/screensaver.txt
```

---

## Discord / Vencord Theme

A self-contained [`vencord.theme.css`](vencord.theme.css) theme file (compatible with **Vencord**, **Vesktop**, and **BetterDiscord**, with zero external `@import` dependencies) maps Discord surfaces, active channel rails, mentions, code blocks, and buttons strictly to the **Middle Earth: To War!** Riddermark palette.

1. Copy [`vencord.theme.css`](vencord.theme.css) into your Discord client's `themes/` directory:
   ```bash
   # Vesktop
   mkdir -p ~/.config/vesktop/themes
   cp vencord.theme.css ~/.config/vesktop/themes/middle-earth-to-war.theme.css

   # Vencord (standalone)
   mkdir -p ~/.config/Vencord/themes
   cp vencord.theme.css ~/.config/Vencord/themes/middle-earth-to-war.theme.css

   # BetterDiscord
   mkdir -p ~/.config/BetterDiscord/themes
   cp vencord.theme.css ~/.config/BetterDiscord/themes/middle-earth-to-war.theme.css
   ```
2. Open Discord / Vesktop → **Settings → Themes** (or **Vencord → Themes**) and toggle **Middle Earth: To War!** on.

---

## Installation

### Option 1: Omarchy CLI (Recommended)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-middle-earth-to-war
```

### Option 2: Full Local Install (Includes `Riddermark` Cursors + Visibility Verification, GTK Sync Hook, Lockscreen QML Presets & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-middle-earth-to-war.git
cd omarchy-theme-middle-earth-to-war
./install.sh
omarchy-theme-set middle-earth-to-war
```

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

---

## License & Original Artwork Attribution

- **Theme Code & Assets ([`LICENSE`](LICENSE)):** Released under the **MIT License**. Covers all theme configurations (`colors.toml`, `shell.toml`, `waybar.css`, `gtk.css`, `btop.theme`, `chromium.theme`, `icons.theme`, `strata.toml`, `vencord.theme.css`), scripts (`install.sh`, `scripts/adapt-wallpapers.sh`, `scripts/generate-wallpapers.py`), hooks (`hooks/60-gtk-css-sync`), the `Riddermark` dual XCursor/Hyprcursor builder and cursor pack (`cursors/`), Lockscreen Explorer QML presets (`lock-designs/`), Fastfetch layout (`fastfetch/`), custom ASCII screensaver (`screensaver/`), and all Rohan framing overlays.
- **Original Artwork Plates ([`CREDITS.md`](CREDITS.md)):** All **20 original portrait artwork plates** (*"Battles of Middle-earth — Chapter I: The War of the Last Alliance"*) featured in [`backgrounds/`](backgrounds/) were created by **Dogan Ural**. **The MIT License does NOT apply to Dogan Ural's artwork.** All rights to the original artwork plates remain solely with **Dogan Ural**.

---

<div align="center">

Explore more custom Omarchy themes at **[techaeris.com/omarchy-themes-github](https://techaeris.com/omarchy-themes-github/)**

</div>
