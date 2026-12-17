#!/usr/bin/env python3
"""Generate all 28 high-DPI (2880x1800 @ 400 DPI, 0% distortion) wallpapers for
"The Dark Knight Falls — A Tribute to Frank Miller" Omarchy 4.6+ theme.

Architecture:
  - Strict aspect-ratio containment: zero stretching, squishing, or cropping of
    any source artwork (portrait, 4:3, 5:4, 16:10, 16:9, or 3.58:1 panoramic).
  - Deep Gotham Midnight Ink (#0c1118) canvas with subtle vintage newsprint
    grain and fine graphic-novel ink crosshatching in outer margins, smoothly
    settling to exact #0c1118 along the outer 48px perimeter for seamless
    multi-monitor edge extension.
  - 22 Offset Comic-Plate Masters (tdkf_01..22):
      • 60% width framed panel (Left on odd plates, Right on even plates) with
        heavy #05070a black ink border and crisp 1px Utility Ochre (#c49e38)
        inner hairline rule.
      • 40% width prestige typography block: minimal bat-emblem accent, bold
        condensed 3-line stacked "THE / DARK KNIGHT / FALLS", 1px #c49e38 rule,
        "A TRIBUTE TO FRANK MILLER", sequential "PLATE XX // GOTHAM NOIR" in
        muted slate (#56606b), and bottom corner signature "built by TECHAERIS".
      • Plates 01–14: Prestige Color Plates (all 14 unique source artworks).
      • Plates 15–22: Companion Noir Ink Edition (flipped Left/Right layout).
  - 6 Full-Width Centered "Splash Page" Variants (tdkf_23..28):
      • Double-bordered centered splash panel with centered lower title block
        engineered for wide and multi-monitor setups.

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
      --source-dir "/path/to/frank-miller-source-artwork" \
      --output-dir backgrounds
"""

from __future__ import annotations

import argparse
import concurrent.futures
import math
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 2880
HEIGHT = 1800
DPI = (400, 400)

# Gotham Noir Palette (1986 Frank Miller Prestige Format)
GOTHAM_INK = (12, 17, 24)        # #0c1118 — Canvas base
PURE_INK = (5, 7, 10)            # #05070a — Heavy comic panel ink border
MAT_INK = (8, 11, 16)            # #080b10 — Archival dark panel bleed mat
WET_SLATE = (19, 26, 36)         # #131a24 — Dark surface
INKED_SHADOW = (23, 31, 41)      # #171f29 — Subtle ink edge / highlight
COWL_SHADOW = (36, 52, 71)       # #243447 — Deep cowl shadow
MUTED_SLATE = (86, 96, 107)      # #56606b — Plate label muted slate
RAIN_STEEL = (120, 138, 153)     # #788a99 — Subtle metallic ink
NEWSPRINT_ASH = (214, 216, 219)  # #d6d8db — Body ash off-white
STARK_WHITE = (244, 246, 248)    # #f4f6f8 — Stark cowl off-white
UTILITY_OCHRE = (196, 158, 56)   # #c49e38 — 1px hairline & bat emblem accent
SIGNAL_GOLD = (227, 188, 75)     # #e3bc4b — Bright bat-signal gold
BLOOD_CRIMSON = (168, 50, 50)    # #a83232 — Subtle crimson ink tone

TITLE_LINES = ("THE", "DARK KNIGHT", "FALLS")
SUBTITLE_TEXT = "A TRIBUTE TO FRANK MILLER"
BUILT_BY_TEXT = "built by TECHAERIS"


@dataclass(frozen=True)
class PlateSpec:
    plate_num: int
    slug: str
    filename: str
    layout: str       # "offset_left", "offset_right", "splash"
    edition: str      # "color" or "noir_ink"
    accent_preserve: str = "ochre"  # "ochre", "crimson", "cobalt", "none"


