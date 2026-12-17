<div align="center">

<img src="assets/tdkf-banner.png" alt="The Dark Knight Falls — A Tribute to Frank Miller Theme for Omarchy 4.6+ Banner" width="100%" />

# The Dark Knight Falls for Omarchy

**A Gotham Midnight Ink & Utility Ochre tribute to Frank Miller's 1986 prestige graphic novel aesthetic for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-c49e38?style=for-the-badge&labelColor=0c1118)](https://omarchy.org/)
[![Arch Linux](https://img.shields.io/badge/Arch%20Linux-blue?style=for-the-badge&logo=archlinux&logoColor=c49e38&color=243447&labelColor=0c1118)](https://archlinux.org/)
[![Hyprland](https://img.shields.io/badge/Hyprland-Wayland-e3bc4b?style=for-the-badge&labelColor=0c1118)](https://hyprland.org/)
[![Strata](https://img.shields.io/badge/Strata%20%26%20Flea-Quattro%20Sync-4a647f?style=for-the-badge&labelColor=0c1118)](#what-is-themed)
[![License: MIT](https://img.shields.io/badge/Config%20License-MIT-a83232?style=for-the-badge&labelColor=0c1118)](LICENSE)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-the-dark-knight-falls
```

</div>

---

## Overview

**The Dark Knight Falls — A Tribute to Frank Miller** brings the stark chiaroscuro inks, heavy comic-panel gutters, rain-slicked steel shadows, and utility-belt ochre highlights of Frank Miller's iconic 1986 graphic novel aesthetic to **Omarchy 4.6+**. Every color in [`colors.toml`](colors.toml) is validated to WCAG AA/AAA contrast standards via `omarchy agent look theme`—anchoring the desktop in **Gotham Midnight Ink** (`#0c1118`), **Wet Slate Alley** (`#131a24`), **Newsprint Ash** (`#d6d8db`), **Stark Cowl White** (`#f4f6f8`), **Utility Ochre** (`#c49e38`), **Signal Gold** (`#e3bc4b`), **Cowl Shadow** (`#243447`), **Cape Slate Blue** (`#4a647f`), and **Blood on Rain** (`#a83232`).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so `omarchy-theme-install` applies cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` active border gradients (`Utility Ochre → Signal Gold → Cape Slate Blue`), inactive borders, **Ghostty**, **Alacritty**, **Foot**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard backlighting directly via Omarchy's template system.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the top bar, app launcher, Omarchy menu, notifications, OSD, polkit dialogs, carousel background switcher, and lockscreen with Gotham Midnight Ink & Wet Slate Alley surfaces, Cowl Shadow selections, and Utility Ochre focus rings.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Dedicated Gotham Midnight Ink, Utility Ochre, Cape Slate Blue & Siren Red telemetry graphs for `btop`, matching Chromium/Helium browser chrome (`12,17,24`), and `Yaru-yellow` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css)):** Cohesive Gotham Midnight Ink views, Wet Slate Alley cards, Cowl Shadow selections, and Utility Ochre accents across GTK dialogs and applications.
- **File Managers (Strata & Flea):** Live **Omarchy Quattro** theme sync out of the box for both **Strata** and **Flea**, plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **Optional Extras ([`cursors/TDKF-Gotham-Ochre/`](cursors/TDKF-Gotham-Ochre/) & [`fastfetch/`](fastfetch/)):** Dual multi-size XCursor (`24`, `32`, `48` px) + native SVG Hyprcursor (`*.hlc`) pack with sharp angular bat-wing pointers and an **8-frame rotating yellow-and-black Bat-Signal searchlight** spinner, plus a custom **Lightning-Bat** Fastfetch layout.

---

## Desktop Screenshots

<div align="center">
  <img src="preview.png" alt="The Dark Knight Falls Desktop Showcase — Plate 01 Gotham Rain, Lightning-Bat Fastfetch & Gotham Noir btop" width="100%" />
  <br />
  <em>Live Omarchy 4.6 desktop featuring Plate 01 (Gotham Rain), Lightning-Bat Fastfetch, and Gotham Noir btop with Utility Ochre → Signal Gold → Cape Slate Blue borders</em>
</div>

<br />

<div align="center">
  <img src="assets/fastfetch-showcase.webp" alt="Ghostty + Fastfetch The Dark Knight Falls Lightning-Bat Showcase" width="88%" />
  <br />
  <em>Ghostty + Fastfetch showcasing the Frank Miller-inspired Lightning-Bat ASCII emblem and Gotham Midnight Ink palette</em>
</div>

### Wallpaper Previews

| Plate 01 — Gotham Rain (Artwork Left) | Plate 04 — Crime Alley Showdown (Artwork Right) |
| :---: | :---: |
| [![Plate 01 Gotham Rain](assets/preview-offset-01.webp)](backgrounds/tdkf_01_gotham_rain_left.png) | [![Plate 04 Crime Alley Showdown](assets/preview-offset-04.webp)](backgrounds/tdkf_04_crime_alley_showdown_right.png) |

| Plate 16 — Gotham Rain, Noir Ink Edition (Right) | Plate 17 — Crime Alley, Noir Ink Edition (Left) |
| :---: | :---: |
| [![Plate 16 Gotham Rain Noir](assets/preview-offset-16.webp)](backgrounds/tdkf_16_gotham_rain_noir_right.png) | [![Plate 17 Crime Alley Noir](assets/preview-offset-17.webp)](backgrounds/tdkf_17_crime_alley_noir_left.png) |

| Plate 24 — Lightning Leap (Splash Edition) | Plate 25 — Crime Alley Showdown (Splash Edition) |
| :---: | :---: |
| [![Plate 24 Splash Lightning Leap](assets/preview-splash-24.webp)](backgrounds/tdkf_24_splash_lightning_leap.png) | [![Plate 25 Splash Crime Alley Showdown](assets/preview-splash-25.webp)](backgrounds/tdkf_25_splash_crime_alley_showdown.png) |

<details>
<summary><strong>View Complete 28-Wallpaper Gallery Contact Sheet</strong></summary>
<br />
<div align="center">
  <img src="assets/wallpaper-gallery.webp" alt="Complete 28-Wallpaper Contact Sheet for The Dark Knight Falls" width="100%" />
</div>
</details>

---

## Color Palette (`Gotham Ink & Utility Ochre`)

| Role | Name | Hex | Swatch |
| :--- | :--- | :---: | :---: |
| **Background / `color0`** | Gotham Midnight Ink | `#0c1118` | ![#0c1118](https://img.shields.io/badge/%20-0c1118?style=flat-square&color=0c1118) |
| **Dark Surface** | Wet Slate Alley | `#131a24` | ![#131a24](https://img.shields.io/badge/%20-131a24?style=flat-square&color=131a24) |
| **Bright Black / `color8`** | Inked Shadow | `#171f29` | ![#171f29](https://img.shields.io/badge/%20-171f29?style=flat-square&color=171f29) |
| **Selection** | Cowl Shadow | `#243447` | ![#243447](https://img.shields.io/badge/%20-243447?style=flat-square&color=243447) |
| **Muted / Comments** | Weathered Concrete | `#56606b` | ![#56606b](https://img.shields.io/badge/%20-56606b?style=flat-square&color=56606b) |
| **Primary Foreground / `color7`** | Newsprint Ash | `#d6d8db` | ![#d6d8db](https://img.shields.io/badge/%20-d6d8db?style=flat-square&color=d6d8db) |
| **Bright White / `color15`** | Stark Cowl White | `#f4f6f8` | ![#f4f6f8](https://img.shields.io/badge/%20-f4f6f8?style=flat-square&color=f4f6f8) |
| **Primary Accent / `color3`** | Utility Ochre | `#c49e38` | ![#c49e38](https://img.shields.io/badge/%20-c49e38?style=flat-square&color=c49e38) |
| **Secondary Accent / `color11`** | Signal Gold | `#e3bc4b` | ![#e3bc4b](https://img.shields.io/badge/%20-e3bc4b?style=flat-square&color=e3bc4b) |
| **Red / `color1`** | Blood on Rain | `#a83232` | ![#a83232](https://img.shields.io/badge/%20-a83232?style=flat-square&color=a83232) |
| **Bright Red / `color9`** | Siren Red | `#d44848` | ![#d44848](https://img.shields.io/badge/%20-d44848?style=flat-square&color=d44848) |
| **Green / `color2`** | Crime Alley Moss | `#4d6b5e` | ![#4d6b5e](https://img.shields.io/badge/%20-4d6b5e?style=flat-square&color=4d6b5e) |
| **Bright Green / `color10`** | Bright Moss | `#638977` | ![#638977](https://img.shields.io/badge/%20-638977?style=flat-square&color=638977) |
| **Blue / `color4`** | Cape Slate Blue | `#4a647f` | ![#4a647f](https://img.shields.io/badge/%20-4a647f?style=flat-square&color=4a647f) |
| **Bright Blue / `color12`** | Lightning Blue | `#6b8cae` | ![#6b8cae](https://img.shields.io/badge/%20-6b8cae?style=flat-square&color=6b8cae) |
| **Magenta / `color5`** | Bruised Plum | `#6e5470` | ![#6e5470](https://img.shields.io/badge/%20-6e5470?style=flat-square&color=6e5470) |
| **Bright Magenta / `color13`** | Bright Plum | `#8f7092` | ![#8f7092](https://img.shields.io/badge/%20-8f7092?style=flat-square&color=8f7092) |
| **Cyan / `color6`** | Rain-Slick Steel | `#788a99` | ![#788a99](https://img.shields.io/badge/%20-788a99?style=flat-square&color=788a99) |
| **Bright Cyan / `color14`** | Steel Blue | `#8fa3b5` | ![#8fa3b5](https://img.shields.io/badge/%20-8fa3b5?style=flat-square&color=8fa3b5) |

---

## Wallpaper Collection (`28 × 2880×1800` @ `400 DPI`, 0% Cropped, Zero Distortion)

Every master wallpaper in [`backgrounds/`](backgrounds/) is rendered at exact `2880×1800` (16:10) with `400 DPI` metadata using **strict aspect-ratio containment**—guaranteeing zero stretching, squishing, or cropping across portrait, 4:3, 5:4, 16:10, 16:9, and 3.58:1 panoramic source artwork.

### 22 × Offset Comic-Plate Masters (`tdkf_01`–`tdkf_22`)
A 60% framed comic panel bound in a heavy `#05070a` black ink border enclosing a crisp 1px Utility Ochre (`#c49e38`) inner hairline rule—alternating **Artwork Left / Typography Right** on odd plates and **Artwork Right / Typography Left** on even plates—over a deep Gotham Midnight Ink (`#0c1118`) canvas with matte vintage newsprint paper grain and fine outer-margin ink crosshatching, paired with a minimal bat emblem, condensed 3-line stacked `THE / DARK KNIGHT / FALLS`, `A TRIBUTE TO FRANK MILLER`, sequential `PLATE XX // GOTHAM NOIR`, and `built by TECHAERIS`:

| Plate | File | Edition | Layout |
| :---: | :--- | :--- | :--- |
| `01` | [`tdkf_01_gotham_rain_left.png`](backgrounds/tdkf_01_gotham_rain_left.png) | Prestige Color | Artwork Left · Typography Right |
| `02` | [`tdkf_02_lightning_leap_right.png`](backgrounds/tdkf_02_lightning_leap_right.png) | Prestige Color | Artwork Right · Typography Left |
| `03` | [`tdkf_03_battered_cowl_left.png`](backgrounds/tdkf_03_battered_cowl_left.png) | Prestige Color | Artwork Left · Typography Right |
| `04` | [`tdkf_04_crime_alley_showdown_right.png`](backgrounds/tdkf_04_crime_alley_showdown_right.png) | Prestige Color | Artwork Right · Typography Left |
| `05` | [`tdkf_05_issue_one_bolt_left.png`](backgrounds/tdkf_05_issue_one_bolt_left.png) | Prestige Color | Artwork Left · Typography Right |
| `06` | [`tdkf_06_dark_knight_robin_right.png`](backgrounds/tdkf_06_dark_knight_robin_right.png) | Prestige Color | Artwork Right · Typography Left |
| `07` | [`tdkf_07_tattered_sentinel_left.png`](backgrounds/tdkf_07_tattered_sentinel_left.png) | Prestige Color | Artwork Left · Typography Right |
| `08` | [`tdkf_08_the_return_crest_right.png`](backgrounds/tdkf_08_the_return_crest_right.png) | Prestige Color | Artwork Right · Typography Left |
| `09` | [`tdkf_09_cobalt_shadows_left.png`](backgrounds/tdkf_09_cobalt_shadows_left.png) | Prestige Color | Artwork Left · Typography Right |
| `10` | [`tdkf_10_rooftop_watch_right.png`](backgrounds/tdkf_10_rooftop_watch_right.png) | Prestige Color | Artwork Right · Typography Left |
| `11` | [`tdkf_11_complete_works_left.png`](backgrounds/tdkf_11_complete_works_left.png) | Prestige Color | Artwork Left · Typography Right |
| `12` | [`tdkf_12_grit_and_rain_right.png`](backgrounds/tdkf_12_grit_and_rain_right.png) | Prestige Color | Artwork Right · Typography Left |
| `13` | [`tdkf_13_triptych_cowl_left.png`](backgrounds/tdkf_13_triptych_cowl_left.png) | Prestige Color | Artwork Left · Typography Right |
| `14` | [`tdkf_14_frank_miller_ink_right.png`](backgrounds/tdkf_14_frank_miller_ink_right.png) | Prestige Color | Artwork Right · Typography Left |
| `15` | [`tdkf_15_lightning_leap_noir_left.png`](backgrounds/tdkf_15_lightning_leap_noir_left.png) | Noir Ink (Cobalt) | Artwork Left · Typography Right |
| `16` | [`tdkf_16_gotham_rain_noir_right.png`](backgrounds/tdkf_16_gotham_rain_noir_right.png) | Noir Ink (Ochre) | Artwork Right · Typography Left |
| `17` | [`tdkf_17_crime_alley_noir_left.png`](backgrounds/tdkf_17_crime_alley_noir_left.png) | Noir Ink (Crimson) | Artwork Left · Typography Right |
| `18` | [`tdkf_18_battered_cowl_noir_right.png`](backgrounds/tdkf_18_battered_cowl_noir_right.png) | Noir Ink (Cobalt) | Artwork Right · Typography Left |
| `19` | [`tdkf_19_dark_knight_robin_noir_left.png`](backgrounds/tdkf_19_dark_knight_robin_noir_left.png) | Noir Ink (Ochre) | Artwork Left · Typography Right |
| `20` | [`tdkf_20_issue_one_bolt_noir_right.png`](backgrounds/tdkf_20_issue_one_bolt_noir_right.png) | Noir Ink (Cobalt) | Artwork Right · Typography Left |
| `21` | [`tdkf_21_rooftop_watch_noir_left.png`](backgrounds/tdkf_21_rooftop_watch_noir_left.png) | Noir Ink (Ochre) | Artwork Left · Typography Right |
| `22` | [`tdkf_22_tattered_sentinel_noir_right.png`](backgrounds/tdkf_22_tattered_sentinel_noir_right.png) | Noir Ink (Ochre) | Artwork Right · Typography Left |

### 6 × Full-Width Centered "Splash Page" Variants (`tdkf_23`–`tdkf_28`)
Double-bordered wide centered splash frames with centered lower prestige title blocks and pure `#0c1118` outer perimeters engineered for wide and multi-monitor setups:
- [`tdkf_23_splash_gotham_rain.png`](backgrounds/tdkf_23_splash_gotham_rain.png) · [`tdkf_24_splash_lightning_leap.png`](backgrounds/tdkf_24_splash_lightning_leap.png) · [`tdkf_25_splash_crime_alley_showdown.png`](backgrounds/tdkf_25_splash_crime_alley_showdown.png) · [`tdkf_26_splash_dark_knight_robin.png`](backgrounds/tdkf_26_splash_dark_knight_robin.png) · [`tdkf_27_splash_issue_one_bolt.png`](backgrounds/tdkf_27_splash_issue_one_bolt.png) · [`tdkf_28_splash_frank_miller_ink.png`](backgrounds/tdkf_28_splash_frank_miller_ink.png)

---

## Extras

### TDKF-Gotham-Ochre Cursor Pack (XCursor + Hyprcursor)

A custom Gotham Noir vector cursor suite in [`cursors/TDKF-Gotham-Ochre/`](cursors/TDKF-Gotham-Ochre/) forged in sharp angular bat-wing geometry with Gotham Midnight Ink (`#0c1118`) bodies, Utility Ochre (`#c49e38`) and Signal Gold (`#e3bc4b`) highlights, Stark Cowl White (`#f4f6f8`) specular accents, and Blood on Rain (`#a83232`) forbidden indicators. Ships with both **multi-size XCursor binaries** (`24`, `32`, `48` px + `index.theme`) for GTK/Qt/XWayland apps and **native SVG Hyprcursors** (`hyprcursors/*.hlc` + `manifest.hl`) for crisp HiDPI scaling on Hyprland, featuring an **8-frame rotating yellow-and-black Bat-Signal searchlight** spinner for `wait` and `progress`.

<div align="center">
  <img src="assets/cursor-preview.webp" alt="TDKF-Gotham-Ochre XCursor and Hyprcursor Theme Preview" width="100%" />
</div>

```bash
# 1. Install into your user icon/cursor directory
mkdir -p ~/.local/share/icons
cp -r cursors/TDKF-Gotham-Ochre ~/.local/share/icons/

# 2. Apply immediately in Hyprland
hyprctl setcursor TDKF-Gotham-Ochre 24

# 3. Persist across sessions in Omarchy 4.6+ (~/.config/hypr/envs.lua):
#      hl.env("XCURSOR_THEME", "TDKF-Gotham-Ochre")
#      hl.env("HYPRCURSOR_THEME", "TDKF-Gotham-Ochre")
```

### The Dark Knight Falls Fastfetch Layout (Lightning-Bat Emblem)

A custom Gotham Midnight Ink & Utility Ochre Fastfetch layout in [`fastfetch/`](fastfetch/) pairing a Frank Miller-inspired **Lightning-Bat** silhouette ASCII emblem ([`fastfetch/tdkf-bat.txt`](fastfetch/tdkf-bat.txt)) with a matching system readout ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)) labeled **`The Dark Knight Falls • Tribute to Frank Miller • built by TECHAERIS`**.

```bash
# Install the Fastfetch config & ASCII art
mkdir -p ~/.config/fastfetch
cp fastfetch/config.jsonc fastfetch/tdkf-bat.txt ~/.config/fastfetch/

# Run Fastfetch
fastfetch

# Optional: also use the Lightning-Bat emblem as your Omarchy About logo
omarchy branding about ~/.config/fastfetch/tdkf-bat.txt
```

---

## Installation

### Native Omarchy 4.6+ One-Line Install

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-the-dark-knight-falls
```

*(Because this theme uses Omarchy 4.6's native `colors.toml` template engine with zero `.lua` or terminal overrides, `omarchy-theme-install` installs the complete palette, shell styling, `btop.theme`, `chromium.theme`, `icons.theme`, `waybar.css`, and all 28 wallpapers cleanly out of the box.)*

### Cycling Wallpapers

- Press **`Super + Ctrl + Space`** to open Omarchy's visual background carousel switcher.
- Run **`omarchy theme bg next`** to cycle through all 28 high-DPI wallpapers.

---

## Artwork Attribution & Credits

- **Original Artwork Attribution (Frank Miller):** All underlying comic artwork featured across the 28 wallpapers is curated from across the web as a non-commercial fan tribute, and **all art credit belongs to Frank Miller** (and the respective original copyright holders / DC Comics). Every artwork was mounted uncropped at `2880×1800` (`400 DPI`) with strict aspect-ratio preservation.
- **Theme Engineering, Framing & Extras (`built by TECHAERIS`):** All theme configuration files, color palette definitions, offset prestige-comic framing and Noir Ink editions, `TDKF-Gotham-Ochre` XCursor/Hyprcursor pack (`cursors/TDKF-Gotham-Ochre/`), Lightning-Bat Fastfetch ASCII art (`fastfetch/`), and repository branding (`assets/tdkf-banner.png` & `assets/tdkf-logo.png`) were **built by Techaeris (Alex Hernandez)**.

---

## License

- **Theme Configuration & Bundled Original Assets ([MIT License](LICENSE)):** All theme configuration files, color palette definitions, TOML/CSS stylesheets, `TDKF-Gotham-Ochre` cursor suite (`cursors/TDKF-Gotham-Ochre/`), and `fastfetch` ASCII art (`fastfetch/`) are released under the **MIT License** ([`LICENSE`](LICENSE)).
- **Underlying Artwork:** The curated comic artwork remains the property of **Frank Miller** and respective copyright holders and is not covered by the MIT License.
