#!/usr/bin/env python3
"""Extract icons from a PDF as transparent PNGs and check that they are clean.

Also accepts a single PNG, JPG, or WebP, such as a downloaded or generated image.

Usage: .venv/bin/python scripts/extract_icons.py <pdf-or-image> [--size 512] [--gap 3]
       (Windows: .venv/Scripts/python)
Output: vault/work/<file-name>/icons/icon_001.png ..., report.json,
        icons/originals/ (copies from before background removal),
        contact_sheet_01.png ... (each icon on checkerboard, dark, white, x-ray, and x-ray of the original)

Handles embedded images and vector artwork. Uniform backgrounds are removed
automatically. Watermarks are only ever flagged, never removed: a watermark
usually means the icon isn't licensed for use.

These checks can flag problems but can't prove an icon is clean. Someone still
has to look at the contact sheet.

Needs: python -m venv .venv, then .venv/bin/pip install pymupdf pillow numpy (Windows: .venv/Scripts/pip)
"""
import argparse
import io
import json
import re
import sys
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image, ImageDraw, ImageOps

STOCK_MARKS = re.compile(
    r"shutterstock|adobe\s*stock|istock|getty\s*images|dreamstime|depositphotos|123rf|alamy|pngtree|"
    r"freepik|flaticon|vecteezy|envato|noun\s*project|watermark|not for resale|copyright|©|"
    r"\b(?:sample|preview|demo|proof)\b",
    re.I,
)
# Producer and creator are left out: "Preview" there just means the macOS app.
METADATA_FIELDS = ("title", "author", "subject", "keywords")
MARK_ANNOTS = {"Watermark", "Stamp"}
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".webp"}
TILE = 160
PER_SHEET = 40


def to_rgba(pix: pymupdf.Pixmap) -> Image.Image:
    if pix.colorspace and pix.colorspace.n > 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    return Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGBA")


def embedded_image(doc: pymupdf.Document, xref: int, smask: int) -> Image.Image:
    img = to_rgba(pymupdf.Pixmap(doc, xref))
    if smask:
        mask = to_rgba(pymupdf.Pixmap(doc, smask)).convert("L").resize(img.size)
        img.putalpha(mask)
    return img


def fit(img: Image.Image, size: int) -> Image.Image:
    if max(img.size) <= size:
        return img
    img = img.copy()
    img.thumbnail((size, size), Image.LANCZOS)
    return img


def is_page_background(drawing: dict, page_area: float) -> bool:
    """A plain rectangle covering the page. A large icon has other shapes or curves."""
    items = drawing["items"]
    plain = len(items) <= 4 and all(item[0] in ("re", "qu", "l") for item in items)
    return plain and drawing["rect"].get_area() >= 0.9 * page_area


def extract(doc: pymupdf.Document, size: int, gap: float):
    """Return (icons, notes). Each icon is {"page", "source", "image"}."""
    icons, notes = [], []
    pages_by_xref = {}
    for page in doc:
        page_area = page.rect.get_area()
        for item in page.get_images(full=True):
            xref, smask = item[0], item[1]
            pages_by_xref.setdefault(xref, set()).add(page.number)
            rects = page.get_image_rects(xref)
            covered = sum(r.get_area() for r in rects)
            source = "flattened-page" if covered >= 0.9 * page_area else "image"
            if source == "flattened-page":
                notes.append(f"Page {page.number + 1} is one flattened image; icons can't be separated from it.")
            icons.append({"page": page.number + 1, "source": source, "xref": xref,
                          "image": fit(embedded_image(doc, xref, smask), size)})

        all_drawings = page.get_drawings()
        drawings = [d for d in all_drawings if not is_page_background(d, page_area)]
        if len(drawings) < len(all_drawings):
            notes.append(f"Page {page.number + 1} draws a full-page background behind its artwork.")
        if not drawings:
            continue
        for rect in page.cluster_drawings(drawings=drawings, x_tolerance=gap, y_tolerance=gap):
            if min(rect.width, rect.height) < 4:
                notes.append(f"Page {page.number + 1} has artwork under 4 points wide or tall that was skipped.")
                continue
            # Drawing rects exclude stroke width, and sharp corners extend past it.
            inside = [d for d in drawings if rect.contains(d["rect"])]
            pad = 1 + 2 * max((d.get("width") or 0 for d in inside), default=0)
            clip = (rect + (-pad, -pad, pad, pad)) & page.rect
            zoom = size / max(clip.width, clip.height)
            pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip, alpha=True)
            icons.append({"page": page.number + 1, "source": "vector", "xref": None, "image": to_rgba(pix)})

    overlays = {x for x, pages in pages_by_xref.items() if len(pages) >= 2}
    for icon in icons:
        icon["overlay"] = icon["xref"] in overlays
    return icons, notes


