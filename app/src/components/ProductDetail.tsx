import { useState } from 'react';
import {
  Archive,
  ArrowLeft,
  Check,
  ChevronDown,
  ChevronUp,
  Copy,
  ExternalLink,
  Image as ImageIcon,
  LifeBuoy,
  Star,
  TrendingDown,
  TrendingUp,
} from 'lucide-react';
import type { Product, WorkshopLink, WorkshopNote } from '../types/catalog';
import { WorkshopPanel } from './WorkshopPanel';

interface ProductDetailProps {
  product: Product;
  matchedArticleCode?: string;
  allProducts: Product[];
  productsByCode: Map<string, Product>;
  note: WorkshopNote | undefined;
  manualLinks: WorkshopLink[];
  isOnline: boolean;
  onBack: () => void;
  onSaveNote: (note: WorkshopNote) => Promise<void>;
  onAddLink: (targetCode: string, relation: string) => Promise<void>;
  onDeleteLink: (linkId: string) => Promise<void>;
  onOpenProduct: (modelCode: string) => void;
  onToast: (msg: string) => void;
}

function formatPrice(val: number): string {
  return val.toLocaleString('fr-FR', {
    minimumFractionDigits: val % 1 === 0 ? 0 : 2,
    maximumFractionDigits: 2,
  });
}

