"""Multi-format parsers (JSON, NDJSON, CSV, XLSX, XML) for D4-ML."""

from __future__ import annotations

import csv
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from schema import (
    CompatibilityRef,
    Product,
    SpecGroup,
    SpecItem,
    Variant,
    normalize_category,
)

DEFAULT_MAPPING_PATH = Path(__file__).parent / "mapping.example.json"


def load_mapping(mapping_path: Path | None) -> dict[str, Any]:
    path = mapping_path or DEFAULT_MAPPING_PATH
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _pick(row: dict[str, Any], candidates: list[str]) -> Any:
    lower_map = {str(k).strip().lower(): v for k, v in row.items()}
    for c in candidates:
        key = c.strip().lower()
        if key in lower_map and lower_map[key] not in (None, ""):
            return lower_map[key]
    return None


def _parse_float(value: Any) -> float | None:
    if value in (None, ""):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    cleaned = re.sub(r"[^\d,.\-]", "", str(value)).replace(",", ".")
    try:
        return float(cleaned)
    except ValueError:
        return None


def _is_decathlon_seller(seller: str, allowed_sellers: list[str]) -> bool:
    s = (seller or "").strip().lower()
    allowed = {a.strip().lower() for a in allowed_sellers}
    if s in allowed:
        return True
    return "decathlon" in s and "marketplace" not in s


def _build_default_urls(model_code: str, product_url: str, support_url: str) -> tuple[str, str]:
    p_url = product_url.strip()
    if not p_url and model_code:
        p_url = f"https://www.decathlon.fr/search?Ntt={model_code}"
    s_url = support_url.strip()
    if not s_url and model_code:
        s_url = f"https://support.decathlon.fr/search?q={model_code}"
    return p_url, s_url


