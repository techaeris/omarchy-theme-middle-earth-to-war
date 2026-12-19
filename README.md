<div align="center">

<!-- HERO BANNER SLOT: Replace with captured hero banner (e.g. assets/hero.webp) before publishing -->
<!-- <img src="assets/hero.webp" alt="Middle Earth: To War! Theme for Omarchy 4.6+ Hero Banner" width="100%" /> -->

# Middle Earth: To War! for Omarchy

**A Riddermark & War of the Last Alliance dark desktop theme for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-d9a441?style=for-the-badge&labelColor=101410)](https://omarchy.org/)
[![Mode: Dark](https://img.shields.io/badge/Mode-Dark-faf4e4?style=for-the-badge&labelColor=101410)](#color-palette--riddermark-contrast-matrix)
[![Hyprland](https://img.shields.io/badge/Hyprland-Gold%20%E2%86%92%20Green%2045%C2%B0-5fa85a?style=for-the-badge&labelColor=101410)](https://hyprland.org/)
[![Cursors](https://img.shields.io/badge/Cursors-Riddermark-f0c465?style=for-the-badge&labelColor=101410)](#custom-cursor-pack--riddermark)
[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-75b8a8?style=for-the-badge&labelColor=101410)](LICENSE)

</div>

---

## Overview

**Middle Earth: To War!** (`middle-earth-to-war`) pairs a **Riddermark pine-charcoal, burnished gold, and plains-green** palette with **20 chronicle wallpapers** framing **Dogan Ural's** portrait series *"Battles of Middle-earth — Chapter I: The War of the Last Alliance"*.

Anchored on **Deep Riddermark Pine-Charcoal** (`#101410`) and **Shadowed Valley** (`#0a0d0a`) surfaces with **Warm Cream / Parchment** (`#e8dec6`) and **Ivory Banner** (`#faf4e4`) typography, the theme accents active borders, prompts, and monitors with **Rohan Burnished Gold** (`#d9a441` / `#f0c465`) and **Plains of Rohan Green** (`#5fa85a` / `#7ecc76`)—validated via `omarchy agent look theme` with zero contrast problems.

> **Artwork Attribution:** All **20 original portrait artwork plates** in [`backgrounds/`](backgrounds/) were created by **Dogan Ural** (*"Battles of Middle-earth — Chapter I: The War of the Last Alliance"*). Each plate is framed at native `2880x1800` (16:10) WebP with strict 1:2 aspect containment (zero cropping or stretching) and credits **Dogan Ural** directly on the right-hand hanging banner. **The MIT License applies only to the theme configs, scripts, CSS, QML, cursor pack, and framing overlays—it does NOT apply to Dogan Ural's artwork** (see [`CREDITS.md`](CREDITS.md) and [`LICENSE`](LICENSE)).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `install.sh` and Omarchy's theme loader apply cleanly without dropped files.

### What Is Included

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` gilded active window borders (`#d9a441` → `#f0c465` → `#5fa85a`), Weathered Timber inactive borders (`#1f241c`), terminals, Neovim, Helix, VS Code, Qt, Obsidian, fcitx5, and RGB keyboard lighting via Omarchy's template engine.
- **Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the bar, launcher, Omarchy menu, notifications, OSD, polkit prompts, image picker, and lockscreen with Pine-Charcoal, Gilded Bronze Wash selection (`#3a331d`), and Rohan Gold / Plains Green accents.
- **System Monitors, Browsers, GTK & File Managers ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme), [`gtk.css`](gtk.css), [`hooks/60-gtk-css-sync`](hooks/60-gtk-css-sync), [`strata.toml`](strata.toml)):** Cohesive Riddermark palette across `btop`, Chromium (`16,20,16`), `Yaru-yellow` icons, GTK 3/4, and Strata.
- **20 Rohan-Framed `2880x1800` Chronicle Wallpapers ([`backgrounds/`](backgrounds/)):** All 20 Dogan Ural portrait plates nested inside a rich Rohan forest green (`#1f3324` / `#18291d`) vignetted field with gilded gold outer borders, double-gold inner bevel, left pine-charcoal chronicle strip (`01 / 20` – `20 / 20`), and right hanging banner silhouette with alternating gilded heraldic motifs (Rohan sun & steed, Elven star, blade & spear) and `ART BY DOGAN URAL` credit. Regenerable via [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh).
- **Custom Cursor Pack ([`cursors/Riddermark/`](cursors/Riddermark/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 entries & symlinks) + native SVG Hyprcursor (`24` `.hlc` archives) featuring a sharp Pine-Charcoal / Ivory / Rohan Gold geometric spearhead pointer and an **8-frame rotating gilded sun/ring spinner**, with pre-flight verification and automatic `Adwaita` fallback in [`install.sh`](install.sh).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/RohanCenter.qml`](lock-designs/RohanCenter.qml) & [`lock-designs/RohanBanner.qml`](lock-designs/RohanBanner.qml)):** Centered gilded plaque and asymmetric left-aligned hanging-banner HUD.
- **Fastfetch Layout ([`fastfetch/`](fastfetch/)):** Rohan sun & spear emblem ASCII ([`fastfetch/to-war.txt`](fastfetch/to-war.txt)) + gold/cream/green telemetry ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)).
- **Custom ASCII Screensaver ([`screensaver/to-war.txt`](screensaver/to-war.txt)):** Zero-wrap `68x20` UTF-8 block-art gilded banner/helm emblem with tracked-out `MIDDLE EARTH • TO WAR!` wordmark.
- **Self-Contained Discord / Vencord Theme ([`vencord.theme.css`](vencord.theme.css)):** Mapped strictly to the Riddermark palette with zero external `@import`.

---

## Desktop Showcase

<!-- DESKTOP PREVIEW SLOT: Capture desktop screenshot as preview.png before publishing -->
<div align="center">

> *Desktop preview placeholder — capture live Omarchy 4.6 desktop screenshot to `preview.png`.*
>
> `![Middle Earth: To War! Desktop Showcase](preview.png)`

</div>

---

## Color Palette — Riddermark Contrast Matrix

All foreground and semantic accent colors are validated against **Deep Riddermark Pine-Charcoal** (`#101410`) via `omarchy agent look theme` (`problems: none`).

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

## Chronicle Plate Grid (`01` – `20`, Artwork by Dogan Ural)

All 20 portrait plates by **Dogan Ural** are preserved at strict 1:2 proportions inside `2880x1800` Rohan forest green & burnished gold frames. Regenerate cleanly at any time with `./scripts/adapt-wallpapers.sh [SOURCE_DIR]`.

<!-- PLATE GRID PREVIEW SLOTS: Link thumbnails (assets/preview-01..20.webp) or inspect backgrounds/*.webp directly -->

| Plate `01 / 20` | Plate `02 / 20` | Plate `03 / 20` | Plate `04 / 20` |
| :---: | :---: | :---: | :---: |
| [The War of the Last Alliance](backgrounds/01-war-of-the-last-alliance.webp) | [March of the Last Alliance](backgrounds/02-march-of-the-last-alliance.webp) | [Gil-galad of the Noldor](backgrounds/03-gil-galad-high-king.webp) | [Elendil the Tall](backgrounds/04-elendil-and-narsil.webp) |
| *Placeholder: `assets/preview-01.webp`* | *Placeholder: `assets/preview-02.webp`* | *Placeholder: `assets/preview-03.webp`* | *Placeholder: `assets/preview-04.webp`* |

| Plate `05 / 20` | Plate `06 / 20` | Plate `07 / 20` | Plate `08 / 20` |
| :---: | :---: | :---: | :---: |
| [Elrond Half-elven](backgrounds/05-elrond-herald-of-war.webp) | [The Elven Host United](backgrounds/06-elven-host-united.webp) | [The Armies of Sauron](backgrounds/07-armies-of-sauron.webp) | [The Plains of Dagorlad](backgrounds/08-plains-of-dagorlad.webp) |
| *Placeholder: `assets/preview-05.webp`* | *Placeholder: `assets/preview-06.webp`* | *Placeholder: `assets/preview-07.webp`* | *Placeholder: `assets/preview-08.webp`* |

| Plate `09 / 20` | Plate `10 / 20` | Plate `11 / 20` | Plate `12 / 20` |
| :---: | :---: | :---: | :---: |
| [The Elven Battle Line](backgrounds/09-elven-line-in-unison.webp) | [Oropher's Charge](backgrounds/10-orophers-charge.webp) | [Prince Thranduil](backgrounds/11-thranduil-prince-to-king.webp) | [Siege of Barad-dûr](backgrounds/12-siege-of-barad-dur.webp) |
| *Placeholder: `assets/preview-09.webp`* | *Placeholder: `assets/preview-10.webp`* | *Placeholder: `assets/preview-11.webp`* | *Placeholder: `assets/preview-12.webp`* |

| Plate `13 / 20` | Plate `14 / 20` | Plate `15 / 20` | Plate `16 / 20` |
| :---: | :---: | :---: | :---: |
| [The One Ring of Power](backgrounds/13-the-one-ring.webp) | [Slopes of Mount Doom](backgrounds/14-sauron-on-mount-doom.webp) | [The Fall of Elendil](backgrounds/15-fall-of-elendil.webp) | [The Dark Lord Turns](backgrounds/16-sauron-turns-to-isildur.webp) |
| *Placeholder: `assets/preview-13.webp`* | *Placeholder: `assets/preview-14.webp`* | *Placeholder: `assets/preview-15.webp`* | *Placeholder: `assets/preview-16.webp`* |

| Plate `17 / 20` | Plate `18 / 20` | Plate `19 / 20` | Plate `20 / 20` |
| :---: | :---: | :---: | :---: |
| [The Shards of Narsil](backgrounds/17-shards-of-narsil.webp) | [Severing the One Ring](backgrounds/18-severing-the-ring.webp) | [End of the Second Age](backgrounds/19-end-of-the-second-age.webp) | [Isildur's Choice](backgrounds/20-isildur-claims-the-ring.webp) |
| *Placeholder: `assets/preview-17.webp`* | *Placeholder: `assets/preview-18.webp`* | *Placeholder: `assets/preview-19.webp`* | *Placeholder: `assets/preview-20.webp`* |

See [`CREDITS.md`](CREDITS.md) for the complete 20-plate chronicle table and artist attribution.

---

## Custom Cursor Pack — `Riddermark`

<div align="center">
  <img src="assets/cursor-preview.webp" alt="Riddermark Custom Cursor Pack Preview" width="100%" />
</div>

The bundled **`Riddermark`** cursor pack ships both **multi-size XCursor** (`24`, `32`, `48` px, 94 entries & symlinks including `default`, `left_ptr`, `pointer`, `text`, `wait`, `progress`, `arrow`, `crosshair`, `help`, `move`, `not-allowed`, `grab`, `grabbing`, `hand1`, `hand2`, `col-resize`, `row-resize`) and **native SVG Hyprcursor** (`24` `.hlc` archives) with validated `index.theme` and `manifest.hl` manifests (`755` directories, `644` files):

- **Pointer (`default` / `left_ptr`):** Clean geometric spearhead/delta pointer with deep pine-charcoal fill (`#101410`), sharp ivory-cream edge (`#faf4e4`), and burnished Rohan gold inner chevron (`#d9a441`).
- **Animated Wait Spinner (`wait` / `progress`):** 8-frame rotating gilded sun/ring spinner cycling through Rohan Gold (`#d9a441`), Bright Gold (`#f0c465`), and Plains Green (`#5fa85a`).
- **Pre-Flight Cursor Visibility Safety:** [`install.sh`](install.sh) installs `Riddermark` into both `~/.icons/Riddermark/` and `~/.local/share/icons/Riddermark/`, validates every XCursor binary and `.hlc` archive with `file` and size checks, applies via `hyprctl setcursor Riddermark 24` and `gsettings`, and automatically falls back safely to `Adwaita` with a warning if any asset fails validation.

```bash
# Manual cursor install & activation
mkdir -p ~/.icons ~/.local/share/icons
cp -a cursors/Riddermark ~/.icons/Riddermark
cp -a cursors/Riddermark ~/.local/share/icons/Riddermark
hyprctl setcursor Riddermark 24
gsettings set org.gnome.desktop.interface cursor-theme "Riddermark"
```

---

## Lockscreen Explorer QML Presets

Two custom QML lockscreen presets are bundled in [`lock-designs/`](lock-designs/) for **Omarchy Lockscreen Explorer**:

| `RohanCenter.qml` — Centered Gilded Plaque | `RohanBanner.qml` — Hanging-Banner HUD |
| :---: | :---: |
| *Placeholder: `assets/lockscreen-rohan-center.webp`* | *Placeholder: `assets/lockscreen-rohan-banner.webp`* |
| Centered gilded pine-charcoal plaque (`#101410`), Ivory Banner (`#faf4e4`) serif clock, Rohan Gold & Plains Green segmented framing, and watchword input. | Asymmetric left-aligned hanging-banner HUD suspended from a gilded spear-rod with bold gold border spine, `BEACONS LIT` status strip, and pointed pennant base. |

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/RohanCenter.qml lock-designs/RohanBanner.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

---

## Fastfetch & Custom ASCII Screensaver

### Fastfetch Layout (`fastfetch/`)

<!-- FASTFETCH PREVIEW SLOT: Capture fastfetch terminal screenshot as assets/fastfetch-preview.webp -->
> *Fastfetch preview placeholder — `assets/fastfetch-preview.webp`*

Includes the Rohan sun & spear emblem ([`fastfetch/to-war.txt`](fastfetch/to-war.txt)) and Riddermark gold/cream/green configuration ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)):

```bash
mkdir -p ~/.config/fastfetch
cp fastfetch/to-war.txt fastfetch/config.jsonc ~/.config/fastfetch/
fastfetch
```

### Custom ASCII Screensaver (`screensaver/to-war.txt`)

<!-- SCREENSAVER PREVIEW SLOT: Capture screensaver screenshot as assets/screensaver-preview.webp -->
> *Screensaver preview placeholder — `assets/screensaver-preview.webp`*

Zero-wrap `68x20` UTF-8 block-art gilded banner/helm emblem with tracked-out `MIDDLE EARTH • TO WAR!` wordmark for `omarchy-screensaver` / `tte`:

```bash
mkdir -p ~/.config/omarchy/branding
cp screensaver/to-war.txt ~/.config/omarchy/branding/screensaver.txt
```

---

## Discord / Vencord Theme (`vencord.theme.css`)

[`vencord.theme.css`](vencord.theme.css) is completely self-contained (zero external `@import`) and maps Discord's classic and visual-refresh tokens strictly to the Riddermark palette.

```bash
# Vesktop
mkdir -p ~/.config/vesktop/themes
cp vencord.theme.css ~/.config/vesktop/themes/middle-earth-to-war.theme.css

# Vencord (standalone)
mkdir -p ~/.config/Vencord/themes
cp vencord.theme.css ~/.config/Vencord/themes/middle-earth-to-war.theme.css
```

Enable **Middle Earth: To War!** inside **Settings → Vencord → Themes**.

---

## Installation

```bash
./install.sh
omarchy-theme-set middle-earth-to-war
```

---

## License & Artwork Attribution

- **Theme Code & Assets ([`LICENSE`](LICENSE)):** Licensed under the **MIT License**. Covers all theme configs (`colors.toml`, `shell.toml`, `waybar.css`, `gtk.css`, `btop.theme`, `chromium.theme`, `icons.theme`, `strata.toml`, `vencord.theme.css`), scripts (`install.sh`, `scripts/adapt-wallpapers.sh`, `scripts/generate-wallpapers.py`), hooks (`hooks/60-gtk-css-sync`), the `Riddermark` cursor builder & pack (`cursors/`), Lockscreen Explorer QML presets (`lock-designs/`), Fastfetch & screensaver assets, and all Rohan framing overlays.
- **Original Artwork Plates ([`CREDITS.md`](CREDITS.md)):** All 20 portrait plates (*"Battles of Middle-earth — Chapter I: The War of the Last Alliance"*) are original artwork by **Dogan Ural**. **The MIT License does NOT apply to Dogan Ural's artwork.** All artwork rights remain with **Dogan Ural**.
