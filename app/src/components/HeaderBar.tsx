import { Moon, RefreshCw, Sun, Wifi, WifiOff } from 'lucide-react';
import type { CatalogMeta } from '../types/catalog';

interface HeaderBarProps {
  totalResults: number;
  totalCatalog: number;
  searchMs: number;
  isOnline: boolean;
  theme: 'dark' | 'light';
  meta: CatalogMeta | null;
  syncing: boolean;
  onToggleTheme: () => void;
  onOpenSettings: () => void;
}

export function HeaderBar({
  totalResults,
  totalCatalog,
  searchMs,
  isOnline,
  theme,
  meta,
  syncing,
  onToggleTheme,
  onOpenSettings,
}: HeaderBarProps) {
  return (
    <header className="header-bar">
      <div className="header-left">
        <div className="brand-pill" title="D4-ML — Catalogue Cycle Hors Ligne">
          <span className="brand-dot" />
          <span className="brand-title">D4-ML</span>
        </div>
        <div className="header-stats">
          <strong>{totalResults}</strong>
          <span className="muted">/{totalCatalog}</span>
          {searchMs >= 0 && (
            <span className="latency-chip" title="Temps de recherche locale">
              {searchMs < 1 ? '<1' : Math.round(searchMs)} ms
            </span>
          )}
        </div>
      </div>

      <div className="header-actions">
        <span
          className={`status-pill ${isOnline ? 'online' : 'offline'}`}
          title={isOnline ? 'Réseau disponible' : 'Mode 100% hors ligne'}
        >
          {isOnline ? <Wifi size={13} /> : <WifiOff size={13} />}
          <span className="hide-xs">{isOnline ? 'En ligne' : 'Hors ligne'}</span>
        </span>

        <button
          type="button"
          className="icon-btn"
          onClick={onToggleTheme}
          title={theme === 'dark' ? 'Passer en mode clair (Rayon)' : 'Passer en mode sombre (Atelier)'}
          aria-label="Changer de thème"
        >
          {theme === 'dark' ? <Sun size={18} /> : <Moon size={18} />}
        </button>

        <button
          type="button"
          className={`icon-btn ${syncing ? 'spinning' : ''}`}
          onClick={onOpenSettings}
          title={
            meta
              ? `Sync & Carnet Atelier (version ${meta.version.slice(0, 10)})`
              : 'Synchronisation & Paramètres'
          }
          aria-label="Synchronisation et paramètres"
        >
          <RefreshCw size={18} />
        </button>
      </div>
    </header>
  );
}
