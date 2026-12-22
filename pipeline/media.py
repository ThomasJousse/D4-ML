"""Compressed WebP thumbnail generator & local media cache for D4-ML."""

from __future__ import annotations

import hashlib
import io
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from schema import Product

CATEGORY_PALETTES: dict[str, tuple[tuple[int, int, int], tuple[int, int, int], str]] = {
    "Vélos": ((12, 74, 110), (2, 132, 199), "VELO"),
    "Pièces détachées": ((30, 41, 59), (71, 85, 105), "PIECE"),
    "Accessoires": ((17, 94, 89), (20, 184, 166), "ACC"),
    "Équipement & Textile": ((88, 28, 135), (147, 51, 234), "EQUIP"),
    "Outillage & Entretien": ((124, 45, 18), (234, 88, 12), "ATELIER"),
}


def _find_local_image(images_dir: Path | None, product: Product) -> Path | None:
    if not images_dir or not images_dir.exists():
        return None
    candidates = [product.model_code] + [v.article_code for v in product.variants]
    exts = (".webp", ".jpg", ".jpeg", ".png")
    for stem in candidates:
        for ext in exts:
            p = images_dir / f"{stem}{ext}"
            if p.exists():
                return p
    if product.image_source and not product.image_source.startswith("http"):
        p = Path(product.image_source)
        if not p.is_absolute():
            p = images_dir / p
        if p.exists():
            return p
    return None


def _compress_to_webp(img: Image.Image, out_path: Path, max_size: int = 320, quality: int = 78) -> None:
    img = img.convert("RGB")
    img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="WEBP", quality=quality, method=6)


def _draw_bike_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int, color: tuple[int, int, int]) -> None:
    # Stylized clean bicycle silhouette
    lw, rw = cx - 44, cx + 44
    wy = cy + 16
    r = 24
    draw.ellipse((lw - r, wy - r, lw + r, wy + r), outline=color, width=5)
    draw.ellipse((rw - r, wy - r, rw + r, wy + r), outline=color, width=5)
    draw.line([(lw, wy), (cx - 10, cy - 22), (cx + 26, cy - 22), (rw, wy)], fill=color, width=5)
    draw.line([(cx - 10, cy - 22), (cx + 2, wy), (cx + 26, cy - 22)], fill=color, width=5)
    draw.line([(cx - 18, cy - 30), (cx - 2, cy - 30)], fill=color, width=5)
    draw.line([(cx + 22, cy - 32), (cx + 36, cy - 32)], fill=color, width=5)


def _draw_gear_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int, color: tuple[int, int, int]) -> None:
    r_out, r_in = 34, 14
    draw.ellipse((cx - r_out, cy - r_out, cx + r_out, cy + r_out), outline=color, width=6)
    draw.ellipse((cx - r_in, cy - r_in, cx + r_in, cy + r_in), outline=color, width=5)
    for dx, dy in [(0, -40), (0, 40), (-40, 0), (40, 0), (-28, -28), (28, -28), (-28, 28), (28, 28)]:
        draw.rectangle((cx + dx - 5, cy + dy - 5, cx + dx + 5, cy + dy + 5), fill=color)


def _draw_wrench_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int, color: tuple[int, int, int]) -> None:
    draw.line([(cx - 34, cy + 34), (cx + 26, cy - 26)], fill=color, width=10)
    draw.ellipse((cx + 12, cy - 42, cx + 44, cy - 10), outline=color, width=6)
    draw.ellipse((cx - 46, cy + 16, cx - 18, cy + 44), outline=color, width=6)