PLATES: list[PlateSpec] = [
    # --- 14 Prestige Color Offset Comic Plates (Odd = Art Left, Even = Art Right) ---
    PlateSpec(1,  "gotham_rain_left",          "Main Frank Miller wallpaper.png",                                                      "offset_left",  "color"),
    PlateSpec(2,  "lightning_leap_right",      "1162723-best-frank-miller-dark-knight-wallpaper-1920x1080.jpg",                        "offset_right", "color"),
    PlateSpec(3,  "battered_cowl_left",        "1163004-frank-miller-dark-knight-wallpaper-1912x2518-for-android-40.jpg",              "offset_left",  "color"),
    PlateSpec(4,  "crime_alley_showdown_right","1162715-frank-miller-dark-knight-wallpaper-1920x1080-for-4k.jpg",                      "offset_right", "color"),
    PlateSpec(5,  "issue_one_bolt_left",       "bmjxqyg-frank-miller-wallpaper.jpg",                                                   "offset_left",  "color"),
    PlateSpec(6,  "dark_knight_robin_right",   "1162793-widescreen-frank-miller-dark-knight-wallpaper-2560x1600-for-mac.jpg",          "offset_right", "color"),
    PlateSpec(7,  "tattered_sentinel_left",    "The Batkman Frank Miller.jpg",                                                         "offset_left",  "color"),
    PlateSpec(8,  "the_return_crest_right",    "jGuydGM-frank-miller-wallpaper.png",                                                   "offset_right", "color"),
    PlateSpec(9,  "cobalt_shadows_left",       "1162725-best-frank-miller-dark-knight-wallpaper-1920x1080-for-tablet.jpg",             "offset_left",  "color"),
    PlateSpec(10, "rooftop_watch_right",       "1162735-frank-miller-dark-knight-wallpaper-1920x1080-xiaomi.jpg",                      "offset_right", "color"),
    PlateSpec(11, "complete_works_left",       "0wr14Gr-frank-miller-wallpaper.jpg",                                                   "offset_left",  "color"),
    PlateSpec(12, "grit_and_rain_right",       "1162827-full-size-frank-miller-dark-knight-wallpaper-1920x1080-computer.jpg",          "offset_right", "color"),
    PlateSpec(13, "triptych_cowl_left",        "ToopgOv-frank-miller-wallpaper.jpg",                                                   "offset_left",  "color"),
    PlateSpec(14, "frank_miller_ink_right",    "frank-miller-1920-x-536-wallpaper-tchscc5sjxqjln1g.webp",                              "offset_right", "color"),

    # --- 8 Noir Ink Edition Offset Comic Plates (Flipped orientation for full layout flexibility) ---
    PlateSpec(15, "lightning_leap_noir_left",      "1162723-best-frank-miller-dark-knight-wallpaper-1920x1080.jpg",                    "offset_left",  "noir_ink", "cobalt"),
    PlateSpec(16, "gotham_rain_noir_right",        "Main Frank Miller wallpaper.png",                                                  "offset_right", "noir_ink", "ochre"),
    PlateSpec(17, "crime_alley_noir_left",         "1162715-frank-miller-dark-knight-wallpaper-1920x1080-for-4k.jpg",                  "offset_left",  "noir_ink", "crimson"),
    PlateSpec(18, "battered_cowl_noir_right",      "1163004-frank-miller-dark-knight-wallpaper-1912x2518-for-android-40.jpg",          "offset_right", "noir_ink", "cobalt"),
    PlateSpec(19, "dark_knight_robin_noir_left",   "1162793-widescreen-frank-miller-dark-knight-wallpaper-2560x1600-for-mac.jpg",      "offset_left",  "noir_ink", "ochre"),
    PlateSpec(20, "issue_one_bolt_noir_right",     "bmjxqyg-frank-miller-wallpaper.jpg",                                               "offset_right", "noir_ink", "cobalt"),
    PlateSpec(21, "rooftop_watch_noir_left",       "1162735-frank-miller-dark-knight-wallpaper-1920x1080-xiaomi.jpg",                  "offset_left",  "noir_ink", "ochre"),
    PlateSpec(22, "tattered_sentinel_noir_right",  "The Batkman Frank Miller.jpg",                                                     "offset_right", "noir_ink", "ochre"),

    # --- 6 Full-Width Centered "Splash Page" Variants (Double borders + lower prestige title block) ---
    PlateSpec(23, "splash_gotham_rain",            "Main Frank Miller wallpaper.png",                                                  "splash",       "color"),
    PlateSpec(24, "splash_lightning_leap",         "1162723-best-frank-miller-dark-knight-wallpaper-1920x1080.jpg",                    "splash",       "color"),
    PlateSpec(25, "splash_crime_alley_showdown",   "1162715-frank-miller-dark-knight-wallpaper-1920x1080-for-4k.jpg",                  "splash",       "color"),
    PlateSpec(26, "splash_dark_knight_robin",      "1162793-widescreen-frank-miller-dark-knight-wallpaper-2560x1600-for-mac.jpg",      "splash",       "color"),
    PlateSpec(27, "splash_issue_one_bolt",         "bmjxqyg-frank-miller-wallpaper.jpg",                                               "splash",       "color"),
    PlateSpec(28, "splash_frank_miller_ink",       "frank-miller-1920-x-536-wallpaper-tchscc5sjxqjln1g.webp",                          "splash",       "color"),
]


def resolve_font_path(candidates: list[str], fallback_pattern: str) -> str:
    for name in candidates:
        try:
            out = subprocess.check_output(
                ["fc-match", "-f", "%{file}\n%{family}", name],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip().splitlines()
            if len(out) >= 2 and Path(out[0]).is_file():
                base = name.split(":")[0].lower()
                if base in out[1].lower():
                    return out[0]
        except Exception:
            continue
    out = subprocess.check_output(
        ["fc-match", "-f", "%{file}", fallback_pattern],
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()
    if out and Path(out).is_file():
        return out
    raise RuntimeError(f"Could not resolve font for {candidates}")


class FontBank:
    def __init__(self) -> None:
        # Heavy, bold, condensed prestige graphic-novel display typeface
        self.display_cond = resolve_font_path(
            [
                "Tw Cen MT Condensed Extra Bold",
                "Franklin Gothic Demi Cond",
                "Impact",
                "Bahnschrift:style=Bold Condensed",
                "Arial Narrow:weight=bold",
                "Adwaita Sans:weight=black",
            ],
            "sans:bold",
        )
        # Clean condensed/geometric uppercase for subtitle
        self.sub_sans = resolve_font_path(
            [
                "Franklin Gothic Medium Cond",
                "Bahnschrift:style=SemiBold Condensed",
                "Adwaita Sans:weight=semibold",
                "Liberation Sans:weight=bold",
            ],
            "sans:bold",
        )
        # Crisp monospace for plate index & signature
        self.mono_med = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:weight=medium",
                "JetBrainsMono Nerd Font:weight=regular",
                "Adwaita Mono:weight=regular",
                "Liberation Mono",
            ],
            "monospace",
        )
        self.mono_bold = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:weight=bold",
                "Adwaita Mono:weight=bold",
                "Liberation Mono:weight=bold",
            ],
            "monospace:bold",
        )
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, kind: str, size: int) -> ImageFont.FreeTypeFont:
        key = (kind, size)
        if key not in self._cache:
            self._cache[key] = ImageFont.truetype(getattr(self, kind), size)
        return self._cache[key]