def document_flags(doc: pymupdf.Document) -> list:
    flags = []
    meta = " ".join(str((doc.metadata or {}).get(k) or "") for k in METADATA_FIELDS)
    if STOCK_MARKS.search(meta):
        flags.append(f"Stock or watermark wording in PDF metadata: {STOCK_MARKS.search(meta).group(0)}")
    for layer in (doc.get_ocgs() or {}).values():
        if STOCK_MARKS.search(layer.get("name", "")):
            flags.append(f"PDF layer named: {layer['name']}")
    for page in doc:
        hit = STOCK_MARKS.search(page.get_text())
        if hit:
            flags.append(f"Page {page.number + 1} text contains: {hit.group(0)}")
        for annot in page.annots() or []:
            if annot.type[1] in MARK_ANNOTS:
                flags.append(f"Page {page.number + 1} has a {annot.type[1]} annotation")
    return flags


def image_file_flags(path: str) -> list:
    img = Image.open(path)
    fields = [v for k, v in img.info.items() if isinstance(v, str) and "xmp" not in k.lower()]
    fields += [str(img.getexif().get(tag, "")) for tag in (270, 315, 33432)]  # description, artist, copyright
    hit = STOCK_MARKS.search(" ".join(fields))
    return [f"Stock or watermark wording in image metadata: {hit.group(0)}"] if hit else []


def border_of(arr: np.ndarray) -> np.ndarray:
    return np.concatenate([arr[0], arr[-1], arr[:, 0], arr[:, -1]])


def background_state(img: Image.Image) -> str:
    alpha = np.asarray(img)[:, :, 3]
    corners = [alpha[0, 0], alpha[0, -1], alpha[-1, 0], alpha[-1, -1]]
    if all(c <= 5 for c in corners) or (border_of(alpha) >= 250).mean() <= 0.5:
        return "clear"
    return "present"


def remove_background(img: Image.Image, tolerance: int = 12):
    """Clear a uniform background connected to the edges.

    Returns (new image, share of removed pixels that weren't flat background), or (None, 0).
    """
    rgba = np.asarray(img).copy()
    rgb = rgba[:, :, :3].astype(int)
    corners = rgb[[0, 0, -1, -1], [0, -1, 0, -1]]
    if np.abs(corners - corners[0]).max() > tolerance:
        return None, 0.0
    distance = np.abs(rgb - corners[0]).max(axis=2)
    similar = distance <= tolerance
    reach = np.zeros_like(similar)
    reach[0], reach[-1], reach[:, 0], reach[:, -1] = similar[0], similar[-1], similar[:, 0], similar[:, -1]
    while True:
        grown = reach.copy()
        grown[1:] |= reach[:-1]
        grown[:-1] |= reach[1:]
        grown[:, 1:] |= reach[:, :-1]
        grown[:, :-1] |= reach[:, 1:]
        grown &= similar
        if (grown == reach).all():
            break
        reach = grown
    if (~reach).mean() < 0.02:
        return None, 0.0
    rgba[:, :, 3][reach] = 0
    return Image.fromarray(rgba, "RGBA"), float((distance[reach] > 2).mean())


def translucency(img: Image.Image) -> tuple:
    """Return (share of visible pixels that are see-through, largest share at one opacity level).

    Smooth edges spread across every level. A watermark sits at one opacity, so it forms a spike.
    """
    alpha = np.asarray(img)[:, :, 3]
    visible = max(int((alpha > 5).sum()), 1)
    partial = alpha[(alpha > 5) & (alpha < 250)]
    spike = np.histogram(partial, bins=range(6, 250, 8))[0].max() if partial.size else 0
    return partial.size / visible, int(spike) / visible


def icon_flags(icon: dict) -> list:
    flags = []
    share, spike = translucency(icon["image"])
    icon["translucent"] = round(share, 4)
    if share > 0.05 or spike > 0.005:
        flags.append("Semi-transparent area, which can be an overlay watermark")
    if icon["stray"] > 0.002:
        flags.append("Removed background wasn't one flat color, so a faint mark may be gone; check the original x-ray")
    if icon["overlay"]:
        flags.append("Same image repeats across pages, which is typical of a watermark")
    if icon["source"] == "flattened-page":
        flags.append("Flattened page, not a separate icon")
    return flags


def composite(img: Image.Image, background) -> Image.Image:
    canvas = background.copy() if isinstance(background, Image.Image) else Image.new("RGBA", img.size, background)
    canvas.alpha_composite(img)
    return canvas


def checkerboard(size) -> Image.Image:
    board = Image.new("RGBA", size, (255, 255, 255, 255))
    draw = ImageDraw.Draw(board)
    for y in range(0, size[1], 12):
        for x in range(0, size[0], 12):
            if (x + y) // 12 % 2:
                draw.rectangle([x, y, x + 11, y + 11], fill=(204, 204, 204, 255))
    return board


