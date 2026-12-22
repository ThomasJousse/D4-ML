"""
D4-ML Ingestion CLI
Transforms authorized CSV / Excel (.xlsx) / JSON / NDJSON / XML cycling catalog exports
into an ultra-fast offline PWA pack (manifest.json, catalog.json, thumbs/*.webp).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

# Allow running from repo root or pipeline/
sys.path.insert(0, str(Path(__file__).resolve().parent))

from diff_engine import compute_diff_and_merge
from media import ensure_thumbnails
from parsers import enrich_bidirectional_compatibilities, parse_input_file
from schema import Product


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_previous_snapshot(history_dir: Path) -> list[Product]:
    latest = history_dir / "latest_snapshot.json"
    if not latest.exists():
        return []
    with latest.open("r", encoding="utf-8") as f:
        payload = json.load(f)
    return [Product.from_dict(p) for p in payload.get("products", [])]


def save_snapshot(history_dir: Path, products: list[Product], version: str) -> None:
    history_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "version": version,
        "products": [p.to_pack_dict() for p in products],
    }
    encoded = json.dumps(payload, ensure_ascii=False, indent=2)
    (history_dir / "latest_snapshot.json").write_text(encoded, encoding="utf-8")
    safe_ts = version.replace(":", "-").replace("+", "_")
    (history_dir / f"snapshot_{safe_ts}.json").write_text(encoded, encoding="utf-8")


def build_pack(
    input_path: Path,
    output_dir: Path,
    history_dir: Path,
    mapping_path: Path | None = None,
    images_dir: Path | None = None,
    fetch_images: bool = False,
    force_thumbs: bool = False,
    include_marketplace: bool = False,
    no_diff: bool = False,
) -> dict:
    now_iso = datetime.now(timezone.utc).isoformat(timespec="seconds")
    incoming, parse_stats = parse_input_file(
        input_path,
        mapping_path=mapping_path,
        include_marketplace=include_marketplace,
    )

    previous = [] if no_diff else load_previous_snapshot(history_dir)
    merged, diff_stats = compute_diff_and_merge(incoming, previous, now_iso=now_iso)
    enrich_bidirectional_compatibilities(merged)

    thumbs_dir = output_dir / "thumbs"
    media_stats = ensure_thumbnails(
        merged,
        thumbs_dir=thumbs_dir,
        images_dir=images_dir,
        fetch_remote=fetch_images,
        force_regen=force_thumbs,
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    catalog_payload = {
        "version": now_iso,
        "source_file": input_path.name,
        "products": [p.to_pack_dict() for p in merged],
    }
    catalog_bytes = json.dumps(catalog_payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    catalog_file = output_dir / "catalog.json"
    catalog_file.write_bytes(catalog_bytes)

    catalog_hash = _sha256_bytes(catalog_bytes)
    thumbs_list = sorted(
        f"catalog/thumbs/{p.model_code}.webp"
        for p in merged
        if (thumbs_dir / f"{p.model_code}.webp").exists()
    )
    thumbs_total_bytes = sum(
        (thumbs_dir / f"{p.model_code}.webp").stat().st_size
        for p in merged
        if (thumbs_dir / f"{p.model_code}.webp").exists()
    )

    categories_count: dict[str, int] = {}
    brands_set: set[str] = set()
    for p in merged:
        if p.status == "active":
            categories_count[p.category] = categories_count.get(p.category, 0) + 1
            brands_set.add(p.brand)

    manifest = {
        "app": "D4-ML",
        "version": now_iso,
        "catalog_sha256": catalog_hash,
        "catalog_size_bytes": len(catalog_bytes),
        "thumbs_count": len(thumbs_list),
        "thumbs_total_bytes": thumbs_total_bytes,
        "thumbs": thumbs_list,
        "stats": {
            **diff_stats,
            "total_products": len(merged),
            "brands_count": len(brands_set),
            "categories": categories_count,
            "parse": parse_stats,
            "media": media_stats,
        },
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    if not no_diff:
        save_snapshot(history_dir, merged, now_iso)

    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description="D4-ML — Pipeline d'ingestion catalogue Cycle hors ligne")
    parser.add_argument("--input", "-i", type=Path, required=True, help="Fichier source (.json, .ndjson, .csv, .xlsx, .xml)")
    parser.add_argument("--mapping", "-m", type=Path, default=None, help="Fichier JSON de mapping de colonnes (optionnel)")
    parser.add_argument("--images-dir", type=Path, default=None, help="Dossier local contenant les photos sources (optionnel)")
    parser.add_argument("--fetch-images", action="store_true", help="Télécharger les images depuis les URLs autorisées du fichier source")
    parser.add_argument("--force-thumbs", action="store_true", help="Régénérer toutes les vignettes WebP existantes")
    parser.add_argument("--include-marketplace", action="store_true", help="Inclure les vendeurs tiers Marketplace (désactivé par défaut)")
    parser.add_argument("--no-diff", action="store_true", help="Ne pas comparer ni enregistrer dans data/history")
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "app" / "public" / "catalog",
        help="Dossier de sortie du pack PWA (défaut: app/public/catalog)",
    )
    parser.add_argument(
        "--history",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "data" / "history",
        help="Dossier des snapshots historiques pour le calcul des diffs",
    )

    args = parser.parse_args()
    manifest = build_pack(
        input_path=args.input,
        output_dir=args.output,
        history_dir=args.history,
        mapping_path=args.mapping,
        images_dir=args.images_dir,
        fetch_images=args.fetch_images,
        force_thumbs=args.force_thumbs,
        include_marketplace=args.include_marketplace,
        no_diff=args.no_diff,
    )
    st = manifest["stats"]
    print(f"[D4-ML] Pack généré avec succès -> {args.output}")
    print(f"  Version        : {manifest['version']}")
    print(f"  Actifs         : {st['total_active']} | Archivés: {st['total_archived']}")
    print(f"  Nouveautés     : {st['new_products']} | Prix baissés: {st['price_drops']} | Prix haussés: {st['price_increases']}")
    print(f"  Catalogue JSON : {manifest['catalog_size_bytes'] / 1024:.1f} Ko")
    print(f"  Vignettes WebP : {manifest['thumbs_count']} fichiers ({manifest['thumbs_total_bytes'] / 1024:.1f} Ko)")


if __name__ == "__main__":
    main()