def measure_tracked(font: ImageFont.FreeTypeFont, text: str, tracking: float) -> tuple[float, float]:
    if not text:
        return 0.0, 0.0
    total_w = 0.0
    max_h = 0.0
    for i, ch in enumerate(text):
        bbox = font.getbbox(ch)
        total_w += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
        max_h = max(max_h, bbox[3] - bbox[1])
    return total_w, max_h


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    pos: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, ...],
    tracking: float = 0.0,
    align: str = "left",
) -> float:
    total_w, _ = measure_tracked(font, text, tracking)
    x, y = pos
    if align == "center":
        x -= total_w / 2.0
    elif align == "right":
        x -= total_w
    cur_x = x
    for i, ch in enumerate(text):
        draw.text((cur_x, y), ch, font=font, fill=fill)
        cur_x += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
    return total_w


# ---------------------------------------------------------------------------
# 1. Gotham Noir Newsprint & Fine Crosshatch Ink Canvas
# ---------------------------------------------------------------------------

def make_gotham_noir_canvas(seed: int, layout: str) -> Image.Image:
    """Create a deep Gotham Midnight Ink (#0c1118) canvas with subtle matte
    vintage newsprint grain and fine comic-book ink crosshatching in outer margins.

    Outer 48px border settles smoothly to exact #0c1118 so multi-monitor edge
    extension (16:9, 21:9, 32:9, portrait) is 100% seamless and borderless.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)

    # Smooth edge fade -> exact #0c1118 along outer 48px border
    edge_x = np.minimum(xx, WIDTH - 1 - xx)
    edge_y = np.minimum(yy, HEIGHT - 1 - yy)
    edge_mask = np.clip(np.minimum(edge_x, edge_y) / 48.0, 0.0, 1.0)

    # Subtle ambient cold rain-slate spotlight near the artwork/title balance
    cx = 0.34 if layout == "offset_left" else (0.66 if layout == "offset_right" else 0.50)
    cy = 0.48 if layout != "splash" else 0.44
    nx = (xx / WIDTH) - cx
    ny = (yy / HEIGHT) - cy
    dist = np.sqrt((nx * 1.15) ** 2 + (ny * 1.38) ** 2)
    ambient = (np.clip(1.0 - dist / 0.78, 0.0, 1.0) ** 2.1) * edge_mask

    # Very subtle matte vintage newsprint paper grain (fine + medium fiber)
    fine_grain = rng.normal(0.0, 1.10, size=(HEIGHT, WIDTH)).astype(np.float32)
    med_low = rng.normal(0.0, 1.0, size=(HEIGHT // 6, WIDTH // 6)).astype(np.float32)
    med_img = Image.fromarray(np.clip(med_low * 32 + 128, 0, 255).astype(np.uint8), mode="L")
    paper_fiber = (
        np.asarray(med_img.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR), dtype=np.float32) - 128.0
    ) / 32.0

    # Fine comic-book ink crosshatching localized subtly to the outer margin zones
    # (never noisy in the center — adds authentic hand-inked Frank Miller depth)
    dx_center = np.abs(xx / WIDTH - 0.5) * 2.0
    dy_center = np.abs(yy / HEIGHT - 0.5) * 2.0
    margin_weight = np.clip((np.maximum(dx_center, dy_center) - 0.62) / 0.38, 0.0, 1.0) * edge_mask

    # Crisp 45-degree primary hatch + secondary counter-hatch
    hatch_a = (((xx + yy).astype(np.int32) % 11) == 0).astype(np.float32)
    hatch_b = (((xx - yy + 4096).astype(np.int32) % 17) == 0).astype(np.float32)
    # Break lines slightly with low-freq paper modulation so it feels hand-inked
    ink_mod = np.clip(0.65 + 0.35 * paper_fiber, 0.25, 1.0)
    crosshatch = (hatch_a * 0.70 + hatch_b * 0.45) * margin_weight * ink_mod

    # Assemble deep Gotham Midnight Ink (#0c1118) with subtle newsprint & crosshatch
    tex = (fine_grain * 0.95 + paper_fiber * 1.15) * edge_mask
    r = GOTHAM_INK[0] + ambient * 5.2 + tex * 0.85 - crosshatch * 3.8
    g = GOTHAM_INK[1] + ambient * 6.8 + tex * 0.90 - crosshatch * 4.4
    b = GOTHAM_INK[2] + ambient * 9.2 + tex * 0.98 - crosshatch * 5.2

    arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


# ---------------------------------------------------------------------------
# 2. Artwork Preparation (Zero-Distortion Aspect Containment + Optional Noir Ink)
# ---------------------------------------------------------------------------

def prepare_artwork(
    src_path: Path,
    max_w: int,
    max_h: int,
    edition: str,
    accent_preserve: str,
    seed: int,
) -> tuple[Image.Image, float, float]:
    """Load source artwork and scale strictly preserving native aspect ratio.

    Returns (prepared_rgb_image, native_aspect_ratio, rendered_aspect_ratio).
    Zero stretching, zero squishing, zero cropping.
    """
    with Image.open(src_path) as raw:
        rgb = raw.convert("RGB")
        src_w, src_h = rgb.size

    native_ar = src_w / src_h
    scale = min(max_w / src_w, max_h / src_h)
    new_w = max(1, int(round(src_w * scale)))
    new_h = max(1, int(round(src_h * scale)))
    # Clamp safety in case rounding overshoots by 1px
    if new_w > max_w:
        new_w = max_w
        new_h = max(1, int(round(new_w / native_ar)))
    if new_h > max_h:
        new_h = max_h
        new_w = max(1, int(round(new_h * native_ar)))

    resized = rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    rendered_ar = new_w / new_h

    if edition == "color":
        # Respect the original Frank Miller colors completely; apply only an
        # ultra-delicate newsprint finish so every plate integrates into #0c1118.
        arr = np.asarray(resized, dtype=np.float32) / 255.0
        rng = np.random.default_rng(seed)
        grain = rng.normal(0.0, 0.0055, size=(new_h, new_w, 1)).astype(np.float32)
        arr = np.clip(arr + grain, 0.0, 1.0)
        return Image.fromarray((arr * 255.0).astype(np.uint8), mode="RGB"), native_ar, rendered_ar

    # --- Companion "Noir Ink Edition" (Sin City / 1986 prestige ink treatment) ---
    arr = np.asarray(resized, dtype=np.float32) / 255.0
    r_c, g_c, b_c = arr[..., 0], arr[..., 1], arr[..., 2]
    luma = 0.2126 * r_c + 0.7152 * g_c + 0.0722 * b_c

    # Crisp inked S-curve contrast while preserving dark Gotham shadows (#0c1118)
    luma_s = np.clip((luma - 0.06) / 0.88, 0.0, 1.0)
    luma_s = np.power(luma_s, 0.92)
    luma_ink = 0.045 + 0.905 * (3.0 * luma_s * luma_s - 2.0 * luma_s * luma_s * luma_s) * 0.45 + 0.55 * luma_s * 0.905

    # Cool newsprint-ink silver duotone base (shadows -> #0c1118, highlights -> #eef1f5)
    base = np.zeros_like(arr)
    base[..., 0] = 0.047 + luma_ink * 0.885
    base[..., 1] = 0.067 + luma_ink * 0.885
    base[..., 2] = 0.094 + luma_ink * 0.880

    # Selective prestige ink accent retention (ochre belt / crimson sky / cobalt lightning)
    if accent_preserve == "crimson":
        mask = np.clip((r_c - np.maximum(g_c, b_c) * 1.15) * 2.6, 0.0, 1.0)
        accent_rgb = np.stack([
            np.clip(r_c * 0.92, 0, 1),
            np.clip(g_c * 0.55, 0, 1),
            np.clip(b_c * 0.45, 0, 1),
        ], axis=-1)
        out = base * (1.0 - mask[..., None] * 0.72) + accent_rgb * (mask[..., None] * 0.72)
    elif accent_preserve == "ochre":
        warmth = np.minimum(r_c, g_c) - b_c
        mask = np.clip((warmth - 0.12) * 2.8, 0.0, 1.0)
        accent_rgb = np.stack([
            np.clip(0.77 * (0.45 + luma_ink * 0.75), 0, 1),
            np.clip(0.62 * (0.45 + luma_ink * 0.75), 0, 1),
            np.clip(0.22 * (0.45 + luma_ink * 0.75), 0, 1),
        ], axis=-1)
        out = base * (1.0 - mask[..., None] * 0.70) + accent_rgb * (mask[..., None] * 0.70)
    elif accent_preserve == "cobalt":
        blue_dom = b_c - np.maximum(r_c, g_c)
        mask = np.clip((blue_dom - 0.08) * 2.4, 0.0, 1.0)
        accent_rgb = np.stack([
            np.clip(0.29 * (0.45 + luma_ink * 0.75), 0, 1),
            np.clip(0.39 * (0.45 + luma_ink * 0.75), 0, 1),
            np.clip(0.50 * (0.45 + luma_ink * 0.75), 0, 1),
        ], axis=-1)
        out = base * (1.0 - mask[..., None] * 0.58) + accent_rgb * (mask[..., None] * 0.58)
    else:
        out = base

    rng = np.random.default_rng(seed)
    grain = rng.normal(0.0, 0.0085, size=(new_h, new_w, 1)).astype(np.float32)
    out = np.clip(out + grain, 0.0, 1.0)
    return Image.fromarray((out * 255.0).astype(np.uint8), mode="RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 3. Minimal Frank Miller 1986 Bat-Signal / Cowl Emblem Vector Accent
# ---------------------------------------------------------------------------

def draw_miller_bat_emblem(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    width: float,
    color: tuple[int, int, int, int] = (*UTILITY_OCHRE, 235),
    ring_color: tuple[int, int, int, int] | None = (*UTILITY_OCHRE, 110),
) -> None:
    """Draw a minimal, stark, heavy-winged 1986 Dark Knight bat emblem.

    Uses the iconic blocky, broad-chested, short-eared silhouette associated with
    Frank Miller's 1986 prestige graphic novel — rendered crisply with clean
    symmetric polygon geometry.
    """
    sx = width / 100.0
    sy = width / 100.0

    # Optional subtle searchlight oval frame around the bat emblem
    if ring_color is not None:
        rx = width * 0.62
        ry = width * 0.34
        draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=ring_color, width=1)
        # Tiny architectural searchlight cross-ticks at 3 & 9 o'clock
        tk = max(5.0, width * 0.08)
        draw.line([(cx - rx - tk, cy), (cx - rx + 3, cy)], fill=ring_color, width=1)
        draw.line([(cx + rx - 3, cy), (cx + rx + tk, cy)], fill=ring_color, width=1)

    # Half-profile in normalized (-50..+50, -24..+24) coordinates, mirrored cleanly.
    # Iconic 1986 Frank Miller Dark Knight Returns broad-chested, sharp-eared bat silhouette.
    right_half = [
        (0.0, -10.0),    # Center crown between ears
        (4.2, -10.5),    # Inner ear base
        (6.8, -21.0),    # Sharp upright cowl ear apex
        (10.8, -12.0),   # Outer ear descent
        (17.5, -13.5),   # Broad shoulder crest
        (32.0, -17.5),   # Sweeping upper wing ridge
        (50.0, -20.0),   # Razor wingtip apex
        (45.0, -4.0),    # Outer wing sweep down
        (39.5, 7.5),     # Outer wingtip lower flare
        (31.5, 4.5),     # Outer scallop arch
        (24.5, 13.5),    # Mid scallop point
        (16.0, 9.5),     # Inner scallop arch
        (9.5, 16.5),     # Inner flank point
        (4.5, 14.0),     # Tail root
        (0.0, 21.5),     # Center tail apex
    ]
    left_half = [(-x, y) for (x, y) in reversed(right_half[1:-1])]
    poly = [(cx + x * sx, cy + y * sy) for (x, y) in (right_half + left_half)]
    draw.polygon(poly, fill=color)


# ---------------------------------------------------------------------------
# 4. Panel Framing & Drop Shadow Helpers
# ---------------------------------------------------------------------------

def add_drop_shadow(
    canvas: Image.Image,
    box: tuple[int, int, int, int],
    blur: int = 34,
    alpha: int = 210,
    offset: tuple[int, int] = (0, 14),
) -> Image.Image:
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    x0, y0, x1, y1 = box
    ox, oy = offset
    sd.rectangle([x0 + ox, y0 + oy, x1 + ox, y1 + oy], fill=(2, 3, 5, alpha))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(canvas, shadow)


def draw_registration_ticks(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    color: tuple[int, int, int, int],
    gap: int = 10,
    length: int = 22,
) -> None:
    """Subtle prestige graphic-novel print registration crop marks at panel corners."""
    x0, y0, x1, y1 = box
    # Top-left
    draw.line([(x0 - gap - length, y0), (x0 - gap, y0)], fill=color, width=1)
    draw.line([(x0, y0 - gap - length), (x0, y0 - gap)], fill=color, width=1)
    # Top-right
    draw.line([(x1 + gap, y0), (x1 + gap + length, y0)], fill=color, width=1)
    draw.line([(x1, y0 - gap - length), (x1, y0 - gap)], fill=color, width=1)
    # Bottom-left
    draw.line([(x0 - gap - length, y1), (x0 - gap, y1)], fill=color, width=1)
    draw.line([(x0, y1 + gap), (x0, y1 + gap + length)], fill=color, width=1)
    # Bottom-right
    draw.line([(x1 + gap, y1), (x1 + gap + length, y1)], fill=color, width=1)
    draw.line([(x1, y1 + gap), (x1, y1 + gap + length)], fill=color, width=1)


def mount_comic_panel(
    canvas: Image.Image,
    panel_box: tuple[int, int, int, int],
    art_img: Image.Image,
    double_border: bool = False,
) -> Image.Image:
    """Mount uncropped art_img centered inside a heavy #05070a black ink comic
    panel enclosing a crisp 1px Utility Ochre (#c49e38) inner hairline rule.
    """
    px0, py0, px1, py1 = panel_box
    canvas = add_drop_shadow(canvas, panel_box, blur=36, alpha=215, offset=(0, 14))

    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Optional outer double-border hairline (for Splash Page variants)
    if double_border:
        d.rectangle([px0 - 12, py0 - 12, px1 + 12, py1 + 12], outline=(*UTILITY_OCHRE, 145), width=1)
        d.rectangle([px0 - 6, py0 - 6, px1 + 6, py1 + 6], outline=(*PURE_INK, 255), width=5)

    # Heavy black ink comic border (#05070a) + archival dark mat (#080b10) inside
    d.rectangle([px0, py0, px1, py1], fill=(*PURE_INK, 255))
    # Subtle outer bevel edge so the pure ink frame separates cleanly from #0c1118
    d.rectangle([px0, py0, px1, py1], outline=(*INKED_SHADOW, 220), width=1)

    ink_w = 18
    ochre_inset = ink_w  # Crisp 1px Utility Ochre (#c49e38) inner hairline rule
    mat_x0, mat_y0 = px0 + ochre_inset, py0 + ochre_inset
    mat_x1, mat_y1 = px1 - ochre_inset, py1 - ochre_inset

    # Archival dark bleed mat inside the ochre rule
    d.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], fill=(*MAT_INK, 255))
    # Crisp 1px Utility Ochre (#c49e38) inner hairline rule
    d.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], outline=(*UTILITY_OCHRE, 240), width=1)

    # Subtle print registration crop marks outside outer corners
    reg_pad = 14 if double_border else 0
    draw_registration_ticks(
        d,
        (px0 - reg_pad, py0 - reg_pad, px1 + reg_pad, py1 + reg_pad),
        (*UTILITY_OCHRE, 115),
        gap=12,
        length=20,
    )

    canvas = Image.alpha_composite(canvas, ov)

    # Center the aspect-ratio-preserved artwork inside the matted opening
    aw, ah = art_img.size
    inner_w = mat_x1 - mat_x0
    inner_h = mat_y1 - mat_y0
    ax = mat_x0 + (inner_w - aw) // 2
    ay = mat_y0 + (inner_h - ah) // 2

    canvas.paste(art_img.convert("RGBA"), (ax, ay))

    # Crisp 1px ink outline hugging the artwork edge (separates art cleanly from dark mat)
    art_edge = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ad = ImageDraw.Draw(art_edge)
    ad.rectangle([ax - 1, ay - 1, ax + aw, ay + ah], outline=(*PURE_INK, 245), width=2)
    ad.rectangle([ax, ay, ax + aw - 1, ay + ah - 1], outline=(*INKED_SHADOW, 120), width=1)
    # Re-assert the 1px Utility Ochre inner hairline rule on top so it stays razor crisp
    ad.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], outline=(*UTILITY_OCHRE, 245), width=1)
    return Image.alpha_composite(canvas, art_edge)


# ---------------------------------------------------------------------------
# 5. Layout A: Offset Comic-Plate Composition (60% Framed Panel / 40% Typography)
# ---------------------------------------------------------------------------

def render_offset_plate(spec: PlateSpec, src_path: Path, fonts: FontBank) -> tuple[Image.Image, float, float]:
    canvas = make_gotham_noir_canvas(seed=198600 + spec.plate_num * 37, layout=spec.layout)

    margin_x = 128
    margin_y = 116
    gutter = 84

    # 60% / 40% architectural column split within the printable safe area
    usable_w = WIDTH - margin_x * 2 - gutter
    panel_w = int(round(usable_w * 0.60))
    typo_w = usable_w - panel_w
    panel_h = HEIGHT - margin_y * 2

    if spec.layout == "offset_left":
        panel_x0 = margin_x
        typo_x0 = panel_x0 + panel_w + gutter
    else:
        typo_x0 = margin_x
        panel_x0 = typo_x0 + typo_w + gutter

    zone_box = (panel_x0, margin_y, panel_x0 + panel_w, margin_y + panel_h)

    # Interior opening for artwork:
    # 18px heavy black ink border + 1px ochre rule + 18px uniform dark archival mat = 36px per side
    frame_pad = 36
    max_art_w = panel_w - frame_pad * 2
    max_art_h = panel_h - frame_pad * 2

    art_img, native_ar, rendered_ar = prepare_artwork(
        src_path=src_path,
        max_w=max_art_w,
        max_h=max_art_h,
        edition=spec.edition,
        accent_preserve=spec.accent_preserve,
        seed=8600 + spec.plate_num * 19,
    )

    # Proportionally hug the exact aspect-preserved artwork with a uniform archival mat,
    # centered cleanly inside the 60% panel zone — zero distortion AND zero awkward voids!
    aw, ah = art_img.size
    fitted_w = aw + frame_pad * 2
    fitted_h = ah + frame_pad * 2
    zx0, zy0, zx1, zy1 = zone_box
    fx0 = zx0 + ((zx1 - zx0) - fitted_w) // 2
    fy0 = zy0 + ((zy1 - zy0) - fitted_h) // 2
    panel_box = (fx0, fy0, fx0 + fitted_w, fy0 + fitted_h)

    canvas = mount_comic_panel(canvas, panel_box, art_img, double_border=False)

    # --- 40% Typography Block ---
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    typo_cx = typo_x0 + typo_w / 2.0

    # Vertical composition inside typography column (cleanly centered optically)
    f_the = fonts.get("display_cond", 96)
    f_title = fonts.get("display_cond", 162)
    f_sub = fonts.get("sub_sans", 31)
    f_plate = fonts.get("mono_bold", 23)
    f_edition = fonts.get("mono_med", 18)
    f_sig = fonts.get("mono_med", 21)

    # Measure the 3-line stacked title to vertically center the entire hero block cleanly
    _, h_the = measure_tracked(f_the, TITLE_LINES[0], 14)
    _, h_mid = measure_tracked(f_title, TITLE_LINES[1], 5)
    _, h_bot = measure_tracked(f_title, TITLE_LINES[2], 8)

    emblem_h = 84
    emblem_gap = 56
    title_gap_1 = 22
    title_gap_2 = 22
    rule_gap_top = 46
    rule_gap_bot = 38
    sub_h = 34
    plate_gap = 30
    plate_h = 26
    ed_gap = 18
    ed_h = 22 if spec.edition == "noir_ink" else 0

    block_h = (
        emblem_h + emblem_gap + h_the + title_gap_1 + h_mid + title_gap_2 + h_bot
        + rule_gap_top + 1 + rule_gap_bot + sub_h + plate_gap + plate_h + (ed_gap + ed_h if ed_h else 0)
    )
    # Slight optical lift above exact midpoint (-26px)
    cur_y = (HEIGHT - block_h) / 2.0 - 26.0

    # 1. Minimal Frank Miller Bat-Signal / Cowl Emblem Accent
    draw_miller_bat_emblem(
        d,
        cx=typo_cx,
        cy=cur_y + emblem_h / 2.0,
        width=132.0,
        color=(*UTILITY_OCHRE, 240),
        ring_color=(*UTILITY_OCHRE, 115),
    )
    cur_y += emblem_h + emblem_gap

    # 2. Stacked 3-Line Authoritative Graphic-Novel Title ("THE / DARK KNIGHT / FALLS")
    # Line 1: "THE" flanked by delicate Utility Ochre ticks
    w_the, _ = measure_tracked(f_the, TITLE_LINES[0], 14)
    draw_tracked_text(d, (typo_cx, cur_y), TITLE_LINES[0], f_the, (*STARK_WHITE, 252), tracking=14, align="center")
    flank_y = cur_y + h_the * 0.56
    flank_len = 56
    d.line([(typo_cx - w_the / 2.0 - 22 - flank_len, flank_y), (typo_cx - w_the / 2.0 - 22, flank_y)], fill=(*UTILITY_OCHRE, 185), width=1)
    d.line([(typo_cx + w_the / 2.0 + 22, flank_y), (typo_cx + w_the / 2.0 + 22 + flank_len, flank_y)], fill=(*UTILITY_OCHRE, 185), width=1)
    cur_y += h_the + title_gap_1

    # Line 2: "DARK KNIGHT"
    # Auto-fit slightly if condensed font is wider than column
    w_mid, _ = measure_tracked(f_title, TITLE_LINES[1], 5)
    f_mid = f_title
    if w_mid > typo_w - 40:
        scaled_sz = int(162 * (typo_w - 40) / w_mid)
        f_mid = fonts.get("display_cond", scaled_sz)
    draw_tracked_text(d, (typo_cx, cur_y), TITLE_LINES[1], f_mid, (*STARK_WHITE, 255), tracking=5, align="center")
    cur_y += h_mid + title_gap_2

    # Line 3: "FALLS"
    draw_tracked_text(d, (typo_cx, cur_y), TITLE_LINES[2], f_mid, (*STARK_WHITE, 255), tracking=10, align="center")
    cur_y += h_bot + rule_gap_top

    # 3. Crisp 1px Utility Ochre (#c49e38) Hairline Rule
    rule_w = min(typo_w - 110, 560)
    d.line([(typo_cx - rule_w / 2.0, cur_y), (typo_cx + rule_w / 2.0, cur_y)], fill=(*UTILITY_OCHRE, 245), width=1)
    # Tiny centered ochre diamond node on the rule
    d.polygon([
        (typo_cx, cur_y - 4), (typo_cx + 4, cur_y),
        (typo_cx, cur_y + 4), (typo_cx - 4, cur_y),
    ], fill=(*SIGNAL_GOLD, 240))
    cur_y += 1 + rule_gap_bot

    # 4. Subtitle: "A TRIBUTE TO FRANK MILLER"
    draw_tracked_text(
        d,
        (typo_cx, cur_y),
        SUBTITLE_TEXT,
        f_sub,
        (*STARK_WHITE, 232),
        tracking=7.5,
        align="center",
    )
    cur_y += sub_h + plate_gap

    # 5. Plate Label: "PLATE [XX] // GOTHAM NOIR" in muted slate (#56606b)
    plate_label = f"PLATE {spec.plate_num:02d} // GOTHAM NOIR"
    draw_tracked_text(
        d,
        (typo_cx, cur_y),
        plate_label,
        f_plate,
        (*MUTED_SLATE, 255),
        tracking=4.2,
        align="center",
    )

    if spec.edition == "noir_ink":
        cur_y += plate_h + ed_gap
        draw_tracked_text(
            d,
            (typo_cx, cur_y),
            "NOIR INK EDITION",
            f_edition,
            (*UTILITY_OCHRE, 175),
            tracking=5.5,
            align="center",
        )

    # Subtle vertical graphic-novel column rule accent at top & bottom of typography side
    d.line([(typo_cx, margin_y + 6), (typo_cx, margin_y + 48)], fill=(*MUTED_SLATE, 110), width=1)

    # 6. Bottom Corner Signature: "built by TECHAERIS"
    sig_y = HEIGHT - margin_y - 26
    if spec.layout == "offset_left":
        sig_x = WIDTH - margin_x
        draw_tracked_text(d, (sig_x, sig_y), BUILT_BY_TEXT, f_sig, (*MUTED_SLATE, 235), tracking=2.6, align="right")
    else:
        sig_x = margin_x
        draw_tracked_text(d, (sig_x, sig_y), BUILT_BY_TEXT, f_sig, (*MUTED_SLATE, 235), tracking=2.6, align="left")

    canvas = Image.alpha_composite(canvas, ov)
    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 6. Layout B: Full-Width Centered "Splash Page" Variants (Plates 23–28)
# ---------------------------------------------------------------------------

def render_splash_plate(spec: PlateSpec, src_path: Path, fonts: FontBank) -> tuple[Image.Image, float, float]:
    canvas = make_gotham_noir_canvas(seed=198600 + spec.plate_num * 37, layout="splash")

    # Wide centered splash zone occupying upper ~72% of canvas, lower ~20% for title masthead
    margin_x = 180
    top_y = 96
    zone_w = WIDTH - margin_x * 2
    zone_h = 1236

    frame_pad = 36
    max_art_w = zone_w - frame_pad * 2
    max_art_h = zone_h - frame_pad * 2

    art_img, native_ar, rendered_ar = prepare_artwork(
        src_path=src_path,
        max_w=max_art_w,
        max_h=max_art_h,
        edition=spec.edition,
        accent_preserve=spec.accent_preserve,
        seed=8600 + spec.plate_num * 19,
    )

    aw, ah = art_img.size
    fitted_w = aw + frame_pad * 2
    fitted_h = ah + frame_pad * 2
    fx0 = margin_x + (zone_w - fitted_w) // 2
    fy0 = top_y + (zone_h - fitted_h) // 2
    panel_box = (fx0, fy0, fx0 + fitted_w, fy0 + fitted_h)

    canvas = mount_comic_panel(canvas, panel_box, art_img, double_border=True)

    # --- Centered Lower Prestige Title Block ---
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    cx = WIDTH / 2.0
    base_y = top_y + zone_h + 52

    f_title = fonts.get("display_cond", 92)
    f_sub = fonts.get("sub_sans", 27)
    f_plate = fonts.get("mono_bold", 22)
    f_sig = fonts.get("mono_med", 20)

    # Minimal bat emblem centered above title (bridging the splash frame and masthead)
    draw_miller_bat_emblem(
        d,
        cx=cx,
        cy=base_y + 18,
        width=96.0,
        color=(*UTILITY_OCHRE, 240),
        ring_color=(*UTILITY_OCHRE, 110),
    )

    # Title in bold condensed stark off-white
    title_y = base_y + 60
    draw_tracked_text(
        d,
        (cx, title_y),
        "THE DARK KNIGHT FALLS",
        f_title,
        (*STARK_WHITE, 255),
        tracking=9.0,
        align="center",
    )

    # 1px Utility Ochre hairline rule
    rule_y = title_y + 98
    rule_w = 780
    d.line([(cx - rule_w / 2.0, rule_y), (cx + rule_w / 2.0, rule_y)], fill=(*UTILITY_OCHRE, 240), width=1)
    d.polygon([
        (cx, rule_y - 4), (cx + 4, rule_y),
        (cx, rule_y + 4), (cx - 4, rule_y),
    ], fill=(*SIGNAL_GOLD, 240))

    # Subtitle
    sub_y = rule_y + 24
    draw_tracked_text(
        d,
        (cx, sub_y),
        SUBTITLE_TEXT,
        f_sub,
        (*STARK_WHITE, 228),
        tracking=8.0,
        align="center",
    )

    # Plate label in muted slate (#56606b)
    plate_y = sub_y + 44
    plate_label = f"PLATE {spec.plate_num:02d} // GOTHAM NOIR  •  SPLASH EDITION"
    draw_tracked_text(
        d,
        (cx, plate_y),
        plate_label,
        f_plate,
        (*MUTED_SLATE, 255),
        tracking=4.0,
        align="center",
    )

    # Bottom-right signature
    draw_tracked_text(
        d,
        (WIDTH - margin_x + 12, HEIGHT - 84),
        BUILT_BY_TEXT,
        f_sig,
        (*MUTED_SLATE, 235),
        tracking=2.6,
        align="right",
    )

    canvas = Image.alpha_composite(canvas, ov)
    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 7. Parallel Generation Driver
# ---------------------------------------------------------------------------

def generate_one(spec: PlateSpec, source_dir: Path, output_dir: Path) -> str:
    fonts = FontBank()
    src_path = source_dir / spec.filename
    if not src_path.is_file():
        raise FileNotFoundError(f"Missing source artwork: {src_path}")

    if spec.layout == "splash":
        img, native_ar, rendered_ar = render_splash_plate(spec, src_path, fonts)
    else:
        img, native_ar, rendered_ar = render_offset_plate(spec, src_path, fonts)

    assert img.size == (WIDTH, HEIGHT), f"Expected {(WIDTH, HEIGHT)}, got {img.size}"
    ar_err = abs(native_ar - rendered_ar) / native_ar
    assert ar_err < 0.01, f"Aspect ratio drift too large for {spec.slug}: {ar_err:.4%}"

    out_name = f"tdkf_{spec.plate_num:02d}_{spec.slug}.png"
    out_path = output_dir / out_name
    img.save(out_path, format="PNG", dpi=DPI, optimize=True)
    return f"  [{spec.plate_num:02d}/28] {out_name}  ({WIDTH}x{HEIGHT} @ {DPI[0]} DPI, AR={native_ar:.3f}->{rendered_ar:.3f}, err={ar_err:.3%})"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 28 high-DPI The Dark Knight Falls wallpapers.")
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=Path("./source-artwork"),
        help="Directory containing source Frank Miller artwork",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "backgrounds",
        help="Output directory for generated 2880x1800 @ 400 DPI PNG wallpapers",
    )
    parser.add_argument(
        "--only",
        type=int,
        nargs="*",
        default=None,
        help="Optional plate numbers to render (for quick previews)",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Parallel worker count",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    targets = [p for p in PLATES if not args.only or p.plate_num in args.only]

    print(f"Generating {len(targets)} Gotham Noir wallpapers ({WIDTH}x{HEIGHT} @ {DPI[0]} DPI)...")
    results: list[str] = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(generate_one, spec, args.source_dir, args.output_dir) for spec in targets]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    for line in sorted(results):
        print(line)
    print(f"Done: {len(results)} wallpapers generated with 0% distortion in {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
