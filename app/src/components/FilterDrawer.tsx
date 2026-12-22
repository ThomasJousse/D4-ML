import { RotateCcw, X } from 'lucide-react';
import { DEFAULT_FILTERS, type SearchFilters } from '../types/catalog';

interface FilterDrawerProps {
  open: boolean;
  filters: SearchFilters;
  facets: {
    categories: string[];
    brands: string[];
    wheelSizes: string[];
    transmissions: string[];
    brakeTypes: string[];
    assistances: string[];
  };
  resultCount: number;
  onChange: (next: SearchFilters) => void;
  onClose: () => void;
}

export function FilterDrawer({
  open,
  filters,
  facets,
  resultCount,
  onChange,
  onClose,
}: FilterDrawerProps) {
  if (!open) return null;

  const set = <K extends keyof SearchFilters>(key: K, val: SearchFilters[K]) => {
    onChange({ ...filters, [key]: val });
  };

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="sheet-modal" onClick={(e) => e.stopPropagation()}>
        <div className="sheet-header">
          <h2>Filtres & Tri</h2>
          <div className="sheet-header-actions">
            <button
              type="button"
              className="ghost-btn"
              onClick={() => onChange({ ...DEFAULT_FILTERS })}
            >
              <RotateCcw size={15} />
              Réinitialiser
            </button>
            <button type="button" className="icon-btn" onClick={onClose} aria-label="Fermer">
              <X size={20} />
            </button>
          </div>
        </div>

        <div className="sheet-body">
          <div className="filter-grid">
            <label className="field">
              <span>Tri</span>
              <select
                value={filters.sortBy}
                onChange={(e) => set('sortBy', e.target.value as SearchFilters['sortBy'])}
              >
                <option value="relevance">Pertinence</option>
                <option value="price_asc">Prix croissant</option>
                <option value="price_desc">Prix décroissant</option>
                <option value="rating">Meilleures notes</option>
                <option value="name">Ordre alphabétique</option>
              </select>
            </label>

            <label className="field">
              <span>Statut catalogue</span>
              <select
                value={filters.statusMode}
                onChange={(e) => set('statusMode', e.target.value as SearchFilters['statusMode'])}
              >
                <option value="active">Actifs uniquement</option>
                <option value="all">Actifs + Archivés SAV</option>
                <option value="archived">Archivés / Fin de série seuls</option>
              </select>
            </label>

            <label className="field">
              <span>Catégorie</span>
              <select value={filters.category} onChange={(e) => set('category', e.target.value)}>
                <option value="">Toutes catégories</option>
                {facets.categories.map((c) => (
                  <option key={c} value={c}>
                    {c}
                  </option>
                ))}
              </select>
            </label>

            <label className="field">
              <span>Marque</span>
              <select value={filters.brand} onChange={(e) => set('brand', e.target.value)}>
                <option value="">Toutes marques</option>
                {facets.brands.map((b) => (
                  <option key={b} value={b}>
                    {b}
                  </option>
                ))}
              </select>
            </label>

            <label className="field">
              <span>Prix min (€)</span>
              <input
                type="number"
                inputMode="decimal"
                placeholder="0"
                value={filters.priceMin}
                onChange={(e) => set('priceMin', e.target.value)}
              />
            </label>

            <label className="field">
              <span>Prix max (€)</span>
              <input
                type="number"
                inputMode="decimal"
                placeholder="5000"
                value={filters.priceMax}
                onChange={(e) => set('priceMax', e.target.value)}
              />
            </label>

            <label className="field">
              <span>Taille de roue</span>
              <select value={filters.wheelSize} onChange={(e) => set('wheelSize', e.target.value)}>
                <option value="">Toutes tailles</option>
                {facets.wheelSizes.map((w) => (
                  <option key={w} value={w}>
                    {w}
                  </option>
                ))}
              </select>
            </label>

            <label className="field">
              <span>Transmission</span>
              <select
                value={filters.transmission}
                onChange={(e) => set('transmission', e.target.value)}
              >
                <option value="">Toutes transmissions</option>
                {facets.transmissions.map((t) => (
                  <option key={t} value={t}>
                    {t}
                  </option>
                ))}
              </select>
            </label>

            <label className="field">
              <span>Freinage</span>
              <select value={filters.brakeType} onChange={(e) => set('brakeType', e.target.value)}>
                <option value="">Tous freinages</option>
                {facets.brakeTypes.map((f) => (
                  <option key={f} value={f}>
                    {f}
                  </option>
                ))}
              </select>
            </label>

            <label className="field">
              <span>Assistance</span>
              <select
                value={filters.assistance}
                onChange={(e) => set('assistance', e.target.value)}
              >
                <option value="">Musculaire & VAE</option>
                {facets.assistances.map((a) => (
                  <option key={a} value={a}>
                    {a}
                  </option>
                ))}
              </select>
            </label>
          </div>

          <div className="toggle-chips-group">
            <button
              type="button"
              className={`chip-toggle ${filters.onlyNew ? 'selected' : ''}`}
              onClick={() => set('onlyNew', !filters.onlyNew)}
            >
              Nouveautés uniquement
            </button>
            <button
              type="button"
              className={`chip-toggle ${filters.onlyPriceChanged ? 'selected' : ''}`}
              onClick={() => set('onlyPriceChanged', !filters.onlyPriceChanged)}
            >
              Variations de prix (Δ)
            </button>
            <button
              type="button"
              className={`chip-toggle ${filters.onlyFavorites ? 'selected' : ''}`}
              onClick={() => set('onlyFavorites', !filters.onlyFavorites)}
            >
              Favoris
            </button>
            <button
              type="button"
              className={`chip-toggle ${filters.onlyWithWorkshop ? 'selected' : ''}`}
              onClick={() => set('onlyWithWorkshop', !filters.onlyWithWorkshop)}
            >
              Avec notes / liens atelier
            </button>
          </div>
        </div>

        <div className="sheet-footer">
          <button type="button" className="primary-btn full-width" onClick={onClose}>
            Voir {resultCount} produit{resultCount > 1 ? 's' : ''}
          </button>
        </div>
      </div>
    </div>
  );
}