def tile(img: Image.Image, kind: str) -> Image.Image:
    size = (TILE, TILE)
    if kind in ("xray", "before"):
        base = composite(Image.fromarray(np.asarray(img).copy(), "RGBA"), (0, 0, 0, 255))
        return ImageOps.contain(ImageOps.equalize(base.convert("L")).convert("RGBA"), size).convert("RGBA")
    backgrounds = {"check": checkerboard(size), "dark": Image.new("RGBA", size, (18, 18, 22, 255)),
                   "white": Image.new("RGBA", size, (255, 255, 255, 255))}
    shown = ImageOps.contain(img, (TILE - 12, TILE - 12))
    canvas = backgrounds[kind].copy()
    canvas.alpha_composite(shown, ((TILE - shown.width) // 2, (TILE - shown.height) // 2))
    return canvas


def contact_sheets(icons: list, out: Path) -> list:
    paths = []
    kinds = ("check", "dark", "white", "xray", "before")
    for start in range(0, len(icons), PER_SHEET):
        batch = icons[start:start + PER_SHEET]
        rows = (len(batch) + 1) // 2
        sheet = Image.new("RGBA", (2 * (len(kinds) * TILE + 24), rows * (TILE + 26)), (40, 40, 46, 255))
        draw = ImageDraw.Draw(sheet)
        for i, icon in enumerate(batch):
            x0 = (i % 2) * (len(kinds) * TILE + 24) + 8
            y0 = (i // 2) * (TILE + 26) + 20
            mark = "  REVIEW" if icon["review"] else ""
            draw.text((x0, y0 - 16), f"{icon['name']}  background: {icon['background']}{mark}", fill=(255, 255, 255, 255))
            for j, kind in enumerate(kinds):
                source = icon["before"] if kind == "before" else icon["image"]
                sheet.paste(tile(source, kind).convert("RGB"), (x0 + j * TILE, y0))
        path = out / f"contact_sheet_{start // PER_SHEET + 1:02d}.png"
        sheet.convert("RGB").save(path)
        paths.append(path.name)
    return paths


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pdf")
    parser.add_argument("--size", type=int, default=512, help="longest side of each PNG")
    parser.add_argument("--gap", type=float, default=3, help="points between shapes that still count as one icon")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    out = root / "vault" / "work" / Path(args.pdf).stem
    icons_dir = out / "icons"
    icons_dir.mkdir(parents=True, exist_ok=True)
    for old in list(icons_dir.glob("**/icon_*.png")) + list(out.glob("contact_sheet_*.png")):
        old.unlink()
    (out / "report.json").unlink(missing_ok=True)

    if Path(args.pdf).suffix.lower() in IMAGE_TYPES:
        image = fit(Image.open(args.pdf).convert("RGBA"), args.size)
        icons = [{"page": 1, "source": "file", "xref": None, "overlay": False, "image": image}]
        notes, pdf_flags = [], image_file_flags(args.pdf)
    else:
        doc = pymupdf.open(args.pdf)
        icons, notes = extract(doc, args.size, args.gap)
        if not icons:
            print(f"No images or vector artwork found in {args.pdf}. Text-only or icon-font PDFs aren't supported.", file=sys.stderr)
            return 1
        pdf_flags = document_flags(doc)

    for n, icon in enumerate(icons, 1):
        icon["name"] = f"icon_{n:03d}.png"
        icon["background"] = background_state(icon["image"])
        icon["before"], icon["stray"] = icon["image"], 0.0
        if icon["background"] == "present":
            cleared, icon["stray"] = remove_background(icon["image"])
            if cleared is not None:
                icon["image"], icon["background"] = cleared, "removed"
                (icons_dir / "originals").mkdir(exist_ok=True)
                icon["before"].save(icons_dir / "originals" / icon["name"])
        icon["flags"] = icon_flags(icon)
        icon["review"] = bool(icon["flags"] or pdf_flags or icon["background"] != "clear")
        icon["image"].save(icons_dir / icon["name"])

    sheets = contact_sheets(icons, out)
    states = [i["background"] for i in icons]
    report = {
        "pdf": str(args.pdf),
        "summary": {
            "icons": len(icons),
            "background_clear": states.count("clear"),
            "background_removed": states.count("removed"),
            "background_present": states.count("present"),
            "need_review": sum(i["review"] for i in icons),
        },
        "pdf_flags": pdf_flags,
        "notes": sorted(set(notes)),
        "contact_sheets": sheets,
        "visual_review": "REQUIRED. Automated checks can flag watermarks but can't prove there are none.",
        "icons": [{k: i[k] for k in ("name", "page", "source", "background", "translucent", "flags", "review")} for i in icons],
    }
    (out / "report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report["summary"]), f"pdf_flags={len(pdf_flags)} out={out}")
    print("Visual review required: open the contact sheets.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