def _generate_card_webp(product: Product, out_path: Path) -> None:
    """Generate a clean, crisp 320x240 WebP product card thumbnail when no photo is available."""
    w, h = 320, 240
    c1, c2, badge = CATEGORY_PALETTES.get(product.category, ((15, 23, 42), (51, 65, 85), "CYCLE"))

    # Slight deterministic tint variation per brand
    digest = int(hashlib.md5(product.brand.encode("utf-8")).hexdigest()[:2], 16)
    shift = (digest % 24) - 12

    img = Image.new("RGB", (w, h), c1)
    draw = ImageDraw.Draw(img)

    # Vertical smooth gradient
    for y in range(h):
        t = y / max(1, h - 1)
        r = max(0, min(255, int(c1[0] * (1 - t) + c2[0] * t + shift)))
        g = max(0, min(255, int(c1[1] * (1 - t) + c2[1] * t)))
        b = max(0, min(255, int(c1[2] * (1 - t) + c2[2] * t - shift // 2)))
        draw.line([(0, y), (w, y)], fill=(r, g, b))

    # Subtle geometric accent
    draw.ellipse((w - 130, -50, w + 40, 120), fill=(255, 255, 255))
    overlay = Image.new("RGB", (w, h), c2)
    img = Image.blend(img, overlay, 0.12)
    draw = ImageDraw.Draw(img)

    # Category emblem
    icon_color = (235, 245, 255)
    if product.category == "Vélos":
        _draw_bike_icon(draw, w // 2, 108, icon_color)
    elif product.category == "Pièces détachées":
        _draw_gear_icon(draw, w // 2, 106, icon_color)
    else:
        _draw_wrench_icon(draw, w // 2, 106, icon_color)

    font_sm = ImageFont.load_default()
    # Top badge & brand
    draw.rounded_rectangle((14, 14, 106, 36), radius=6, fill=(10, 15, 28))
    draw.text((22, 20), badge, fill=(255, 255, 255), font=font_sm)
    draw.text((118, 20), product.brand[:18].upper(), fill=(241, 245, 249), font=font_sm)

    # Bottom footer band with model code & subcategory
    draw.rectangle((0, h - 54, w, h), fill=(11, 18, 32))
    sub = (product.subcategory or product.category)[:26]
    draw.text((14, h - 44), sub, fill=(148, 163, 184), font=font_sm)
    draw.text((14, h - 24), f"MOD {product.model_code}", fill=(56, 189, 248), font=font_sm)
    if product.price > 0:
        price_str = f"{product.price:.0f} EUR" if product.price.is_integer() else f"{product.price:.2f} EUR"
        draw.text((w - 92, h - 24), price_str, fill=(248, 250, 252), font=font_sm)

    _compress_to_webp(img, out_path, max_size=320, quality=80)


def ensure_thumbnails(
    products: list[Product],
    thumbs_dir: Path,
    images_dir: Path | None = None,
    fetch_remote: bool = False,
    force_regen: bool = False,
) -> dict[str, int]:
    """Ensure every product has a compressed WebP thumbnail in `thumbs_dir`."""
    thumbs_dir.mkdir(parents=True, exist_ok=True)
    stats = {"from_local": 0, "from_url": 0, "generated_placeholder": 0, "cached": 0}

    for prod in products:
        rel_path = f"catalog/thumbs/{prod.model_code}.webp"
        out_path = thumbs_dir / f"{prod.model_code}.webp"
        prod.thumb = rel_path

        if out_path.exists() and not force_regen:
            stats["cached"] += 1
            continue

        local_src = _find_local_image(images_dir, prod)
        if local_src:
            try:
                with Image.open(local_src) as im:
                    _compress_to_webp(im, out_path)
                stats["from_local"] += 1
                continue
            except Exception:
                pass

        if fetch_remote and prod.image_source.startswith("http"):
            try:
                req = urllib.request.Request(
                    prod.image_source,
                    headers={"User-Agent": "D4-ML-Local-Catalog/1.0"},
                )
                with urllib.request.urlopen(req, timeout=12) as resp:
                    raw = resp.read()
                with Image.open(io.BytesIO(raw)) as im:
                    _compress_to_webp(im, out_path)
                stats["from_url"] += 1
                continue
            except Exception:
                pass

        _generate_card_webp(prod, out_path)
        stats["generated_placeholder"] += 1

    return stats