export function ProductDetail({
  product,
  matchedArticleCode,
  allProducts,
  productsByCode,
  note,
  manualLinks,
  isOnline,
  onBack,
  onSaveNote,
  onAddLink,
  onDeleteLink,
  onOpenProduct,
  onToast,
}: ProductDetailProps) {
  const [copiedKey, setCopiedKey] = useState<string | null>(null);
  const [showOnlineGallery, setShowOnlineGallery] = useState(false);
  const [collapsedGroups, setCollapsedGroups] = useState<Record<string, boolean>>({});

  const copyCode = async (code: string, label: string) => {
    try {
      await navigator.clipboard.writeText(code);
    } catch {
      const ta = document.createElement('textarea');
      ta.value = code;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      document.body.removeChild(ta);
    }
    setCopiedKey(code);
    onToast(`${label} ${code} copié !`);
    window.setTimeout(() => setCopiedKey((cur) => (cur === code ? null : cur)), 1800);
  };

  const toggleGroup = (name: string) => {
    setCollapsedGroups((prev) => ({ ...prev, [name]: !prev[name] }));
  };

  const allCollapsed =
    product.specs.length > 0 && product.specs.every((g) => collapsedGroups[g.group]);

  const toggleAllGroups = () => {
    if (allCollapsed) {
      setCollapsedGroups({});
    } else {
      const next: Record<string, boolean> = {};
      product.specs.forEach((g) => {
        next[g.group] = true;
      });
      setCollapsedGroups(next);
    }
  };

  const keySpecEntries = Object.entries(product.key_specs || {});

  return (
    <article className="detail-view">
      {/* Top sticky detail bar */}
      <div className="detail-topbar">
        <button type="button" className="back-btn" onClick={onBack}>
          <ArrowLeft size={18} />
          <span>Catalogue</span>
        </button>

        <div className="detail-topbar-actions">
          <button
            type="button"
            className="code-copy-pill"
            onClick={() => void copyCode(product.model_code, 'Code modèle')}
            title="Copier le code modèle"
          >
            <span>MOD {product.model_code}</span>
            {copiedKey === product.model_code ? <Check size={13} /> : <Copy size={13} />}
          </button>
        </div>
      </div>

      <div className="detail-scroll">
        {/* Hero */}
        <div className="detail-hero">
          <div className="detail-thumb-box">
            <img src={`./${product.thumb}`} alt={product.name} className="detail-thumb" />
            {isOnline && product.gallery_urls.length > 0 && (
              <button
                type="button"
                className="gallery-btn"
                onClick={() => setShowOnlineGallery((v) => !v)}
              >
                <ImageIcon size={13} />
                {showOnlineGallery ? 'Masquer galerie' : `Photos HD (${product.gallery_urls.length})`}
              </button>
            )}
          </div>

          <div className="detail-hero-info">
            <div className="detail-badges">
              <span className="brand-tag">{product.brand}</span>
              <span className="cat-tag">{product.category}</span>
              {product.subcategory && <span className="subcat-tag">{product.subcategory}</span>}
              {product.is_new && <span className="status-tag new">NOUVEAU</span>}
              {product.status === 'archived' && (
                <span className="status-tag archived">
                  <Archive size={12} /> ARCHIVÉ / FIN DE SÉRIE
                </span>
              )}
            </div>

            <h1 className="detail-title">{product.name}</h1>

            <div className="detail-price-row">
              <span className="detail-price">{formatPrice(product.price)} €</span>
              {product.old_price && product.old_price > product.price && (
                <span className="detail-old-price">{formatPrice(product.old_price)} €</span>
              )}
              {product.price_delta !== null && product.price_delta !== 0 && (
                <span className={`price-delta lg ${product.price_delta < 0 ? 'down' : 'up'}`}>
                  {product.price_delta < 0 ? <TrendingDown size={14} /> : <TrendingUp size={14} />}
                  {product.price_delta > 0 ? '+' : ''}
                  {formatPrice(product.price_delta)} € (était{' '}
                  {formatPrice(product.previous_price ?? product.price - product.price_delta)} €)
                </span>
              )}
              {product.rating !== null && (
                <span className="rating-pill">
                  <Star size={13} fill="currentColor" />
                  {product.rating.toFixed(1)}
                  {product.review_count ? ` (${product.review_count})` : ''}
                </span>
              )}
            </div>

            {product.summary && <p className="detail-summary">{product.summary}</p>}

            {/* External online links */}
            <div className="external-links-row">
              <a
                href={product.product_url || `https://www.decathlon.fr/search?Ntt=${product.model_code}`}
                target="_blank"
                rel="noopener noreferrer"
                className={`ext-link-btn ${!isOnline ? 'offline-hint' : ''}`}
              >
                <ExternalLink size={14} />
                Fiche decathlon.fr {!isOnline && '(réseau requis)'}
              </a>
              <a
                href={product.support_url || `https://support.decathlon.fr/search?q=${product.model_code}`}
                target="_blank"
                rel="noopener noreferrer"
                className={`ext-link-btn sav ${!isOnline ? 'offline-hint' : ''}`}
              >
                <LifeBuoy size={14} />
                SAV & Notices support.decathlon.fr
              </a>
            </div>
          </div>
        </div>

        {/* Optional online full-res gallery */}
        {showOnlineGallery && isOnline && product.gallery_urls.length > 0 && (
          <div className="online-gallery-strip">
            {product.gallery_urls.map((url, idx) => (
              <a key={idx} href={url} target="_blank" rel="noopener noreferrer">
                <img src={url} alt={`${product.name} photo ${idx + 1}`} loading="lazy" />
              </a>
            ))}
          </div>
        )}

        {/* Key Specs Grid */}
        {keySpecEntries.length > 0 && (
          <section className="detail-section">
            <h3 className="section-title-simple">Repères rapides</h3>
            <div className="key-specs-grid">
              {keySpecEntries.map(([k, v]) => (
                <div key={k} className="key-spec-box">
                  <span className="key-spec-label">{k.replace(/_/g, ' ')}</span>
                  <span className="key-spec-value">{v}</span>
                </div>
              ))}
            </div>
            {product.tags.length > 0 && (
              <div className="chip-row mt-8">
                {product.tags.map((t) => (
                  <span key={t} className="readonly-chip">
                    {t}
                  </span>
                ))}
              </div>
            )}
          </section>
        )}

        {/* Variants & 7-digit Article Codes Table */}
        <section className="detail-section">
          <div className="section-heading">
            <h3>Variantes & Codes Articles 7 chiffres ({product.variants.length})</h3>
          </div>
          <div className="variants-table-wrap">
            <table className="variants-table">
              <thead>
                <tr>
                  <th>Code article</th>
                  <th>Taille / Variante</th>
                  <th>Couleur</th>
                  <th>Poids</th>
                  <th>Prix</th>
                  <th>EAN-13</th>
                </tr>
              </thead>
              <tbody>
                {product.variants.map((v) => {
                  const isMatched = matchedArticleCode === v.article_code;
                  return (
                    <tr key={v.article_code} className={isMatched ? 'highlighted-row' : ''}>
                      <td>
                        <button
                          type="button"
                          className={`copy-sku-btn ${copiedKey === v.article_code ? 'copied' : ''}`}
                          onClick={() => void copyCode(v.article_code, 'Code article')}
                          title="Copier le code article 7 chiffres"
                        >
                          <span className="mono">{v.article_code}</span>
                          {copiedKey === v.article_code ? <Check size={13} /> : <Copy size={13} />}
                        </button>
                      </td>
                      <td>
                        <strong>{v.size}</strong>
                      </td>
                      <td>{v.color || '—'}</td>
                      <td>{v.weight || '—'}</td>
                      <td className="mono">{formatPrice(v.price || product.price)} €</td>
                      <td>
                        {v.ean ? (
                          <button
                            type="button"
                            className="ean-copy-btn mono"
                            onClick={() => void copyCode(v.ean, 'EAN')}
                            title="Copier le code-barres EAN"
                          >
                            {v.ean}
                          </button>
                        ) : (
                          '—'
                        )}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </section>

        {/* Exhaustive Technical Specs */}
        {product.specs.length > 0 && (
          <section className="detail-section">
            <div className="section-heading">
              <h3>Fiche Technique Complète</h3>
              <button type="button" className="ghost-btn sm" onClick={toggleAllGroups}>
                {allCollapsed ? 'Tout déplier' : 'Tout replier'}
              </button>
            </div>
            <div className="spec-groups">
              {product.specs.map((g) => {
                const collapsed = Boolean(collapsedGroups[g.group]);
                return (
                  <div key={g.group} className="spec-group-card">
                    <button
                      type="button"
                      className="spec-group-header"
                      onClick={() => toggleGroup(g.group)}
                    >
                      <span>{g.group}</span>
                      {collapsed ? <ChevronDown size={16} /> : <ChevronUp size={16} />}
                    </button>
                    {!collapsed && (
                      <dl className="spec-dl">
                        {g.items.map((item, idx) => (
                          <div key={idx} className="spec-dl-row">
                            <dt>{item.label}</dt>
                            <dd>{item.value}</dd>
                          </div>
                        ))}
                      </dl>
                    )}
                  </div>
                );
              })}
            </div>
          </section>
        )}

        {/* Full Description */}
        {product.description && product.description !== product.summary && (
          <section className="detail-section">
            <h3 className="section-title-simple">Description détaillée</h3>
            <p className="detail-description">{product.description}</p>
          </section>
        )}

        {/* Personal Workshop Notebook & Bidirectional Links */}
        <WorkshopPanel
          key={product.model_code}
          product={product}
          allProducts={allProducts}
          productsByCode={productsByCode}
          note={note}
          manualLinks={manualLinks}
          onSaveNote={onSaveNote}
          onAddLink={onAddLink}
          onDeleteLink={onDeleteLink}
          onOpenProduct={onOpenProduct}
          onToast={onToast}
        />
      </div>
    </article>
  );
}
