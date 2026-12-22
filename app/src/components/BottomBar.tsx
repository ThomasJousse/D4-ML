import { useRef } from 'react';
import { Search, SlidersHorizontal, Star, Wrench, X } from 'lucide-react';

interface BottomBarProps {
  query: string;
  onQueryChange: (q: string) => void;
  activeFilterCount: number;
  onlyFavorites: boolean;
  onlyWithWorkshop: boolean;
  onToggleFavorites: () => void;
  onToggleWorkshop: () => void;
  onOpenFilters: () => void;
}

export function BottomBar({
  query,
  onQueryChange,
  activeFilterCount,
  onlyFavorites,
  onlyWithWorkshop,
  onToggleFavorites,
  onToggleWorkshop,
  onOpenFilters,
}: BottomBarProps) {
  const inputRef = useRef<HTMLInputElement>(null);

  return (
    <div className="bottom-bar" role="search">
      <div className="search-input-wrap">
        <Search size={18} className="search-icon" />
        <input
          ref={inputRef}
          type="search"
          inputMode="search"
          autoComplete="off"
          autoCorrect="off"
          spellCheck={false}
          className="search-input"
          placeholder="Nom, code 7/8 chiffres, EAN, 29&quot;, B05S…"
          value={query}
          onChange={(e) => onQueryChange(e.target.value)}
        />
        {query && (
          <button
            type="button"
            className="clear-search-btn"
            onClick={() => {
              onQueryChange('');
              inputRef.current?.focus();
            }}
            aria-label="Effacer la recherche"
          >
            <X size={16} />
          </button>
        )}
      </div>

      <div className="bottom-actions">
        <button
          type="button"
          className={`thumb-btn ${onlyFavorites ? 'active' : ''}`}
          onClick={onToggleFavorites}
          title="Favoris uniquement"
          aria-label="Filtrer par favoris"
        >
          <Star size={18} fill={onlyFavorites ? 'currentColor' : 'none'} />
        </button>

        <button
          type="button"
          className={`thumb-btn ${onlyWithWorkshop ? 'active' : ''}`}
          onClick={onToggleWorkshop}
          title="Produits avec notes ou liens atelier"
          aria-label="Filtrer carnet atelier"
        >
          <Wrench size={18} />
        </button>

        <button
          type="button"
          className={`thumb-btn ${activeFilterCount > 0 ? 'active' : ''}`}
          onClick={onOpenFilters}
          title="Filtres avancés & tri"
          aria-label="Ouvrir les filtres"
        >
          <SlidersHorizontal size={18} />
          {activeFilterCount > 0 && <span className="btn-badge">{activeFilterCount}</span>}
        </button>
      </div>
    </div>
  );
}
