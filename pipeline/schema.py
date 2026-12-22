"""Canonical data schema for D4-ML offline cycling catalog."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


TOP_CATEGORIES = (
    "Vélos",
    "Pièces détachées",
    "Accessoires",
    "Équipement & Textile",
    "Outillage & Entretien",
)


@dataclass
class Variant:
    article_code: str
    size: str = "Unique"
    color: str = ""
    ean: str = ""
    price: float = 0.0
    weight: str = ""
    thumb: str = ""
    status: str = "active"  # active | archived

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class SpecItem:
    label: str
    value: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class SpecGroup:
    group: str
    items: list[SpecItem] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "group": self.group,
            "items": [item.to_dict() for item in self.items],
        }


@dataclass
class CompatibilityRef:
    target_model_code: str
    relation: str = "compatible"  # ex: "plaquettes", "chambre", "patte", "pneu", "transmission"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Product:
    model_code: str
    name: str
    brand: str
    category: str
    subcategory: str = ""
    price: float = 0.0
    old_price: float | None = None
    previous_price: float | None = None
    price_delta: float | None = None
    is_new: bool = False
    status: str = "active"  # active | archived
    seller: str = "Decathlon"
    first_seen_at: str = ""
    last_seen_at: str = ""
    rating: float | None = None
    review_count: int | None = None
    summary: str = ""
    description: str = ""
    key_specs: dict[str, str] = field(default_factory=dict)
    specs: list[SpecGroup] = field(default_factory=list)
    variants: list[Variant] = field(default_factory=list)
    thumb: str = ""
    gallery_urls: list[str] = field(default_factory=list)
    product_url: str = ""
    support_url: str = ""
    auto_compatibles: list[CompatibilityRef] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    image_source: str = ""  # internal pipeline hint, stripped from final pack

    def to_pack_dict(self) -> dict[str, Any]:
        d = {
            "model_code": self.model_code,
            "name": self.name,
            "brand": self.brand,
            "category": self.category,
            "subcategory": self.subcategory,
            "price": round(float(self.price), 2),
            "old_price": round(float(self.old_price), 2) if self.old_price is not None else None,
            "previous_price": round(float(self.previous_price), 2) if self.previous_price is not None else None,
            "price_delta": round(float(self.price_delta), 2) if self.price_delta is not None else None,
            "is_new": bool(self.is_new),
            "status": self.status,
            "seller": self.seller,
            "first_seen_at": self.first_seen_at,
            "last_seen_at": self.last_seen_at,
            "rating": round(float(self.rating), 2) if self.rating is not None else None,
            "review_count": int(self.review_count) if self.review_count is not None else None,
            "summary": self.summary,
            "description": self.description,
            "key_specs": self.key_specs,
            "specs": [g.to_dict() for g in self.specs],
            "variants": [v.to_dict() for v in self.variants],
            "thumb": self.thumb,
            "gallery_urls": self.gallery_urls,
            "product_url": self.product_url,
            "support_url": self.support_url,
            "auto_compatibles": [c.to_dict() for c in self.auto_compatibles],
            "tags": self.tags,
        }
        return d

    @staticmethod
    def from_dict(data: dict[str, Any]) -> "Product":
        specs = [
            SpecGroup(
                group=str(g.get("group", "Caractéristiques")),
                items=[
                    SpecItem(label=str(i.get("label", "")), value=str(i.get("value", "")))
                    for i in g.get("items", [])
                    if i.get("label") or i.get("value")
                ],
            )
            for g in data.get("specs", [])
        ]
        variants = [
            Variant(
                article_code=str(v.get("article_code", "")).strip(),
                size=str(v.get("size", "Unique")).strip() or "Unique",
                color=str(v.get("color", "")).strip(),
                ean=str(v.get("ean", "")).strip(),
                price=float(v.get("price", data.get("price", 0.0)) or 0.0),
                weight=str(v.get("weight", "")).strip(),
                thumb=str(v.get("thumb", "")).strip(),
                status=str(v.get("status", "active")).strip() or "active",
            )
            for v in data.get("variants", [])
        ]
        auto_compatibles = [
            CompatibilityRef(
                target_model_code=str(c.get("target_model_code", "")).strip(),
                relation=str(c.get("relation", "compatible")).strip() or "compatible",
            )
            for c in data.get("auto_compatibles", [])
            if c.get("target_model_code")
        ]
        return Product(
            model_code=str(data.get("model_code", "")).strip(),
            name=str(data.get("name", "")).strip(),
            brand=str(data.get("brand", "DECATHLON")).strip() or "DECATHLON",
            category=normalize_category(str(data.get("category", ""))),
            subcategory=str(data.get("subcategory", "")).strip(),
            price=float(data.get("price", 0.0) or 0.0),
            old_price=float(data["old_price"]) if data.get("old_price") not in (None, "") else None,
            previous_price=float(data["previous_price"]) if data.get("previous_price") not in (None, "") else None,
            price_delta=float(data["price_delta"]) if data.get("price_delta") not in (None, "") else None,
            is_new=bool(data.get("is_new", False)),
            status=str(data.get("status", "active")).strip() or "active",
            seller=str(data.get("seller", "Decathlon")).strip() or "Decathlon",
            first_seen_at=str(data.get("first_seen_at", "")).strip(),
            last_seen_at=str(data.get("last_seen_at", "")).strip(),
            rating=float(data["rating"]) if data.get("rating") not in (None, "") else None,
            review_count=int(data["review_count"]) if data.get("review_count") not in (None, "") else None,
            summary=str(data.get("summary", "")).strip(),
            description=str(data.get("description", "")).strip(),
            key_specs={str(k): str(v) for k, v in (data.get("key_specs") or {}).items() if v not in (None, "")},
            specs=specs,
            variants=variants,
            thumb=str(data.get("thumb", "")).strip(),
            gallery_urls=[str(u).strip() for u in (data.get("gallery_urls") or []) if str(u).strip()],
            product_url=str(data.get("product_url", "")).strip(),
            support_url=str(data.get("support_url", "")).strip(),
            auto_compatibles=auto_compatibles,
            tags=[str(t).strip() for t in (data.get("tags") or []) if str(t).strip()],
            image_source=str(data.get("image_source", "")).strip(),
        )


def normalize_category(raw: str) -> str:
    """Normalize arbitrary French/English category labels to the 5 D4-ML top categories."""
    s = (raw or "").strip().lower()
    if any(k in s for k in ("pièce", "piece", "composant", "pneu", "chambre", "frein", "transmission", "roue", "sav", "dérailleur", "derailleur", "patte")):
        return "Pièces détachées"
    if any(k in s for k in ("outil", "entretien", "atelier", "lubrifiant", "nettoy", "pied d'atelier", "pompe d'atelier", "clé")):
        return "Outillage & Entretien"
    if any(k in s for k in ("équip", "equip", "textile", "casque", "cuissard", "maillot", "gant", "chaussure", "veste", "lunette")):
        return "Équipement & Textile"
    if any(k in s for k in ("accessoire", "antivol", "éclairage", "eclairage", "porte-bagage", "sacoche", "bidon", "compteur", "gps", "pompe", "porte-vélo", "porte-velo", "béquille", "garde-boue")):
        return "Accessoires"
    if any(k in s for k in ("vélo", "velo", "vtt", "route", "gravel", "vae", "vtc", "cargo", "pliant", "enfant", "bmx", "bike")):
        return "Vélos"
    return "Accessoires"
