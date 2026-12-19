#!/usr/bin/env python3
"""Generate all 20 native 2880x1800 (16:10) Rohan-framed WebP wallpapers for
"Middle Earth: To War!" (`middle-earth-to-war`) Omarchy 4.6+ theme.

Architecture:
  - Strict aspect-ratio containment: zero cropping, stretching, or distortion of
    Dogan Ural's 20 original 1024x2048 portrait plates or their baked-in lore text.
  - Background Field: rich Rohan forest green (#1f3324 center softly vignetting to
    #18291d with refined woven tapestry grain), framed by an ornate gilded gold outer
    border (#d9a441 / #f0c465 / #b38867) with sculpted heraldic corner accents.
  - Center: the vertical portrait plate (790x1580, exact 1:2 ratio) nested cleanly
    inside a crisp thin double-gold inner bevel with subtle shadow depth.
  - Balanced Flanking Panels (no dead space):
      * Left Flank: minimalist dark pine-charcoal (#101410) vertical chronicle strip
        with subtle gold hairline borders displaying the plate number (01 / 20 .. 20 / 20),
        "MIDDLE EARTH: TO WAR!", and the chapter/subject label.
      * Right Flank: matching dark pine-charcoal (#101410) hanging banner silhouette
        suspended from a gilded spear-rod, featuring crisp gilded heraldic line-art
        (alternating Rohan sun/horse emblem, Elven star, and sword/spear motif) and
        "ART BY DOGAN URAL" credit at the base.
  - Output: crisp WebP (-quality 82, stripped metadata) inside `backgrounds/`.

Artwork Attribution:
  All 20 original portrait plates ("Battles of Middle-earth — Chapter I: The War
  of the Last Alliance") are created by Dogan Ural. The MIT License does NOT apply
  to Dogan Ural's artwork.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import io
import math
import subprocess
import xml.sax.saxutils as sax
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

WIDTH = 2880
HEIGHT = 1800

# Strict 1:2 portrait placement in center (1024x2048 -> 790x1580)
ART_W = 790
ART_H = 1580
ART_X = (WIDTH - ART_W) // 2   # 1045
ART_Y = (HEIGHT - ART_H) // 2  # 110

# Palette tokens (Middle Earth: To War!)
PINE_CHARCOAL = "#101410"
SHADOW_VALLEY = "#0a0d0a"
WEATHERED_TIMBER = "#1f241c"
ROHAN_GREEN_CENTER = (35, 58, 41)   # Slightly luminous #1f3324 center lift
ROHAN_GREEN_MID = (31, 51, 36)      # #1f3324 Rohan Forest Green
ROHAN_GREEN_EDGE = (24, 41, 29)     # #18291d Deep Forest Vignette
WARM_CREAM = "#e8dec6"
IVORY_BANNER = "#faf4e4"
AGED_STONE = "#8e8a78"
ROHAN_GOLD = "#d9a441"
BRIGHT_GOLD = "#f0c465"
HORSE_BRONZE = "#b38867"
PLAINS_GREEN = "#5fa85a"


@dataclass(frozen=True)
class PlateSpec:
    num: int
    source_file: str
    slug: str
    title_lines: tuple[str, ...]
    subtitle: str
    motif: str  # "rohan" | "elven" | "sword"


PLATES: list[PlateSpec] = [
    PlateSpec(1,  "HZ7EkH8W0AABLQE.jpeg", "01-war-of-the-last-alliance",   ("THE WAR OF THE", "LAST ALLIANCE"),    "CHAPTER I  •  SECOND AGE",      "rohan"),
    PlateSpec(2,  "HZ7EkyCW4AAcqeE.jpeg", "02-march-of-the-last-alliance", ("MARCH OF THE", "LAST ALLIANCE"),      "ELVES & MEN UNITED",            "sword"),
    PlateSpec(3,  "HZ7Eld8W4AEASbT.jpeg", "03-gil-galad-high-king",        ("GIL-GALAD OF", "THE NOLDOR"),         "LAST HIGH KING OF THE ELVES",   "elven"),
    PlateSpec(4,  "HZ7EmIzWMAAy5aO.jpeg", "04-elendil-and-narsil",         ("ELENDIL", "THE TALL"),                "BEARER OF NARSIL",              "sword"),
    PlateSpec(5,  "HZ7Em2iXQAApeNA.jpeg", "05-elrond-herald-of-war",       ("ELROND", "HALF-ELVEN"),               "HERALD OF GIL-GALAD",           "elven"),
    PlateSpec(6,  "HZ7EnjqW4AAJXOP.jpeg", "06-elven-host-united",          ("THE ELVEN HOST", "UNITED"),           "UNDIVIDED AGAINST SAURON",      "elven"),
    PlateSpec(7,  "HZ7EoT-WwAA4K1A.jpeg", "07-armies-of-sauron",           ("THE ARMIES", "OF SAURON"),            "SHADOWS OF MORDOR",             "sword"),
    PlateSpec(8,  "HZ7EpKEXYAAn2bl.jpeg", "08-plains-of-dagorlad",         ("THE PLAINS", "OF DAGORLAD"),          "THE GREAT BATTLE JOINED",       "rohan"),
    PlateSpec(9,  "HZ7Ep1tWIAEPQ4Q.jpeg", "09-elven-line-in-unison",       ("THE ELVEN", "BATTLE LINE"),           "STRIKING IN PERFECT UNISON",    "elven"),
    PlateSpec(10, "HZ7EqkVXwAAcvII.jpeg", "10-orophers-charge",            ("OROPHER'S", "CHARGE"),                "KING OF GREENWOOD THE GREAT",   "rohan"),
    PlateSpec(11, "HZ7ErSnXAAEfMdS.jpeg", "11-thranduil-prince-to-king",   ("PRINCE", "THRANDUIL"),                "HEIR TO THE WOODLAND REALM",    "elven"),
    PlateSpec(12, "HZ7Er-TXgAAcJld.jpeg", "12-siege-of-barad-dur",         ("SIEGE OF", "BARAD-DÛR"),              "SEVEN YEARS BENEATH THE TOWER", "sword"),
    PlateSpec(13, "HZ7EsmrWoAA_r3s.jpeg", "13-the-one-ring",               ("THE ONE RING", "OF POWER"),           "SAURON'S GREATEST WEAKNESS",    "rohan"),
    PlateSpec(14, "HZ7EtOaXsAAfqG3.jpeg", "14-sauron-on-mount-doom",       ("SLOPES OF", "MOUNT DOOM"),            "THE DARK LORD EMERGES",         "sword"),
    PlateSpec(15, "HZ7EuCgXYAAvJko.jpeg", "15-fall-of-elendil",            ("THE FALL", "OF ELENDIL"),             "A KING & FATHER LOST",          "rohan"),
    PlateSpec(16, "HZ7F7LQXYAEm3nS.jpeg", "16-sauron-turns-to-isildur",    ("THE DARK LORD", "TURNS"),             "ISILDUR FACES THE SHADOW",      "sword"),
    PlateSpec(17, "HZ7F8PFXIAAu0s0.jpeg", "17-shards-of-narsil",           ("THE SHARDS", "OF NARSIL"),            "THE BROKEN BLADE OF KINGS",     "sword"),
    PlateSpec(18, "HZ7F9WaWcAAWeM9.jpeg", "18-severing-the-ring",          ("SEVERING THE", "ONE RING"),           "THE BLADE STRIKES TRUE",        "elven"),
    PlateSpec(19, "HZ7F-ExWAAArd--.jpeg", "19-end-of-the-second-age",      ("END OF THE", "SECOND AGE"),           "SAURON'S FALL AT ORODRUIN",     "rohan"),
    PlateSpec(20, "HZ7F-xXWYAAuMBF.jpeg", "20-isildur-claims-the-ring",    ("ISILDUR'S", "CHOICE"),                "THE FATE OF MIDDLE-EARTH",      "rohan"),
]


def build_rohan_green_field() -> Image.Image:
    """Create the rich Rohan forest green (#1f3324 -> #18291d) vignetted banner
    field with subtle woven linen/tapestry micro-grain."""
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)
    nx = (xx - WIDTH * 0.5) / (WIDTH * 0.5)
    ny = (yy - HEIGHT * 0.5) / (HEIGHT * 0.5)

    # Elliptical vignette: luminous #1f3324 heart settling to rich #18291d edges
    dist = np.sqrt((nx * 0.92) ** 2 + (ny * 1.05) ** 2)
    t = np.clip(dist / 1.15, 0.0, 1.0)
    t_smooth = t * t * (3.0 - 2.0 * t)

    # Slight warm top-center hall light lift
    halo = np.exp(-((nx * 1.1) ** 2 + ((ny + 0.12) * 1.15) ** 2) * 1.6)

    base = np.zeros((HEIGHT, WIDTH, 3), dtype=np.float32)
    for c in range(3):
        mid = ROHAN_GREEN_MID[c] * (1.0 - t_smooth) + ROHAN_GREEN_EDGE[c] * t_smooth
        lifted = mid + (ROHAN_GREEN_CENTER[c] - ROHAN_GREEN_MID[c]) * halo * 1.15
        base[:, :, c] = lifted

    # Subtle woven tapestry cross-hatch & organic cloth grain (deterministic seed)
    rng = np.random.default_rng(3434)
    grain = rng.normal(0.0, 1.45, (HEIGHT, WIDTH, 1)).astype(np.float32)
    weave_x = (np.sin(xx * (math.pi / 3.0)) * 0.55).astype(np.float32)[:, :, None]
    weave_y = (np.sin(yy * (math.pi / 3.0)) * 0.45).astype(np.float32)[:, :, None]

    # Subtle diagonal heraldic damask faint shimmer inside the outer green field
    damask = (np.sin((xx + yy) * 0.022) * np.sin((xx - yy) * 0.022) * 1.1)[:, :, None]

    rgb = np.clip(base + grain + weave_x + weave_y + damask, 0, 255).astype(np.uint8)
    return Image.fromarray(rgb, mode="RGB").convert("RGBA")


def corner_flourish_svg(cx: float, cy: float, sx: int, sy: int) -> str:
    """Sculpted gilded Rohan knotwork corner accent oriented by (sx, sy) in {-1, +1}."""
    return (
        f'  <g transform="translate({cx},{cy}) scale({sx},{sy})">\n'
        # Outer L-bracket finial
        f'    <path d="M 0,0 L 82,0 M 0,0 L 0,82" stroke="{BRIGHT_GOLD}" stroke-width="3.2" stroke-linecap="square" fill="none"/>\n'
        f'    <path d="M 10,10 L 62,10 M 10,10 L 10,62" stroke="{ROHAN_GOLD}" stroke-width="1.6" fill="none"/>\n'
        # Interlaced Rohan scroll curve
        f'    <path d="M 18,44 C 18,22 22,18 44,18 C 32,26 26,32 18,44 Z" fill="{ROHAN_GOLD}" fill-opacity="0.22" stroke="{ROHAN_GOLD}" stroke-width="1.5"/>\n'
        f'    <path d="M 28,28 L 54,54" stroke="{HORSE_BRONZE}" stroke-width="1.2" stroke-opacity="0.75"/>\n'
        # Corner diamond jewel
        f'    <polygon points="0,-9 9,0 0,9 -9,0" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.0"/>\n'
        f'    <polygon points="0,-4 4,0 0,4 -4,0" fill="{BRIGHT_GOLD}"/>\n'
        # Accent spearhead tips along frame arms
        f'    <polygon points="82,-4 94,0 82,4 78,0" fill="{ROHAN_GOLD}"/>\n'
        f'    <polygon points="-4,82 0,94 4,82 0,78" fill="{ROHAN_GOLD}"/>\n'
        f'    <circle cx="28" cy="28" r="3.2" fill="{BRIGHT_GOLD}"/>\n'
        "  </g>"
    )


def heraldic_rohan_svg(cx: float, cy: float) -> str:
    """Rohan Sun & Heraldic Steed Emblem in crisp gilded line-art."""
    rays = []
    for k in range(16):
        ang = math.radians(k * 22.5)
        r0 = 114 if k % 2 == 0 else 120
        r1 = 166 if k % 2 == 0 else 144
        w = 2.3 if k % 2 == 0 else 1.25
        col = BRIGHT_GOLD if k % 2 == 0 else HORSE_BRONZE
        x0, y0 = cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        rays.append(f'    <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
        if k % 2 == 0:
            # Fine flame spear ray beside major sun rays
            a_l, a_r = ang - 0.045, ang + 0.045
            bx0, by0 = cx + 114 * math.cos(a_l), cy + 114 * math.sin(a_l)
            bx1, by1 = cx + 114 * math.cos(a_r), cy + 114 * math.sin(a_r)
            rays.append(
                f'    <polygon points="{bx0:.1f},{by0:.1f} {x1:.1f},{y1:.1f} {bx1:.1f},{by1:.1f}" '
                f'fill="{ROHAN_GOLD}" fill-opacity="0.16" stroke="{ROHAN_GOLD}" stroke-width="0.9"/>'
            )

    # Stylized Rohan heraldic horse head & flowing mane silhouette (geometric line-art)
    horse = (
        f'  <g transform="translate({cx},{cy})">\n'
        # Inner emerald-charcoal shield disc
        f'    <circle cx="0" cy="0" r="108" fill="{PINE_CHARCOAL}" stroke="{ROHAN_GOLD}" stroke-width="2.4"/>\n'
        f'    <circle cx="0" cy="0" r="97" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.2" stroke-dasharray="6 4"/>\n'
        f'    <circle cx="0" cy="0" r="88" fill="#18291d" fill-opacity="0.65" stroke="{ROHAN_GOLD}" stroke-width="1.4"/>\n'
        # Rising half-sun behind charger
        f'    <path d="M -68,38 A 68,68 0 0,1 68,38" fill="none" stroke="{BRIGHT_GOLD}" stroke-width="1.3" stroke-opacity="0.65"/>\n'
        f'    <line x1="-74" y1="38" x2="74" y2="38" stroke="{ROHAN_GOLD}" stroke-width="1.6"/>\n'
        # Stylized Riddermark charger crest (proud arched neck, swept mane, bridle)
        f'    <path d="M -22,68 C -24,34 -18,4 -6,-22 C -14,-28 -18,-38 -12,-50 L -2,-66 L 2,-52 '
        f'C 12,-54 22,-48 30,-38 L 54,-14 C 58,-8 54,0 46,2 L 32,0 C 26,6 22,12 16,14 '
        f'C 20,30 28,48 36,68 Z" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.4" stroke-linejoin="round"/>\n'
        # Flowing gilded mane locks
        f'    <path d="M -8,-44 C -28,-36 -42,-20 -46,-2 C -32,-12 -22,-14 -14,-12" fill="none" stroke="{ROHAN_GOLD}" stroke-width="2.0" stroke-linecap="round"/>\n'
        f'    <path d="M -14,-22 C -36,-10 -48,10 -50,28 C -36,18 -26,16 -18,16" fill="none" stroke="{ROHAN_GOLD}" stroke-width="1.9" stroke-linecap="round"/>\n'
        f'    <path d="M -18,6 C -38,20 -46,38 -44,56 C -32,46 -24,42 -18,40" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.7" stroke-linecap="round"/>\n'
        # Noble eye, bridle strap & harness star
        f'    <circle cx="16" cy="-32" r="2.8" fill="{BRIGHT_GOLD}"/>\n'
        f'    <path d="M 4,-38 L 36,-10 M 14,-16 L 34,-18" stroke="{HORSE_BRONZE}" stroke-width="1.3" fill="none"/>\n'
        f'    <polygon points="0,48 5,54 0,60 -5,54" fill="{PLAINS_GREEN}" stroke="{BRIGHT_GOLD}" stroke-width="1.1"/>\n'
        "  </g>"
    )

    return (
        "  <g>\n"
        f'    <circle cx="{cx}" cy="{cy}" r="172" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.1" stroke-opacity="0.55"/>\n'
        + "\n".join(rays) + "\n"
        + horse + "\n"
        "  </g>"
    )


def heraldic_elven_star_svg(cx: float, cy: float) -> str:
    """Noldorin Eight-Pointed Star of Eärendil / Gil-galad in crisp gilded line-art."""
    # Primary 4-point star + secondary diagonal 4-point star
    def star_poly(r_out: float, r_in: float, offset_deg: float = 0.0) -> str:
        pts = []
        for k in range(8):
            ang = math.radians(offset_deg + k * 45.0)
            rad = r_out if k % 2 == 0 else r_in
            pts.append(f"{cx + rad * math.cos(ang):.1f},{cy + rad * math.sin(ang):.1f}")
        return " ".join(pts)

    filigree = []
    for k in range(8):
        ang = math.radians(k * 45.0)
        x0, y0 = cx + 32 * math.cos(ang), cy + 32 * math.sin(ang)
        r_tip = 164 if k % 2 == 0 else 132
        x1, y1 = cx + r_tip * math.cos(ang), cy + r_tip * math.sin(ang)
        filigree.append(f'    <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{BRIGHT_GOLD}" stroke-width="1.2" stroke-opacity="0.78"/>')
        # Small outer starlet diamond
        xd, yd = cx + (r_tip + 14) * math.cos(ang), cy + (r_tip + 14) * math.sin(ang)
        filigree.append(f'    <circle cx="{xd:.1f}" cy="{yd:.1f}" r="2.8" fill="{ROHAN_GOLD}"/>')

    return (
        "  <g>\n"
        # Outer Noldorin celestial astrolabe rings
        f'    <circle cx="{cx}" cy="{cy}" r="168" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.2" stroke-opacity="0.6"/>\n'
        f'    <circle cx="{cx}" cy="{cy}" r="134" fill="none" stroke="{ROHAN_GOLD}" stroke-width="1.6" stroke-dasharray="10 6"/>\n'
        f'    <circle cx="{cx}" cy="{cy}" r="94" fill="#18291d" fill-opacity="0.48" stroke="{ROHAN_GOLD}" stroke-width="1.8"/>\n'
        # Diagonal 4-point star
        f'    <polygon points="{star_poly(132, 32, 45)}" fill="{PINE_CHARCOAL}" stroke="{HORSE_BRONZE}" stroke-width="2.0"/>\n'
        # Cardinal 4-point high-elven star
        f'    <polygon points="{star_poly(164, 34, 0)}" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.5"/>\n'
        + "\n".join(filigree) + "\n"
        # Inner faceted star & emerald jewel
        f'    <polygon points="{star_poly(54, 18, 0)}" fill="{ROHAN_GOLD}" fill-opacity="0.22" stroke="{BRIGHT_GOLD}" stroke-width="1.6"/>\n'
        f'    <circle cx="{cx}" cy="{cy}" r="16" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.0"/>\n'
        f'    <polygon points="{cx},{cy-9} {cx+9},{cy} {cx},{cy+9} {cx-9},{cy}" fill="{PLAINS_GREEN}" stroke="{IVORY_BANNER}" stroke-width="1.0"/>\n'
        "  </g>"
    )


def heraldic_sword_spear_svg(cx: float, cy: float) -> str:
    """Crossed Gilded Spears & Great Sword (Narsil / Aeglos) War Motif."""
    return (
        f'  <g transform="translate({cx},{cy})">\n'
        # Outer war-shield ring & laurel ticks
        f'    <circle cx="0" cy="0" r="158" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.2" stroke-opacity="0.58"/>\n'
        f'    <circle cx="0" cy="0" r="118" fill="#18291d" fill-opacity="0.48" stroke="{ROHAN_GOLD}" stroke-width="1.8"/>\n'
        f'    <circle cx="0" cy="0" r="106" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.1" stroke-dasharray="5 5"/>\n'
        # Crossed spears behind sword (+36deg and -36deg)
        f'    <g transform="rotate(34)">\n'
        f'      <line x1="0" y1="-150" x2="0" y2="156" stroke="{HORSE_BRONZE}" stroke-width="3.0"/>\n'
        f'      <polygon points="0,-174 11,-134 0,-142 -11,-134" fill="{PINE_CHARCOAL}" stroke="{ROHAN_GOLD}" stroke-width="2.0"/>\n'
        f'      <polygon points="0,164 5,148 -5,148" fill="{HORSE_BRONZE}"/>\n'
        f'    </g>\n'
        f'    <g transform="rotate(-34)">\n'
        f'      <line x1="0" y1="-150" x2="0" y2="156" stroke="{HORSE_BRONZE}" stroke-width="3.0"/>\n'
        f'      <polygon points="0,-174 11,-134 0,-142 -11,-134" fill="{PINE_CHARCOAL}" stroke="{ROHAN_GOLD}" stroke-width="2.0"/>\n'
        f'      <polygon points="0,164 5,148 -5,148" fill="{HORSE_BRONZE}"/>\n'
        f'    </g>\n'
        # Upright Great Sword (Narsil)
        # Blade with central fuller
        f'    <polygon points="0,-178 13,-136 10,64 -10,64 -13,-136" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.4" stroke-linejoin="miter"/>\n'
        f'    <line x1="0" y1="-166" x2="0" y2="58" stroke="{IVORY_BANNER}" stroke-width="1.4" stroke-opacity="0.85"/>\n'
        # Sweeping gilded crossguard
        f'    <path d="M -68,54 C -42,66 -22,68 0,68 C 22,68 42,66 68,54 L 62,72 C 36,80 18,82 0,82 C -18,82 -36,80 -62,72 Z" '
        f'fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.2" stroke-linejoin="round"/>\n'
        # Center guard emerald jewel
        f'    <polygon points="0,62 9,74 0,86 -9,74" fill="{PLAINS_GREEN}" stroke="{BRIGHT_GOLD}" stroke-width="1.4"/>\n'
        # Wrapped grip & sun-wheel pommel
        f'    <rect x="-7" y="82" width="14" height="58" rx="3" fill="{PINE_CHARCOAL}" stroke="{ROHAN_GOLD}" stroke-width="2.0"/>\n'
        f'    <line x1="-7" y1="94" x2="7" y2="98" stroke="{HORSE_BRONZE}" stroke-width="1.4"/>\n'
        f'    <line x1="-7" y1="108" x2="7" y2="112" stroke="{HORSE_BRONZE}" stroke-width="1.4"/>\n'
        f'    <line x1="-7" y1="122" x2="7" y2="126" stroke="{HORSE_BRONZE}" stroke-width="1.4"/>\n'
        f'    <circle cx="0" cy="154" r="16" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.4"/>\n'
        f'    <circle cx="0" cy="154" r="7" fill="{ROHAN_GOLD}"/>\n'
        "  </g>"
    )


def build_frame_svg(spec: PlateSpec, watermark: str = "BUILT BY TECHAERIS") -> str:
    """Build the full 2880x1800 crisp vector overlay:
      - Ornate gilded gold outer border with corner accents
      - Subtle geometric gilded connecting rules on the green field
      - Crisp double-gold inner bevel framing the center 790x1580 artwork
      - Left Flank: minimalist dark pine-charcoal (#101410) vertical chronicle strip
      - Right Flank: matching dark pine-charcoal (#101410) hanging banner silhouette
        with gilded heraldic line-art & "ART BY DOGAN URAL" credit
    """
    # Left Chronicle Strip geometry
    lx0, lx1 = 274, 834
    ly0, ly1 = 158, 1642
    lcx = (lx0 + lx1) / 2  # 554

    # Right Hanging Banner geometry
    rx0, rx1 = 2046, 2606
    ry0, ry_shoulder, ry_tip = 186, 1468, 1642
    rcx = (rx0 + rx1) / 2  # 2326

    # Inner bevel around center artwork (1045..1835, 110..1690)
    ax0, ay0, ax1, ay1 = ART_X, ART_Y, ART_X + ART_W, ART_Y + ART_H

    # Motif selector
    if spec.motif == "rohan":
        motif_svg = heraldic_rohan_svg(rcx, 760)
        motif_label = "EMBLEM OF THE RIDDERMARK"
    elif spec.motif == "elven":
        motif_svg = heraldic_elven_star_svg(rcx, 760)
        motif_label = "STAR OF THE HIGH NOLDOR"
    else:
        motif_svg = heraldic_sword_spear_svg(rcx, 760)
        motif_label = "BLADE & SPEAR OF WAR"

    # Subject title lines (1-2 lines cleanly centered)
    title_y_start = 1045 if len(spec.title_lines) == 2 else 1072
    title_elems = []
    for idx, line in enumerate(spec.title_lines):
        y = title_y_start + idx * 52
        title_elems.append(
            f'    <text x="{lcx}" y="{y}" text-anchor="middle" font-family="Garamond, Georgia, Noto Serif, serif" '
            f'font-size="38" font-weight="700" letter-spacing="4" fill="{IVORY_BANNER}">{sax.escape(line)}</text>'
        )
    sub_y = title_y_start + len(spec.title_lines) * 52 + 26

    plate_num_str = f"{spec.num:02d}"

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <defs>
    <linearGradient id="goldFrame" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BRIGHT_GOLD}"/>
      <stop offset="35%" stop-color="{ROHAN_GOLD}"/>
      <stop offset="70%" stop-color="{HORSE_BRONZE}"/>
      <stop offset="100%" stop-color="{BRIGHT_GOLD}"/>
    </linearGradient>
    <linearGradient id="panelCharcoal" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#121712"/>
      <stop offset="50%" stop-color="{PINE_CHARCOAL}"/>
      <stop offset="100%" stop-color="#0b0e0b"/>
    </linearGradient>
    <linearGradient id="goldRod" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{HORSE_BRONZE}"/>
      <stop offset="25%" stop-color="{BRIGHT_GOLD}"/>
      <stop offset="50%" stop-color="{ROHAN_GOLD}"/>
      <stop offset="75%" stop-color="{BRIGHT_GOLD}"/>
      <stop offset="100%" stop-color="{HORSE_BRONZE}"/>
    </linearGradient>
  </defs>

  <!-- =================================================================== -->
  <!-- 1. ORNATE GILDED GOLD OUTER BORDER & CORNER ACCENTS                 -->
  <!-- =================================================================== -->
  <rect x="42" y="42" width="{WIDTH - 84}" height="{HEIGHT - 84}" fill="none" stroke="url(#goldFrame)" stroke-width="3.2"/>
  <rect x="54" y="54" width="{WIDTH - 108}" height="{HEIGHT - 108}" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.3" stroke-opacity="0.82"/>
  <rect x="64" y="64" width="{WIDTH - 128}" height="{HEIGHT - 128}" fill="none" stroke="{ROHAN_GOLD}" stroke-width="0.9" stroke-opacity="0.45"/>

  <!-- Subtle gilded horizontal framing hairlines tying flanks to the outer border -->
  <line x1="64" y1="900" x2="{lx0 - 24}" y2="900" stroke="{ROHAN_GOLD}" stroke-width="1.1" stroke-opacity="0.42"/>
  <line x1="{lx1 + 24}" y1="900" x2="{ax0 - 28}" y2="900" stroke="{ROHAN_GOLD}" stroke-width="1.1" stroke-opacity="0.42"/>
  <line x1="{ax1 + 28}" y1="900" x2="{rx0 - 24}" y2="900" stroke="{ROHAN_GOLD}" stroke-width="1.1" stroke-opacity="0.42"/>
  <line x1="{rx1 + 24}" y1="900" x2="{WIDTH - 64}" y2="900" stroke="{ROHAN_GOLD}" stroke-width="1.1" stroke-opacity="0.42"/>
  <polygon points="169,894 175,900 169,906 163,900" fill="{ROHAN_GOLD}" fill-opacity="0.65"/>
  <polygon points="932,894 938,900 932,906 926,900" fill="{ROHAN_GOLD}" fill-opacity="0.65"/>
  <polygon points="1948,894 1954,900 1948,906 1942,900" fill="{ROHAN_GOLD}" fill-opacity="0.65"/>
  <polygon points="2711,894 2717,900 2711,906 2705,900" fill="{ROHAN_GOLD}" fill-opacity="0.65"/>

  <!-- Cardinal Top & Bottom Outer Border Finials -->
  <polygon points="{WIDTH/2},33 {WIDTH/2+12},42 {WIDTH/2},51 {WIDTH/2-12},42" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="1.8"/>
  <polygon points="{WIDTH/2},{HEIGHT-51} {WIDTH/2+12},{HEIGHT-42} {WIDTH/2},{HEIGHT-33} {WIDTH/2-12},{HEIGHT-42}" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="1.8"/>

  <!-- Four Sculpted Gilded Corner Accents -->
{corner_flourish_svg(42, 42, 1, 1)}
{corner_flourish_svg(WIDTH - 42, 42, -1, 1)}
{corner_flourish_svg(42, HEIGHT - 42, 1, -1)}
{corner_flourish_svg(WIDTH - 42, HEIGHT - 42, -1, -1)}

  <!-- =================================================================== -->
  <!-- 2. CENTER DOUBLE-GOLD INNER BEVEL AROUND PORTRAIT PLATE             -->
  <!-- =================================================================== -->
  <!-- Outer pine-charcoal mat backing for crisp bevel contrast -->
  <rect x="{ax0 - 15}" y="{ay0 - 15}" width="{ART_W + 30}" height="{ART_H + 30}" fill="{PINE_CHARCOAL}" fill-opacity="0.96"/>
  <!-- Outer gold bevel line -->
  <rect x="{ax0 - 14}" y="{ay0 - 14}" width="{ART_W + 28}" height="{ART_H + 28}" fill="none" stroke="url(#goldFrame)" stroke-width="2.6"/>
  <!-- Mid bronze hairline -->
  <rect x="{ax0 - 8}" y="{ay0 - 8}" width="{ART_W + 16}" height="{ART_H + 16}" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.0" stroke-opacity="0.72"/>
  <!-- Inner bright gold bevel hugging portrait plate -->
  <rect x="{ax0 - 2}" y="{ay0 - 2}" width="{ART_W + 4}" height="{ART_H + 4}" fill="none" stroke="{BRIGHT_GOLD}" stroke-width="1.8"/>

  <!-- Center Bevel Corner Diamonds -->
  <polygon points="{ax0-14},{ay0-20} {ax0-8},{ay0-14} {ax0-14},{ay0-8} {ax0-20},{ay0-14}" fill="{BRIGHT_GOLD}"/>
  <polygon points="{ax1+14},{ay0-20} {ax1+20},{ay0-14} {ax1+14},{ay0-8} {ax1+8},{ay0-14}" fill="{BRIGHT_GOLD}"/>
  <polygon points="{ax0-14},{ay1+8} {ax0-8},{ay1+14} {ax0-14},{ay1+20} {ax0-20},{ay1+14}" fill="{BRIGHT_GOLD}"/>
  <polygon points="{ax1+14},{ay1+8} {ax1+20},{ay1+14} {ax1+14},{ay1+20} {ax1+8},{ay1+14}" fill="{BRIGHT_GOLD}"/>

  <!-- =================================================================== -->
  <!-- 3. LEFT FLANK — PINE-CHARCOAL VERTICAL CHRONICLE STRIP              -->
  <!-- =================================================================== -->
  <g>
    <!-- Soft shadow offset -->
    <rect x="{lx0 + 6}" y="{ly0 + 8}" width="{lx1 - lx0}" height="{ly1 - ly0}" rx="3" fill="#050805" fill-opacity="0.52"/>
    <!-- Main dark pine-charcoal panel -->
    <rect x="{lx0}" y="{ly0}" width="{lx1 - lx0}" height="{ly1 - ly0}" rx="2" fill="url(#panelCharcoal)" stroke="{ROHAN_GOLD}" stroke-width="2.0"/>
    <!-- Subtle inset gold double hairline -->
    <rect x="{lx0 + 12}" y="{ly0 + 12}" width="{lx1 - lx0 - 24}" height="{ly1 - ly0 - 24}" fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.05" stroke-opacity="0.72"/>
    <rect x="{lx0 + 18}" y="{ly0 + 18}" width="{lx1 - lx0 - 36}" height="{ly1 - ly0 - 36}" fill="none" stroke="{ROHAN_GOLD}" stroke-width="0.7" stroke-opacity="0.38"/>

    <!-- Top & bottom corner ticks inside left panel -->
    <polygon points="{lcx},{ly0 + 12} {lcx + 8},{ly0 + 20} {lcx},{ly0 + 28} {lcx - 8},{ly0 + 20}" fill="{ROHAN_GOLD}"/>
    <polygon points="{lcx},{ly1 - 28} {lcx + 8},{ly1 - 20} {lcx},{ly1 - 12} {lcx - 8},{ly1 - 20}" fill="{ROHAN_GOLD}"/>

    <!-- Top Chronicle Crest & Header -->
    <circle cx="{lcx}" cy="272" r="24" fill="none" stroke="{ROHAN_GOLD}" stroke-width="1.4"/>
    <polygon points="{lcx},254 {lcx+10},272 {lcx},290 {lcx-10},272" fill="{PLAINS_GREEN}" fill-opacity="0.35" stroke="{BRIGHT_GOLD}" stroke-width="1.4"/>
    <circle cx="{lcx}" cy="272" r="3.5" fill="{BRIGHT_GOLD}"/>
    <line x1="{lx0 + 64}" y1="272" x2="{lcx - 36}" y2="272" stroke="{HORSE_BRONZE}" stroke-width="1.1"/>
    <line x1="{lcx + 36}" y1="272" x2="{lx1 - 64}" y2="272" stroke="{HORSE_BRONZE}" stroke-width="1.1"/>

    <text x="{lcx}" y="346" text-anchor="middle" font-family="JetBrainsMono Nerd Font, Liberation Mono, monospace"
          font-size="16" font-weight="600" letter-spacing="6" fill="{AGED_STONE}">CHRONICLE PLATE</text>

    <!-- Prominent Plate Number (01 / 20 .. 20 / 20) -->
    <text x="{lcx - 32}" y="486" text-anchor="middle" font-family="Garamond, Georgia, Noto Serif, serif"
          font-size="126" font-weight="700" fill="{BRIGHT_GOLD}">{plate_num_str}</text>
    <text x="{lcx + 76}" y="482" text-anchor="middle" font-family="Garamond, Georgia, Noto Serif, serif"
          font-size="44" font-weight="600" letter-spacing="3" fill="{HORSE_BRONZE}">/ 20</text>

    <!-- Gold rule with emerald-gold center lozenge -->
    <line x1="{lx0 + 68}" y1="556" x2="{lx1 - 68}" y2="556" stroke="{ROHAN_GOLD}" stroke-width="1.4" stroke-opacity="0.85"/>
    <polygon points="{lcx},548 {lcx + 12},556 {lcx},564 {lcx - 12},556" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="1.6"/>
    <circle cx="{lcx}" cy="556" r="3.0" fill="{PLAINS_GREEN}"/>

    <!-- Series Wordmark: MIDDLE EARTH: TO WAR! -->
    <text x="{lcx}" y="666" text-anchor="middle" font-family="Garamond, Georgia, Noto Serif, serif"
          font-size="34" font-weight="700" letter-spacing="8" fill="{ROHAN_GOLD}">MIDDLE EARTH:</text>
    <text x="{lcx}" y="746" text-anchor="middle" font-family="Garamond, Georgia, Noto Serif, serif"
          font-size="64" font-weight="700" letter-spacing="9" fill="{IVORY_BANNER}">TO WAR!</text>
    <text x="{lcx}" y="798" text-anchor="middle" font-family="JetBrainsMono Nerd Font, Liberation Mono, monospace"
          font-size="14" font-weight="500" letter-spacing="4.2" fill="{HORSE_BRONZE}">THE WAR OF THE LAST ALLIANCE</text>

    <!-- Vertical Golden Chronicle Spine -->
    <line x1="{lcx}" y1="846" x2="{lcx}" y2="950" stroke="{ROHAN_GOLD}" stroke-width="1.4" stroke-opacity="0.72"/>
    <polygon points="{lcx},890 {lcx + 7},898 {lcx},906 {lcx - 7},898" fill="{PLAINS_GREEN}" stroke="{BRIGHT_GOLD}" stroke-width="1.2"/>

    <!-- Chapter / Subject Label -->
    <text x="{lcx}" y="994" text-anchor="middle" font-family="JetBrainsMono Nerd Font, Liberation Mono, monospace"
          font-size="14" font-weight="600" letter-spacing="5" fill="{AGED_STONE}">SUBJECT</text>
{chr(10).join(title_elems)}
    <text x="{lcx}" y="{sub_y}" text-anchor="middle" font-family="JetBrainsMono Nerd Font, Liberation Mono, monospace"
          font-size="15" font-weight="500" letter-spacing="3.2" fill="{WARM_CREAM}" fill-opacity="0.88">{sax.escape(spec.subtitle)}</text>

    <!-- Lower ornate divider & Second Age colophon -->
    <line x1="{lx0 + 82}" y1="1450" x2="{lx1 - 82}" y2="1450" stroke="{HORSE_BRONZE}" stroke-width="1.1" stroke-opacity="0.65"/>
    <polygon points="{lcx},1444 {lcx + 7},1450 {lcx},1456 {lcx - 7},1450" fill="{ROHAN_GOLD}"/>
    <text x="{lcx}" y="1508" text-anchor="middle" font-family="Garamond, Georgia, Noto Serif, serif"
          font-size="22" font-weight="600" letter-spacing="6" fill="{WARM_CREAM}" fill-opacity="0.82">SECOND AGE</text>
    <text x="{lcx}" y="1544" text-anchor="middle" font-family="JetBrainsMono Nerd Font, Liberation Mono, monospace"
          font-size="13" font-weight="500" letter-spacing="4" fill="{AGED_STONE}">S.A. 3430  —  3441</text>
  </g>

  <!-- =================================================================== -->
  <!-- 4. RIGHT FLANK — HANGING BANNER SILHOUETTE & HERALDIC LINE-ART      -->
  <!-- =================================================================== -->
  <g>
    <!-- Banner shadow -->
    <polygon points="{rx0 + 6},{ry0 + 8} {rx1 + 6},{ry0 + 8} {rx1 + 6},{ry_shoulder + 8} {rcx + 6},{ry_tip + 8} {rx0 + 6},{ry_shoulder + 8}"
             fill="#050805" fill-opacity="0.52"/>

    <!-- Gilded Banner Hanging Spear-Rod & Finials -->
    <rect x="{rx0 - 34}" y="{ry0 - 18}" width="{rx1 - rx0 + 68}" height="10" rx="5" fill="url(#goldRod)"/>
    <polygon points="{rx0 - 54},{ry0 - 13} {rx0 - 30},{ry0 - 23} {rx0 - 22},{ry0 - 13} {rx0 - 30},{ry0 - 3}" fill="{BRIGHT_GOLD}"/>
    <polygon points="{rx1 + 54},{ry0 - 13} {rx1 + 30},{ry0 - 23} {rx1 + 22},{ry0 - 13} {rx1 + 30},{ry0 - 3}" fill="{BRIGHT_GOLD}"/>
    <!-- Hanging brass rings -->
    <rect x="{rx0 + 48}" y="{ry0 - 22}" width="12" height="24" rx="4" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.0"/>
    <rect x="{rcx - 6}" y="{ry0 - 22}" width="12" height="24" rx="4" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.0"/>
    <rect x="{rx1 - 60}" y="{ry0 - 22}" width="12" height="24" rx="4" fill="{PINE_CHARCOAL}" stroke="{BRIGHT_GOLD}" stroke-width="2.0"/>

    <!-- Hanging Banner Dark Pine-Charcoal Silhouette -->
    <polygon points="{rx0},{ry0} {rx1},{ry0} {rx1},{ry_shoulder} {rcx},{ry_tip} {rx0},{ry_shoulder}"
             fill="url(#panelCharcoal)" stroke="{ROHAN_GOLD}" stroke-width="2.2" stroke-linejoin="miter"/>
    <!-- Inset Gold Hairline Border following the pointed banner silhouette -->
    <polygon points="{rx0 + 14},{ry0 + 14} {rx1 - 14},{ry0 + 14} {rx1 - 14},{ry_shoulder - 6} {rcx},{ry_tip - 18} {rx0 + 14},{ry_shoulder - 6}"
             fill="none" stroke="{HORSE_BRONZE}" stroke-width="1.15" stroke-opacity="0.78"/>
    <polygon points="{rx0 + 22},{ry0 + 22} {rx1 - 22},{ry0 + 22} {rx1 - 22},{ry_shoulder - 12} {rcx},{ry_tip - 28} {rx0 + 22},{ry_shoulder - 12}"
             fill="none" stroke="{ROHAN_GOLD}" stroke-width="0.7" stroke-opacity="0.40"/>

    <!-- Top Banner Inscription -->
    <text x="{rcx}" y="286" text-anchor="middle" font-family="JetBrainsMono Nerd Font, Liberation Mono, monospace"
          font-size="15" font-weight="600" letter-spacing="5.5" fill="{AGED_STONE}">STANDARD OF WAR</text>
    <line x1="{rx0 + 78}" y1="316" x2="{rx1 - 78}" y2="316" stroke="{ROHAN_GOLD}" stroke-width="1.2" stroke-opacity="0.7"/>
    <polygon points="{rcx},310 {rcx + 8},316 {rcx},322 {rcx - 8},316" fill="{BRIGHT_GOLD}"/>

    <!-- Upper Banner Vertical Filigree Drop -->
    <line x1="{rcx}" y1="348" x2="{rcx}" y2="494" stroke="{ROHAN_GOLD}" stroke-width="1.2" stroke-opacity="0.55"/>
    <polygon points="{rcx},412 {rcx + 7},421 {rcx},430 {rcx - 7},421" fill="{PLAINS_GREEN}" stroke="{BRIGHT_GOLD}" stroke-width="1.1"/>
    <circle cx="{rcx}" cy="512" r="3.2" fill="{ROHAN_GOLD}"/>

    <!-- Heraldic Centerpiece Line-Art (Rohan Sun/Horse, Elven Star, or Sword/Spear) -->
{motif_svg}

    <!-- Motif Caption & Ornate Divider -->
    <text x="{rcx}" y="1028" text-anchor="middle" font-family="Garamond, Georgia, Noto Serif, serif"
          font-size="20" font-weight="600" letter-spacing="4.2" fill="{ROHAN_GOLD}">{sax.escape(motif_label)}</text>
    <line x1="{rx0 + 82}" y1="1068" x2="{rx1 - 82}" y2="1068" stroke="{HORSE_BRONZE}" stroke-width="1.15" stroke-opacity="0.72"/>
    <polygon points="{rcx},1061 {rcx + 8},1068 {rcx},1075 {rcx - 8},1068" fill="{PLAINS_GREEN}" stroke="{BRIGHT_GOLD}" stroke-width="1.1"/>

    <!-- Lower Banner Vertical Filigree Drop -->
    <line x1="{rcx}" y1="1108" x2="{rcx}" y2="1282" stroke="{ROHAN_GOLD}" stroke-width="1.2" stroke-opacity="0.55"/>
    <circle cx="{rcx}" cy="1195" r="4" fill="{ROHAN_GOLD}"/>

    <!-- Artwork Attribution Credit at Banner Base -->
    <line x1="{rx0 + 96}" y1="1338" x2="{rx1 - 96}" y2="1338" stroke="{HORSE_BRONZE}" stroke-width="1.0" stroke-opacity="0.65"/>
    <text x="{rcx}" y="1388" text-anchor="middle" font-family="JetBrainsMono Nerd Font, Liberation Mono, monospace"
          font-size="13" font-weight="500" letter-spacing="4.8" fill="{AGED_STONE}">ORIGINAL PLATE ILLUSTRATION</text>
    <text x="{rcx}" y="1434" text-anchor="middle" font-family="Garamond, Georgia, Noto Serif, serif"
          font-size="28" font-weight="700" letter-spacing="5.5" fill="{WARM_CREAM}">ART BY DOGAN URAL</text>
    <polygon points="{rcx},1490 {rcx + 9},1502 {rcx},1514 {rcx - 9},1502" fill="{ROHAN_GOLD}"/>
    <circle cx="{rcx}" cy="1560" r="3.5" fill="{BRIGHT_GOLD}"/>
  </g>

  <!-- =================================================================== -->
  <!-- 5. SUBTLE BUILDER WATERMARK — BOTTOM-RIGHT OUTER FIELD              -->
  <!-- =================================================================== -->
  <text x="{WIDTH - 144}" y="{HEIGHT - 86}" text-anchor="end"
        font-family="JetBrainsMono Nerd Font, Liberation Mono, monospace"
        font-size="13" font-weight="500" letter-spacing="4.8"
        fill="{ROHAN_GOLD}" fill-opacity="0.50">{sax.escape(watermark)}</text>
</svg>
'''


def render_svg_rgba(svg_text: str) -> Image.Image:
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(WIDTH), "-h", str(HEIGHT), "-f", "png"],
        input=svg_text.encode("utf-8"),
        capture_output=True,
        check=True,
    )
    with Image.open(io.BytesIO(proc.stdout)) as im:
        return im.convert("RGBA")


def build_shadow_layer() -> Image.Image:
    """Soft shadow behind the center portrait bevel for crisp elevation."""
    layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.rectangle(
        [ART_X - 14, ART_Y - 10, ART_X + ART_W + 22, ART_Y + ART_H + 26],
        fill=(6, 10, 7, 175),
    )
    return layer.filter(ImageFilter.GaussianBlur(radius=18))


def render_plate(
    spec: PlateSpec,
    source_dir: Path,
    output_dir: Path,
    base_field: Image.Image,
    shadow_layer: Image.Image,
    watermark: str = "BUILT BY TECHAERIS",
) -> tuple[int, str, int]:
    src_path = source_dir / spec.source_file
    if not src_path.is_file():
        raise FileNotFoundError(f"Missing source plate: {src_path}")

    with Image.open(src_path) as raw:
        art = raw.convert("RGBA")
        # Verify strict aspect containment (zero cropping or stretching)
        w0, h0 = art.size
        scale = min(ART_W / w0, ART_H / h0)
        new_w = int(round(w0 * scale))
        new_h = int(round(h0 * scale))
        art_resized = art.resize((new_w, new_h), Image.Resampling.LANCZOS)

    canvas = base_field.copy()
    canvas.alpha_composite(shadow_layer)

    overlay = render_svg_rgba(build_frame_svg(spec, watermark=watermark))
    canvas.alpha_composite(overlay)

    # Paste centered artwork strictly inside the double-gold inner bevel
    px = ART_X + (ART_W - new_w) // 2
    py = ART_Y + (ART_H - new_h) // 2
    canvas.alpha_composite(art_resized, (px, py))

    out_path = output_dir / f"{spec.slug}.webp"
    # Save crisp WebP (-quality 82, stripped EXIF/ICC metadata)
    canvas.convert("RGB").save(
        out_path,
        format="WEBP",
        quality=82,
        method=6,
    )
    return spec.num, out_path.name, out_path.stat().st_size


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 20 Rohan-framed 2880x1800 WebP wallpapers.")
    parser.add_argument("--source-dir", type=Path, required=True, help="Directory containing Dogan Ural's 20 source plates")
    parser.add_argument("--output-dir", type=Path, required=True, help="Output directory for 2880x1800 WebP backgrounds")
    parser.add_argument("--workers", type=int, default=4, help="Parallel worker count")
    parser.add_argument("--watermark", type=str, default="BUILT BY TECHAERIS", help="Subtle bottom-right corner watermark text")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Building Rohan forest green field ({WIDTH}x{HEIGHT})...")
    base_field = build_rohan_green_field()
    shadow_layer = build_shadow_layer()

    results: list[tuple[int, str, int]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = [
            pool.submit(render_plate, spec, args.source_dir, args.output_dir, base_field, shadow_layer, args.watermark)
            for spec in PLATES
        ]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    results.sort(key=lambda x: x[0])
    total_bytes = 0
    for num, fname, sz in results:
        total_bytes += sz
        print(f"  [{num:02d}/20] {fname} ({sz // 1024} KiB)")

    print(f"Generated {len(results)} plates in {args.output_dir} ({total_bytes / (1024 * 1024):.2f} MiB total)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
