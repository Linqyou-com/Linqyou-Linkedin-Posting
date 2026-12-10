"""Draw LinkedIn post images, slide decks and documents from a small spec, and check them. Everything is drawn in code;
no image model.

Part of Linqyou's media, carousel and document guides (get_guide name "media", "carousel", "document"). Save it next to a
spec file and run:

    python3 render.py spec.json

It needs Python 3.9+ and Pillow 10.1+ (present in most code sandboxes; otherwise `pip install pillow`). It reads nothing but
the spec, the font files on this machine (or in a `fonts/` folder next to it) and a logo file you name, and writes one PNG per
frame. Several frames make a multi-image post: up to 9 images, all the same size, shown in that order. With "output": "pdf"
it writes every frame as one page of a single PDF instead: a slide deck (carousel) or a document for a LinkedIn document
post (at most 300 pages and 100 MB). It prints a report and exits with 1 when a check fails, so the frame can be fixed
instead of shipped. Text is never shrunk to fit: a frame whose words do not fit fails, and the fix is fewer words.

Spec (JSON):

{
  "out": "workshop",                         # file name stem; several PNG frames get -01, -02 ...; a PDF is <out>.pdf
  "output": "png",                           # "png" (images) or "pdf" (one PDF, one page per frame)
  "title": "...",                            # PDF only: the document title stored in the file
  "size": [1080, 1350],                      # 1080x1350 (4:5) or 1080x1080 (1:1); a document may use A4 [1240, 1754]
  "brand": {
    "accent": "#0B3D91",                     # a colour the person gave; omit for neutral
    "highlight": "#F2A900",                  # optional
    "font": "sans",                          # "sans" or "serif"
    "logo": "logo.png",                      # a local file the person gave; omit when there is none
    "logo_corner": "top-right"               # top-left, top-right, bottom-left, bottom-right
  },
  "numbered": true,                          # "2/7" on every image but the first (multi-image posts)
  "frames": [
    {"kind": "cover",  "headline": "...", "sub": "..."},
    {"kind": "point",  "headline": "...", "body": "..."},
    {"kind": "list",   "headline": "...", "items": ["...", "..."]},
    {"kind": "figure", "value": "14", "unit": "people", "caption": "...", "period": "Nov 2026", "source": "..."},
    {"kind": "end",    "headline": "...", "sub": "..."},
    {"kind": "checklist", "headline": "...", "items": ["...", "..."]},               # empty boxes to tick, up to 8
    {"kind": "steps",  "headline": "...", "items": ["...", "..."]},                  # numbered, up to 6
    {"kind": "sections", "headline": "...", "sections": [{"heading": "...", "body": "..."}]},  # up to 4
    {"kind": "grid",   "headline": "...", "cells": [{"heading": "...", "body": "..."}]}       # 2x2 framework, 4 cells
  ]
}

Any frame may set "theme": "light" or "accent" (cover and end default to accent, the rest to light).
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

NEUTRAL = {"background": "#FAFAF7", "text": "#111111", "muted": "#6B6B6B", "accent": "#111111"}
LIMITS = {"png_bytes": 5 * 1024 * 1024, "pdf_bytes": 100 * 1024 * 1024, "pdf_pages": 300}
MAX_IMAGES = 9  # images per post on Linqyou Pro (PLANS.pro.maxImages)
LONG_DECK = 15  # more slides than this is a note, not a failure: most decks say it in fewer
SIZES = {
    "png": ((1080, 1350), (1080, 1080), (1200, 1500), (1200, 1200)),
    "pdf": ((1080, 1350), (1080, 1080), (1200, 1500), (1240, 1754), (1275, 1650)),
}
FONT_DIR = Path(__file__).resolve().parent / "fonts"
LOCAL_FONTS = {
    ("sans", False): "sans.ttf", ("sans", True): "sans-bold.ttf",
    ("serif", False): "serif.ttf", ("serif", True): "serif-bold.ttf",
}

# Size and fit per role, for a 1080 px wide frame (scaled with the width). See references/layout-rules.md.
ROLE = {
    "headline": {"size": 88, "bold": True, "lines": 3, "words": 8, "leading": 1.12},
    "cover": {"size": 104, "bold": True, "lines": 4, "words": 10, "leading": 1.08},
    "sub": {"size": 46, "bold": False, "lines": 4, "words": 25, "leading": 1.32},
    "body": {"size": 46, "bold": False, "lines": 8, "words": 25, "leading": 1.35},
    "item": {"size": 46, "bold": False, "lines": 2, "words": 12, "leading": 1.3},
    "value": {"size": 220, "bold": True, "lines": 1, "words": 2, "leading": 1.0},
    "unit": {"size": 52, "bold": True, "lines": 2, "words": 6, "leading": 1.2},
    "label": {"size": 32, "bold": False, "lines": 2, "words": 20, "leading": 1.3},
    "heading": {"size": 50, "bold": True, "lines": 2, "words": 8, "leading": 1.15},
    "detail": {"size": 40, "bold": False, "lines": 4, "words": 22, "leading": 1.32},
    "cell": {"size": 44, "bold": True, "lines": 2, "words": 5, "leading": 1.15},
    "cellbody": {"size": 36, "bold": False, "lines": 5, "words": 18, "leading": 1.3},
}

FONT_FILES = {
    ("sans", False): [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ],
    ("sans", True): [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    ],
    ("serif", False): [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/dejavu/DejaVuSerif.ttf",
        "/System/Library/Fonts/Supplemental/Georgia.ttf",
        "C:/Windows/Fonts/georgia.ttf",
    ],
    ("serif", True): [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/dejavu/DejaVuSerif-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "C:/Windows/Fonts/georgiab.ttf",
    ],
}

problems: list[str] = []
notes: list[str] = []


def fail(message: str) -> None:
    problems.append(message)


# ---------- colour ----------

def rgb(hex_colour: str) -> tuple[int, int, int]:
    h = hex_colour.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"not a six-digit hex colour: {hex_colour}")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def luminance(hex_colour: str) -> float:
    def channel(c: int) -> float:
        s = c / 255
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = (channel(c) for c in rgb(hex_colour))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def best_text_on(background: str) -> str:
    return "#FFFFFF" if contrast("#FFFFFF", background) >= contrast("#111111", background) else "#111111"


# ---------- type ----------

_font_cache: dict[tuple[str, bool, int], ImageFont.FreeTypeFont] = {}


def font(style: str, bold: bool, size: int) -> ImageFont.FreeTypeFont:
    key = (style, bold, size)
    if key in _font_cache:
        return _font_cache[key]
    for path in [str(FONT_DIR / LOCAL_FONTS[(style, bold)])] + FONT_FILES[(style, bold)]:
        if os.path.exists(path):
            _font_cache[key] = ImageFont.truetype(path, size)
            return _font_cache[key]
    notes.append(f"no {style} {'bold' if bold else 'regular'} font file found; used Pillow's built-in face")
    _font_cache[key] = ImageFont.load_default(size=size)  # Pillow 10.1+
    return _font_cache[key]


def wrap(text: str, face: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines: list[str] = []
    for paragraph in text.split("\n"):
        line = ""
        for word in paragraph.split():
            trial = f"{line} {word}".strip()
            if face.getlength(trial) <= width or not line:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


class Frame:
    def __init__(self, size: tuple[int, int], style: str, background: str, ink: str, muted: str):
        self.w, self.h = size
        self.k = self.w / 1080
        self.style = style
        self.image = Image.new("RGB", size, background)
        self.draw = ImageDraw.Draw(self.image)
        self.background, self.ink, self.muted = background, ink, muted
        self.left = round(80 * self.k)
        self.right = self.w - round(80 * self.k)
        self.top = round(100 * self.k)
        self.bottom = self.h - round(100 * self.k)
        self.y = self.top

    def px(self, n: float) -> int:
        return round(n * self.k)

    def text(self, where: str, role: str, text: str, colour: str | None = None, width: int | None = None, x: int | None = None) -> int:
        """Draws wrapped text at self.y and moves down. Returns the height used."""
        spec = ROLE[role]
        words = len(text.split())
        if words > spec["words"]:
            fail(f"{where}: {role} has {words} words, at most {spec['words']}; cut words")
        face = font(self.style, spec["bold"], self.px(spec["size"]))
        x = self.left if x is None else x
        width = (self.right - x) if width is None else width
        lines = wrap(text, face, width)
        if len(lines) > spec["lines"]:
            fail(f"{where}: {role} needs {len(lines)} lines, at most {spec['lines']}; cut words, do not shrink")
        colour = colour or self.ink
        ratio = contrast(colour, self.background)
        needed = 3.0 if spec["size"] >= 84 else 4.5
        if ratio < needed:
            fail(f"{where}: {role} contrast {ratio:.2f}:1, needs {needed}:1")
        step = round(self.px(spec["size"]) * spec["leading"])
        start = self.y
        for line in lines:
            self.draw.text((x, self.y), line, font=face, fill=colour)
            self.y += step
        if self.y > self.bottom:
            fail(f"{where}: text runs below the safe area; cut words")
        return self.y - start

    def gap(self, n: float) -> None:
        self.y += self.px(n)

    def bar(self, colour: str) -> None:
        self.draw.rectangle([self.left, self.y, self.left + self.px(120), self.y + self.px(14)], fill=colour)
        self.y += self.px(48)


def theme_colours(kind: str, frame_spec: dict, brand: dict) -> tuple[str, str, str]:
    accent = brand.get("accent") or NEUTRAL["accent"]
    theme = frame_spec.get("theme") or ("accent" if kind in ("cover", "end") else "light")
    if theme == "accent":
        background = accent
        ink = best_text_on(background)
        muted = ink
    else:
        background = NEUTRAL["background"]
        ink = NEUTRAL["text"]
        muted = NEUTRAL["muted"]
    return background, ink, muted


def place_logo(frame: Frame, brand: dict, where: str) -> None:
    path = brand.get("logo")
    if not path:
        return
    if "://" in str(path):
        notes.append(f"{where}: the logo is an address, not a file; it was left out (save the file next to the spec to use it)")
        return
    if not os.path.exists(path):
        notes.append(f"{where}: logo file {path} not found; left out")
        return
    logo = Image.open(path).convert("RGBA")
    height = frame.px(96)
    logo = logo.resize((max(1, round(logo.width * height / logo.height)), height))
    if logo.width > frame.px(360):
        logo = logo.resize((frame.px(360), max(1, round(logo.height * frame.px(360) / logo.width))))
    corner = brand.get("logo_corner", "top-right")
    x = frame.left if "left" in corner else frame.right - logo.width
    y = frame.top - frame.px(40) if "top" in corner else frame.bottom + frame.px(40) - logo.height
    frame.image.paste(logo, (x, y), logo)


def draw_frame(index: int, total: int, spec: dict, size: tuple[int, int], brand: dict, numbered: bool) -> Image.Image:
    kind = spec.get("kind", "point")
    where = f"frame {index + 1} ({kind})"
    background, ink, muted = theme_colours(kind, spec, brand)
    f = Frame(size, brand.get("font", "sans"), background, ink, muted)
    highlight = brand.get("highlight")
    mark = highlight if highlight and contrast(highlight, background) >= 1.5 else ink
    logo_top = "top" in brand.get("logo_corner", "top-right") and brand.get("logo")
    if logo_top:
        f.gap(120)

    if kind == "cover":
        f.y = max(f.y, round(f.h * 0.30))
        f.bar(mark)
        f.text(where, "cover", spec["headline"])
        if spec.get("sub"):
            f.gap(36)
            f.text(where, "sub", spec["sub"])
    elif kind == "point":
        f.y = max(f.y, round(f.h * 0.18))
        f.bar(mark)
        f.text(where, "headline", spec["headline"])
        if spec.get("body"):
            f.gap(40)
            f.text(where, "body", spec["body"])
    elif kind == "list":
        f.y = max(f.y, round(f.h * 0.18))
        f.bar(mark)
        f.text(where, "headline", spec["headline"])
        f.gap(40)
        items = spec.get("items", [])
        if len(items) > 5:
            fail(f"{where}: {len(items)} items, at most 5 on one frame; split the list")
        for item in items:
            top = f.y + f.px(14)
            f.draw.rectangle([f.left, top, f.left + f.px(22), top + f.px(22)], fill=mark)
            f.text(where, "item", item, x=f.left + f.px(56))
            f.gap(22)
    elif kind == "figure":
        if not spec.get("period"):
            fail(f"{where}: a figure needs its period (for example 'Nov 2026')")
        f.gap(60)
        value_colour = brand.get("accent") if brand.get("accent") and contrast(brand["accent"], background) >= 3 else ink
        f.text(where, "value", str(spec["value"]), colour=value_colour)
        if spec.get("unit"):
            f.text(where, "unit", spec["unit"])
        if spec.get("caption"):
            f.gap(36)
            f.text(where, "body", spec["caption"])
        label = " · ".join(p for p in (spec.get("period"), spec.get("source")) if p)
        f.y = f.bottom - f.px(110)
        f.text(where, "label", label, colour=muted)
    elif kind == "checklist":
        f.y = max(f.y, round(f.h * 0.14))
        f.bar(mark)
        f.text(where, "headline", spec["headline"])
        f.gap(40)
        items = spec.get("items", [])
        if len(items) > 8:
            fail(f"{where}: {len(items)} items, at most 8 on one checklist page; split it")
        for item in items:
            top = f.y + f.px(8)
            box = f.px(34)
            f.draw.rectangle([f.left, top, f.left + box, top + box], outline=ink, width=max(2, f.px(4)))
            f.text(where, "item", item, x=f.left + f.px(64))
            f.gap(18)
    elif kind == "steps":
        f.y = max(f.y, round(f.h * 0.14))
        f.bar(mark)
        f.text(where, "headline", spec["headline"])
        f.gap(40)
        items = spec.get("items", [])
        if len(items) > 6:
            fail(f"{where}: {len(items)} steps, at most 6 on one page; split them")
        number_face = font(f.style, True, f.px(46))
        for n, item in enumerate(items, start=1):
            f.draw.text((f.left, f.y), f"{n}.", font=number_face, fill=mark)
            f.text(where, "item", item, x=f.left + f.px(72))
            f.gap(22)
    elif kind == "sections":
        f.y = max(f.y, round(f.h * 0.12))
        f.bar(mark)
        f.text(where, "headline", spec["headline"])
        sections = spec.get("sections", [])
        if len(sections) > 4:
            fail(f"{where}: {len(sections)} sections, at most 4 on one page; split them")
        for section in sections:
            f.gap(40)
            f.text(where, "heading", section.get("heading", ""))
            if section.get("body"):
                f.gap(10)
                f.text(where, "detail", section["body"])
    elif kind == "grid":
        f.y = max(f.y, round(f.h * 0.12))
        f.bar(mark)
        f.text(where, "headline", spec["headline"])
        cells = spec.get("cells", [])
        if len(cells) != 4:
            fail(f"{where}: a grid has exactly 4 cells (2 x 2), not {len(cells)}")
        f.gap(48)
        gutter = f.px(32)
        cell_w = (f.right - f.left - gutter) // 2
        cell_h = (f.bottom - f.y - gutter) // 2
        top0 = f.y
        for i, cell in enumerate(cells[:4]):
            x = f.left + (i % 2) * (cell_w + gutter)
            y = top0 + (i // 2) * (cell_h + gutter)
            f.draw.rectangle([x, y, x + cell_w, y + cell_h], outline=muted, width=max(2, f.px(3)))
            pad = f.px(28)
            f.y = y + pad
            f.text(where, "cell", cell.get("heading", ""), x=x + pad, width=cell_w - 2 * pad)
            if cell.get("body"):
                f.gap(12)
                f.text(where, "cellbody", cell["body"], x=x + pad, width=cell_w - 2 * pad)
            if f.y > y + cell_h:
                fail(f"{where}: cell {i + 1} runs out of its box; cut words")
    elif kind == "end":
        f.y = max(f.y, round(f.h * 0.36))
        f.bar(mark)
        f.text(where, "headline", spec["headline"])
        if spec.get("sub"):
            f.gap(36)
            f.text(where, "sub", spec["sub"])
    else:
        fail(f"{where}: unknown kind '{kind}' (cover, point, list, figure, end, checklist, steps, sections, grid)")

    place_logo(f, brand, where)
    if numbered and total > 1 and index > 0:
        face = font(f.style, False, f.px(32))
        label = f"{index + 1}/{total}"
        corner_taken = "bottom-right" == brand.get("logo_corner") and brand.get("logo")
        x = f.left if corner_taken else f.right - round(face.getlength(label))
        f.draw.text((x, f.bottom + f.px(40) - f.px(32)), label, font=face, fill=muted)
    return f.image


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 render.py spec.json")
        return 2
    spec_path = Path(sys.argv[1])
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    output = spec.get("output", "png")
    if output not in ("png", "pdf"):
        fail(f"output '{output}' is not png or pdf")
        output = "png"
    size = tuple(spec.get("size", [1080, 1350]))
    if size not in SIZES[output]:
        house = "1080x1350, 1080x1080 or A4 1240x1754" if output == "pdf" else "1080x1350 or 1080x1080"
        notes.append(f"size {size[0]}x{size[1]} is not a house size ({house})")
    ratio = size[0] / size[1]
    if output == "png" and (ratio < 0.8 - 1e-6 or ratio > 3):
        fail(f"ratio {size[0]}:{size[1]} is outside LinkedIn's 3:1 to 4:5 for images")
    brand = spec.get("brand", {})
    for key in ("accent", "highlight"):
        if brand.get(key):
            rgb(brand[key])
    if not brand.get("accent"):
        notes.append("no brand accent colour: neutral look used")
    frames = spec["frames"]
    out = Path(spec.get("out", "visual"))
    if not out.is_absolute():
        out = spec_path.parent / out

    if output == "png" and len(frames) > MAX_IMAGES:
        fail(f"{len(frames)} frames; a post takes at most {MAX_IMAGES} images: merge or cut frames, or make a PDF")
    if output == "pdf" and len(frames) > LIMITS["pdf_pages"]:
        fail(f"{len(frames)} pages; LinkedIn takes at most {LIMITS['pdf_pages']} pages in a document")
    if output == "pdf" and len(frames) > LONG_DECK:
        notes.append(f"{len(frames)} pages is long for a LinkedIn deck; see whether some slides can go")
    images = [draw_frame(i, len(frames), fr, size, brand, spec.get("numbered", len(frames) > 1)) for i, fr in enumerate(frames)]
    written: list[Path] = []
    if output == "pdf":
        path = out.with_suffix(".pdf")
        # One page per frame. JPEG at high quality without chroma subsampling keeps type sharp on a phone.
        images[0].save(path, "PDF", save_all=True, append_images=images[1:], resolution=72.0, quality=95, subsampling=0,
                       title=spec.get("title") or out.name)
        written.append(path)
        if path.stat().st_size > LIMITS["pdf_bytes"]:
            fail(f"{path.name} is {path.stat().st_size / 1e6:.1f} MB; LinkedIn takes at most 100 MB per document")
        images = []
    for i, image in enumerate(images):
        path = out.with_name(f"{out.name}-{i + 1:02d}.png") if len(images) > 1 else out.with_suffix(".png")
        image.save(path, optimize=True)
        written.append(path)
        if path.stat().st_size > LIMITS["png_bytes"]:
            fail(f"{path.name} is {path.stat().st_size / 1e6:.1f} MB; LinkedIn takes at most 5 MB per image")

    print("Written:")
    for path in written:
        pages = f", {len(frames)} page{'s' if len(frames) != 1 else ''}" if path.suffix == ".pdf" else ""
        print(f"  {path}  {path.stat().st_size / 1024:.0f} KB{pages}")
    for note in notes:
        print(f"Note: {note}")
    for problem in problems:
        print(f"FAIL: {problem}")
    print("Checks passed." if not problems else f"{len(problems)} check(s) failed: fix the spec and run again.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