def _rows_to_products(
    rows: list[dict[str, Any]],
    mapping: dict[str, Any],
    include_marketplace: bool = False,
) -> tuple[list[Product], dict[str, int]]:
    fields = mapping.get("fields", {})
    spec_prefix = str(mapping.get("spec_columns_prefix", "spec_"))
    allowed_sellers = mapping.get("decathlon_sellers", ["decathlon", ""])

    grouped: dict[str, Product] = {}
    stats = {"rows_read": len(rows), "skipped_marketplace": 0, "skipped_invalid": 0}

    for row in rows:
        seller = str(_pick(row, fields.get("seller", ["seller"])) or "Decathlon").strip()
        if not include_marketplace and not _is_decathlon_seller(seller, allowed_sellers):
            stats["skipped_marketplace"] += 1
            continue

        model_code = str(_pick(row, fields.get("model_code", ["model_code"])) or "").strip()
        article_code = str(_pick(row, fields.get("article_code", ["article_code"])) or "").strip()
        name = str(_pick(row, fields.get("name", ["name"])) or "").strip()

        if not model_code and article_code:
            model_code = article_code
        if not model_code or not name:
            stats["skipped_invalid"] += 1
            continue

        brand = str(_pick(row, fields.get("brand", ["brand"])) or "DECATHLON").strip()
        raw_cat = str(_pick(row, fields.get("category", ["category"])) or "").strip()
        subcategory = str(_pick(row, fields.get("subcategory", ["subcategory"])) or "").strip()
        category = normalize_category(f"{raw_cat} {subcategory} {name}")
        price = _parse_float(_pick(row, fields.get("price", ["price"]))) or 0.0
        old_price = _parse_float(_pick(row, fields.get("old_price", ["old_price"])))
        size = str(_pick(row, fields.get("size", ["size"])) or "Unique").strip()
        color = str(_pick(row, fields.get("color", ["color"])) or "").strip()
        ean = str(_pick(row, fields.get("ean", ["ean"])) or "").strip()
        weight = str(_pick(row, fields.get("weight", ["weight"])) or "").strip()
        description = str(_pick(row, fields.get("description", ["description"])) or "").strip()
        image_url = str(_pick(row, fields.get("image_url", ["image_url"])) or "").strip()
        p_url, s_url = _build_default_urls(
            model_code,
            str(_pick(row, fields.get("product_url", ["product_url"])) or ""),
            str(_pick(row, fields.get("support_url", ["support_url"])) or ""),
        )

        # Extract spec_* columns or specs_json
        extra_specs: list[SpecItem] = []
        key_specs: dict[str, str] = {}
        for k, v in row.items():
            if v in (None, ""):
                continue
            ks = str(k).strip()
            if ks.lower().startswith(spec_prefix.lower()):
                label = ks[len(spec_prefix):].replace("_", " ").strip().capitalize()
                val = str(v).strip()
                extra_specs.append(SpecItem(label=label, value=val))
                key_specs[ks[len(spec_prefix):].strip().lower()] = val

        specs_raw = _pick(row, fields.get("specs_json", ["specs_json"]))
        specs_groups: list[SpecGroup] = []
        if isinstance(specs_raw, str) and specs_raw.strip().startswith(("{", "[")):
            try:
                parsed_specs = json.loads(specs_raw)
                if isinstance(parsed_specs, dict):
                    items = [SpecItem(label=str(k), value=str(v)) for k, v in parsed_specs.items()]
                    if items:
                        specs_groups.append(SpecGroup(group="Caractéristiques", items=items))
                elif isinstance(parsed_specs, list):
                    for g in parsed_specs:
                        if isinstance(g, dict) and g.get("items"):
                            specs_groups.append(
                                SpecGroup(
                                    group=str(g.get("group", "Caractéristiques")),
                                    items=[SpecItem(label=str(i["label"]), value=str(i["value"])) for i in g["items"]],
                                )
                            )
            except json.JSONDecodeError:
                pass
        if extra_specs:
            specs_groups.append(SpecGroup(group="Caractéristiques techniques", items=extra_specs))

        # Extract explicit compatibilities (comma/semicolon separated model codes)
        compat_raw = _pick(row, fields.get("compatible_codes", ["compatible_codes"]))
        compat_refs: list[CompatibilityRef] = []
        if compat_raw:
            for token in re.split(r"[,;|\s]+", str(compat_raw)):
                t = token.strip()
                if t and t != model_code:
                    compat_refs.append(CompatibilityRef(target_model_code=t, relation="compatible"))

        if model_code not in grouped:
            grouped[model_code] = Product(
                model_code=model_code,
                name=name,
                brand=brand,
                category=category,
                subcategory=subcategory,
                price=price,
                old_price=old_price,
                seller=seller,
                summary=description[:220],
                description=description,
                key_specs=key_specs,
                specs=specs_groups,
                gallery_urls=[image_url] if image_url.startswith("http") else [],
                product_url=p_url,
                support_url=s_url,
                auto_compatibles=compat_refs,
                image_source=image_url,
            )

        prod = grouped[model_code]
        if article_code:
            existing_codes = {v.article_code for v in prod.variants}
            if article_code not in existing_codes:
                prod.variants.append(
                    Variant(
                        article_code=article_code,
                        size=size,
                        color=color,
                        ean=ean,
                        price=price,
                        weight=weight,
                    )
                )

    # Ensure every product has at least one variant entry for uniform UI display
    for prod in grouped.values():
        if not prod.variants:
            prod.variants.append(
                Variant(
                    article_code=prod.model_code[-7:],
                    size="Unique",
                    price=prod.price,
                )
            )
        if prod.price == 0.0 and prod.variants:
            prod.price = prod.variants[0].price

    return list(grouped.values()), stats


