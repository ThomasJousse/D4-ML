import { Archive, Link2, Star, StickyNote, TrendingDown, TrendingUp } from 'lucide-react';
import type { SearchResultItem, WorkshopLink, WorkshopNote } from '../types/catalog';

interface ProductListProps {
  items: SearchResultItem[];
  selectedCode: string | null;
  notesByCode: Map<string, WorkshopNote>;
  linksByCode: Map<string, WorkshopLink[]>;
  onSelect: (modelCode: string, matchedArticleCode?: string) => void;
}

function formatPrice(val: number): string {
  return val.toLocaleString('fr-FR', {
    minimumFractionDigits: val % 1 === 0 ? 0 : 2,
    maximumFractionDigits: 2,
  });
}

export function ProductList({
  items,
  selectedCode,
  notesByCode,
  linksByCode,
  onSelect,
}: ProductListProps) {
  if (items.length === 0) {
    return (
      <div className="empty-state">
        <p className="empty-title">Aucun produit trouvé</p>
        <p className="empty-sub">
          Essayez un autre mot-clé, un code modèle (8 chiffres), un code article (7 chiffres) ou
          activez « Archivés SAV » dans les filtres.
        </p>
      </div>
    );
  }

  return (
    <div className="product-list" role="list">
      {items.map(({ product: p, matchedVariant }) => {
        const note = notesByCode.get(p.model_code);
        const manualLinks = linksByCode.get(p.model_code) ?? [];
        const totalCompat = p.auto_compatibles.length + manualLinks.length;
        const isSelected = selectedCode === p.model_code;
        const quickSpecs = Object.values(p.key_specs || {}).slice(0, 4);

        return (
          <button
            key={p.model_code}
            type="button"
            role="listitem"
            className={`product-card ${isSelected ? 'selected' : ''} ${
              p.status === 'archived' ? 'archived' : ''
            }`}
            onClick={() => onSelect(p.model_code, matchedVariant?.article_code)}
          >
            <div className="card-thumb-wrap">
              <img
                src={`./${p.thumb}`}
                alt={p.name}
                loading="lazy"
                decoding="async"
                className="card-thumb"
              />
              {p.is_new && <span className="thumb-badge new">NEW</span>}
              {p.status === 'archived' && (
                <span className="thumb-badge archived-badge">
                  <Archive size={10} /> SAV
                </span>
              )}
            </div>

            <div className="card-body">
              <div className="card-top-row">
                <span className="card-brand">
                  {p.brand}
                  {p.subcategory ? ` · ${p.subcategory}` : ''}
                </span>
                <div className="card-indicators">
                  {note?.favorite && <Star size={13} className="ind-fav" fill="currentColor" />}
                  {note?.note && <StickyNote size={13} className="ind-note" />}
                  {totalCompat > 0 && (
                    <span className="ind-compat" title={`${totalCompat} pièce(s) compatible(s)`}>
                      <Link2 size={11} />
                      {totalCompat}
                    </span>
                  )}
                </div>
              </div>

              <div className="card-title">{p.name}</div>

              <div className="card-meta-row">
                <span className="code-pill">MOD {p.model_code}</span>
                <span className="muted-tiny">
                  {p.variants.length} var.
                </span>
                {matchedVariant && (
                  <span className="match-variant-pill">
                    ART {matchedVariant.article_code} ({matchedVariant.size})
                  </span>
                )}
              </div>

              {quickSpecs.length > 0 && (
                <div className="card-specs-row">
                  {quickSpecs.map((val, idx) => (
                    <span key={idx} className="mini-spec-chip">
                      {val}
                    </span>
                  ))}
                </div>
              )}
            </div>

            <div className="card-price-col">
              <div className="price-main">{formatPrice(p.price)} €</div>
              {p.old_price && p.old_price > p.price && (
                <div className="price-old">{formatPrice(p.old_price)} €</div>
              )}
              {p.price_delta !== null && p.price_delta !== 0 && (
                <div className={`price-delta ${p.price_delta < 0 ? 'down' : 'up'}`}>
                  {p.price_delta < 0 ? <TrendingDown size={11} /> : <TrendingUp size={11} />}
                  {p.price_delta > 0 ? '+' : ''}
                  {formatPrice(p.price_delta)} €
                </div>
              )}
            </div>
          </button>
        );
      })}
    </div>
  );
}
