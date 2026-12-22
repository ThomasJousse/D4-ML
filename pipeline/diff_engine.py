"""Catalog diff & soft-archive engine for D4-ML."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from schema import Product


def compute_diff_and_merge(
    incoming: list[Product],
    previous: list[Product],
    now_iso: str | None = None,
) -> tuple[list[Product], dict[str, int]]:
    """
    Merge incoming active products with previous snapshot:
    - Marks brand new products as `is_new = True`
    - Tracks `previous_price` & `price_delta` when price changed
    - Soft-archives previously seen products absent from `incoming`
    - Preserves `first_seen_at`
    """
    ts = now_iso or datetime.now(timezone.utc).isoformat(timespec="seconds")
    prev_by_code = {p.model_code: p for p in previous}
    incoming_by_code = {p.model_code: p for p in incoming}

    has_history = len(prev_by_code) > 0
    stats = {
        "total_active": 0,
        "total_archived": 0,
        "new_products": 0,
        "price_drops": 0,
        "price_increases": 0,
        "newly_archived": 0,
        "reactivated": 0,
    }

    merged: list[Product] = []

    for code, prod in incoming_by_code.items():
        prev = prev_by_code.get(code)
        prod.last_seen_at = ts

        if prev is None:
            prod.first_seen_at = prod.first_seen_at or ts
            if has_history:
                prod.is_new = True
                stats["new_products"] += 1
            else:
                if prod.is_new:
                    stats["new_products"] += 1
                if prod.price_delta is not None:
                    if prod.price_delta < 0:
                        stats["price_drops"] += 1
                    elif prod.price_delta > 0:
                        stats["price_increases"] += 1
        else:
            prod.first_seen_at = prev.first_seen_at or ts
            if prev.status == "archived" and prod.status == "active":
                stats["reactivated"] += 1
            # Price comparison
            if prev.price > 0 and prod.price > 0 and abs(prod.price - prev.price) >= 0.01:
                prod.previous_price = prev.price
                prod.price_delta = round(prod.price - prev.price, 2)
                if prod.price_delta < 0:
                    stats["price_drops"] += 1
                else:
                    stats["price_increases"] += 1
            else:
                # Keep pre-seeded price_delta if no history diff
                if prod.price_delta is not None and not has_history:
                    if prod.price_delta < 0:
                        stats["price_drops"] += 1
                    elif prod.price_delta > 0:
                        stats["price_increases"] += 1

        if prod.status == "archived":
            stats["total_archived"] += 1
        else:
            stats["total_active"] += 1
        merged.append(prod)

    # Soft-archive missing products from previous snapshot
    for code, prev in prev_by_code.items():
        if code not in incoming_by_code:
            was_active = prev.status != "archived"
            prev.status = "archived"
            prev.is_new = False
            if was_active:
                stats["newly_archived"] += 1
            stats["total_archived"] += 1
            merged.append(prev)

    # Deterministic order: active first, then by category & name
    merged.sort(key=lambda p: (0 if p.status == "active" else 1, p.category, p.brand, p.name))
    return merged, stats