def parse_input_file(
    input_path: Path,
    mapping_path: Path | None = None,
    include_marketplace: bool = False,
) -> tuple[list[Product], dict[str, int]]:
    """Parse JSON, NDJSON, CSV, XLSX, or XML catalog source into canonical Products."""
    suffix = input_path.suffix.lower()
    mapping = load_mapping(mapping_path)
    allowed_sellers = mapping.get("decathlon_sellers", ["decathlon", ""])

    if suffix == ".json":
        with input_path.open("r", encoding="utf-8") as f:
            payload = json.load(f)
        items = payload.get("products", payload) if isinstance(payload, dict) else payload
        if not isinstance(items, list):
            raise ValueError("Le JSON doit contenir une liste de produits ou un objet { 'products': [...] }.")
        # Check if already in canonical D4-ML schema (contains specs/variants lists)
        if items and isinstance(items[0], dict) and ("variants" in items[0] or "specs" in items[0]):
            products: list[Product] = []
            skipped_mp = 0
            for raw in items:
                p = Product.from_dict(raw)
                if not include_marketplace and not _is_decathlon_seller(p.seller, allowed_sellers):
                    skipped_mp += 1
                    continue
                p.product_url, p.support_url = _build_default_urls(p.model_code, p.product_url, p.support_url)
                products.append(p)
            return products, {"rows_read": len(items), "skipped_marketplace": skipped_mp, "skipped_invalid": 0}
        return _rows_to_products(items, mapping, include_marketplace=include_marketplace)

    if suffix == ".ndjson" or suffix == ".jsonl":
        rows = []
        with input_path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
        return _rows_to_products(rows, mapping, include_marketplace=include_marketplace)

    if suffix == ".csv":
        raw_bytes = input_path.read_bytes()
        try:
            text = raw_bytes.decode("utf-8-sig")
        except UnicodeDecodeError:
            text = raw_bytes.decode("latin-1")
        sample = text[:4096]
        delimiter = ";" if sample.count(";") >= sample.count(",") else ","
        reader = csv.DictReader(text.splitlines(), delimiter=delimiter)
        return _rows_to_products(list(reader), mapping, include_marketplace=include_marketplace)

    if suffix == ".xlsx":
        import openpyxl

        wb = openpyxl.load_workbook(input_path, read_only=True, data_only=True)
        ws = wb.active
        rows_iter = ws.iter_rows(values_only=True)
        headers = [str(h).strip() if h is not None else f"col_{i}" for i, h in enumerate(next(rows_iter, []))]
        rows = []
        for values in rows_iter:
            if not any(v is not None for v in values):
                continue
            rows.append({headers[i]: values[i] for i in range(min(len(headers), len(values)))})
        wb.close()
        return _rows_to_products(rows, mapping, include_marketplace=include_marketplace)

    if suffix == ".xml":
        tree = ET.parse(input_path)
        root = tree.getroot()
        rows = []
        for tag_name in ("item", "product", "offer", "entry"):
            nodes = root.findall(f".//{tag_name}")
            if not nodes:
                # Handle namespaced XML (e.g. Google Shopping g:id)
                nodes = [el for el in root.iter() if el.tag.lower().endswith(f"}}{tag_name}")]
            if nodes:
                for node in nodes:
                    row: dict[str, Any] = {}
                    for child in node:
                        clean_tag = child.tag.split("}")[-1]
                        if child.text and child.text.strip():
                            row[clean_tag] = child.text.strip()
                    if row:
                        rows.append(row)
                break
        return _rows_to_products(rows, mapping, include_marketplace=include_marketplace)

    raise ValueError(f"Format non supporté: {suffix}. Formats acceptés: .json, .ndjson, .csv, .xlsx, .xml")


def enrich_bidirectional_compatibilities(products: list[Product]) -> None:
    """Ensure auto_compatibles are symmetric and also detect model_code references in specs."""
    by_code = {p.model_code: p for p in products}
    code_pattern = re.compile(r"\b(\d{7,8})\b")

    # 1. Detect explicit references in specs / descriptions to other known model codes
    for prod in products:
        existing_targets = {c.target_model_code for c in prod.auto_compatibles}
        text_blobs = [prod.description, prod.summary]
        for g in prod.specs:
            for item in g.items:
                text_blobs.append(f"{item.label}: {item.value}")
        combined = " ".join(text_blobs)
        for m in code_pattern.findall(combined):
            if m in by_code and m != prod.model_code and m not in existing_targets:
                prod.auto_compatibles.append(CompatibilityRef(target_model_code=m, relation="référencé"))
                existing_targets.add(m)

    # 2. Make all auto_compatibles bidirectional
    for prod in products:
        for ref in list(prod.auto_compatibles):
            target = by_code.get(ref.target_model_code)
            if not target:
                continue
            target_existing = {c.target_model_code for c in target.auto_compatibles}
            if prod.model_code not in target_existing:
                target.auto_compatibles.append(
                    CompatibilityRef(target_model_code=prod.model_code, relation=ref.relation)
                )
