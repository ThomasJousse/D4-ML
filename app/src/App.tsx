import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Archive, Sparkles, TrendingDown } from 'lucide-react';
import {
  addWorkshopLink,
  deleteWorkshopLink,
  getAllProducts,
  getAllWorkshopLinks,
  getAllWorkshopNotes,
  getCatalogMeta,
  requestPersistentStorage,
  saveWorkshopNote,
} from './db/indexedDb';
import { importLocalCatalogFile, syncCatalogFromHost, type SyncProgress } from './db/sync';
import { CatalogSearchEngine } from './search/searchEngine';
import {
  DEFAULT_FILTERS,
  type CatalogMeta,
  type Product,
  type SearchFilters,
  type WorkshopLink,
  type WorkshopNote,
} from './types/catalog';
import { HeaderBar } from './components/HeaderBar';
import { BottomBar } from './components/BottomBar';
import { ProductList } from './components/ProductList';
import { ProductDetail } from './components/ProductDetail';
import { FilterDrawer } from './components/FilterDrawer';
import { SettingsSyncModal } from './components/SettingsSyncModal';

const THEME_KEY = 'd4ml-theme';

export function App() {
  const [products, setProducts] = useState<Product[]>([]);
  const [meta, setMeta] = useState<CatalogMeta | null>(null);
  const [notes, setNotes] = useState<WorkshopNote[]>([]);
  const [links, setLinks] = useState<WorkshopLink[]>([]);

  const [query, setQuery] = useState('');
  const [filters, setFilters] = useState<SearchFilters>({ ...DEFAULT_FILTERS });
  const [selectedCode, setSelectedCode] = useState<string | null>(null);
  const [matchedArticleCode, setMatchedArticleCode] = useState<string | undefined>(undefined);

  const [filterOpen, setFilterOpen] = useState(false);
  const [settingsOpen, setSettingsOpen] = useState(false);
  const [bootLoading, setBootLoading] = useState(true);
  const [syncing, setSyncing] = useState(false);
  const [syncProgress, setSyncProgress] = useState<SyncProgress | null>(null);
  const [toast, setToast] = useState<string | null>(null);
  const [isOnline, setIsOnline] = useState<boolean>(navigator.onLine);
  const [theme, setTheme] = useState<'dark' | 'light'>(() => {
    const saved = localStorage.getItem(THEME_KEY);
    if (saved === 'light' || saved === 'dark') return saved;
    return window.matchMedia?.('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
  });

  const toastTimer = useRef<number | null>(null);
  const showToast = useCallback((msg: string) => {
    setToast(msg);
    if (toastTimer.current) window.clearTimeout(toastTimer.current);
    toastTimer.current = window.setTimeout(() => setToast(null), 2600);
  }, []);

  // Theme application
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem(THEME_KEY, theme);
  }, [theme]);

  // Network listeners
  useEffect(() => {
    const onOnline = () => setIsOnline(true);
    const onOffline = () => setIsOnline(false);
    window.addEventListener('online', onOnline);
    window.addEventListener('offline', onOffline);
    return () => {
      window.removeEventListener('online', onOnline);
      window.removeEventListener('offline', onOffline);
    };
  }, []);

  const loadWorkshopData = useCallback(async () => {
    const [allNotes, allLinks] = await Promise.all([
      getAllWorkshopNotes(),
      getAllWorkshopLinks(),
    ]);
    setNotes(allNotes);
    setLinks(allLinks);
  }, []);

  const handleSync = useCallback(
    async (force = false) => {
      if (syncing) return;
      setSyncing(true);
      try {
        const res = await syncCatalogFromHost(setSyncProgress, force);
        if (res.products) setProducts(res.products);
        if (res.meta) setMeta(res.meta);
        if (res.updated) {
          showToast('Catalogue synchronisé et prêt hors ligne');
        } else {
          showToast('Catalogue déjà à jour');
        }
      } catch (err) {
        setSyncProgress(null);
        showToast(`Synchro impossible : ${(err as Error).message}`);
      } finally {
        setSyncing(false);
      }
    },
    [showToast, syncing]
  );

  // Boot: read IndexedDB instantly, then sync automatically if DB empty or online background check
  useEffect(() => {
    let cancelled = false;
    (async () => {
      await requestPersistentStorage();
      const [storedProducts, storedMeta, storedNotes, storedLinks] = await Promise.all([
        getAllProducts(),
        getCatalogMeta(),
        getAllWorkshopNotes(),
        getAllWorkshopLinks(),
      ]);
      if (cancelled) return;

      setProducts(storedProducts);
      setMeta(storedMeta);
      setNotes(storedNotes);
      setLinks(storedLinks);
      setBootLoading(false);

      // First boot with empty IndexedDB -> automatically fetch bundled pack & cache WebP thumbnails
      if (storedProducts.length === 0 && navigator.onLine) {
        setSyncing(true);
        try {
          const res = await syncCatalogFromHost(setSyncProgress, false);
          if (!cancelled) {
            if (res.products) setProducts(res.products);
            if (res.meta) setMeta(res.meta);
          }
        } catch {
          // stay gracefully empty until online or local import
        } finally {
          if (!cancelled) setSyncing(false);
        }
      }
    })();
    return () => {
      cancelled = true;
    };
  }, []);

  // Build fast lookup maps
  const productsByCode = useMemo(() => {
    const m = new Map<string, Product>();
    for (const p of products) m.set(p.model_code, p);
    return m;
  }, [products]);

  const notesByCode = useMemo(() => {
    const m = new Map<string, WorkshopNote>();
    for (const n of notes) m.set(n.model_code, n);
    return m;
  }, [notes]);

  const linksByCode = useMemo(() => {
    const m = new Map<string, WorkshopLink[]>();
    for (const l of links) {
      const listA = m.get(l.source_code) ?? [];
      listA.push(l);
      m.set(l.source_code, listA);

      if (l.target_code !== l.source_code) {
        const listB = m.get(l.target_code) ?? [];
        listB.push(l);
        m.set(l.target_code, listB);
      }
    }
    return m;
  }, [links]);

  const engine = useMemo(() => new CatalogSearchEngine(products), [products]);
  const facets = useMemo(() => engine.getFacets(products), [engine, products]);

  const { results, searchMs } = useMemo(() => {
    const t0 = performance.now();
    const res = engine.search(query, filters, notesByCode, linksByCode);
    const dt = performance.now() - t0;
    return { results: res, searchMs: dt };
  }, [engine, query, filters, notesByCode, linksByCode]);

  const activeFilterCount = useMemo(() => {
    let count = 0;
    if (filters.category) count++;
    if (filters.brand) count++;
    if (filters.statusMode !== 'active') count++;
    if (filters.onlyFavorites) count++;
    if (filters.onlyWithWorkshop) count++;
    if (filters.onlyNew) count++;
    if (filters.onlyPriceChanged) count++;
    if (filters.priceMin) count++;
    if (filters.priceMax) count++;
    if (filters.wheelSize) count++;
    if (filters.transmission) count++;
    if (filters.brakeType) count++;
    if (filters.assistance) count++;
    if (filters.sortBy !== 'relevance') count++;
    return count;
  }, [filters]);

  const selectedProduct = selectedCode ? productsByCode.get(selectedCode) ?? null : null;

  const handleSaveNote = useCallback(async (note: WorkshopNote) => {
    await saveWorkshopNote(note);
    setNotes(await getAllWorkshopNotes());
  }, []);

  const handleAddLink = useCallback(
    async (targetCode: string, relation: string) => {
      if (!selectedCode) return;
      await addWorkshopLink(selectedCode, targetCode, relation);
      setLinks(await getAllWorkshopLinks());
    },
    [selectedCode]
  );

  const handleDeleteLink = useCallback(async (linkId: string) => {
    await deleteWorkshopLink(linkId);
    setLinks(await getAllWorkshopLinks());
  }, []);

  const handleImportLocalCatalog = useCallback(
    async (file: File) => {
      try {
        const res = await importLocalCatalogFile(file);
        setProducts(res.products);
        setMeta(res.meta);
        showToast(`Catalogue local importé : ${res.products.length} produits`);
      } catch (err) {
        showToast(`Import échoué : ${(err as Error).message}`);
      }
    },
    [showToast]
  );

  const handleSelectProduct = (code: string, matchedArt?: string) => {
    setSelectedCode(code);
    setMatchedArticleCode(matchedArt);
  };

  return (
    <div className={`app-shell ${selectedProduct ? 'detail-open' : ''}`}>
      <HeaderBar
        totalResults={results.length}
        totalCatalog={products.length}
        searchMs={searchMs}
        isOnline={isOnline}
        theme={theme}
        meta={meta}
        syncing={syncing}
        onToggleTheme={() => setTheme((t) => (t === 'dark' ? 'light' : 'dark'))}
        onOpenSettings={() => setSettingsOpen(true)}
      />

      <div className="workspace">
        {/* Left / Main Catalog Pane */}
        <section className="catalog-pane">
          {/* Quick Category & Diff Ribbon */}
          <div className="quick-ribbon" role="toolbar" aria-label="Filtres rapides">
            <button
              type="button"
              className={`ribbon-pill ${filters.category === '' ? 'active' : ''}`}
              onClick={() => setFilters((f) => ({ ...f, category: '' }))}
            >
              Tous
            </button>
            {facets.categories.map((cat) => (
              <button
                key={cat}
                type="button"
                className={`ribbon-pill ${filters.category === cat ? 'active' : ''}`}
                onClick={() =>
                  setFilters((f) => ({ ...f, category: f.category === cat ? '' : cat }))
                }
              >
                {cat}
              </button>
            ))}

            <span className="ribbon-sep" />

            <button
              type="button"
              className={`ribbon-pill accent-new ${filters.onlyNew ? 'active' : ''}`}
              onClick={() => setFilters((f) => ({ ...f, onlyNew: !f.onlyNew }))}
            >
              <Sparkles size={12} /> Nouveaux
            </button>
            <button
              type="button"
              className={`ribbon-pill accent-price ${filters.onlyPriceChanged ? 'active' : ''}`}
              onClick={() =>
                setFilters((f) => ({ ...f, onlyPriceChanged: !f.onlyPriceChanged }))
              }
            >
              <TrendingDown size={12} /> Prix Δ
            </button>
            <button
              type="button"
              className={`ribbon-pill ${filters.statusMode !== 'active' ? 'active' : ''}`}
              onClick={() =>
                setFilters((f) => ({
                  ...f,
                  statusMode: f.statusMode === 'active' ? 'all' : 'active',
                }))
              }
            >
              <Archive size={12} /> + SAV Archivés
            </button>
          </div>

          {/* Product Results */}
          <main className="catalog-scroll">
            {bootLoading ? (
              <div className="empty-state">
                <p className="empty-title">Chargement de la base locale…</p>
              </div>
            ) : (
              <ProductList
                items={results}
                selectedCode={selectedCode}
                notesByCode={notesByCode}
                linksByCode={linksByCode}
                onSelect={handleSelectProduct}
              />
            )}
          </main>

          {/* One-handed thumb-reachable Bottom Search & Action Bar */}
          <BottomBar
            query={query}
            onQueryChange={setQuery}
            activeFilterCount={activeFilterCount}
            onlyFavorites={filters.onlyFavorites}
            onlyWithWorkshop={filters.onlyWithWorkshop}
            onToggleFavorites={() =>
              setFilters((f) => ({ ...f, onlyFavorites: !f.onlyFavorites }))
            }
            onToggleWorkshop={() =>
              setFilters((f) => ({ ...f, onlyWithWorkshop: !f.onlyWithWorkshop }))
            }
            onOpenFilters={() => setFilterOpen(true)}
          />
        </section>

        {/* Right / Fullscreen Detail Pane */}
        <section className="detail-pane">
          {selectedProduct ? (
            <ProductDetail
              product={selectedProduct}
              matchedArticleCode={matchedArticleCode}
              allProducts={products}
              productsByCode={productsByCode}
              note={notesByCode.get(selectedProduct.model_code)}
              manualLinks={linksByCode.get(selectedProduct.model_code) ?? []}
              isOnline={isOnline}
              onBack={() => setSelectedCode(null)}
              onSaveNote={handleSaveNote}
              onAddLink={handleAddLink}
              onDeleteLink={handleDeleteLink}
              onOpenProduct={(code) => handleSelectProduct(code, undefined)}
              onToast={showToast}
            />
          ) : (
            <div className="detail-placeholder">
              <div className="placeholder-card">
                <h2>D4-ML — Catalogue Cycle Hors Ligne</h2>
                <p>
                  Sélectionnez un produit dans la liste ou tapez directement un{' '}
                  <strong>nom</strong>, un <strong>code modèle (8 chiffres)</strong>, un{' '}
                  <strong>code article (7 chiffres)</strong> ou une spec (<code>29&quot;</code>,{' '}
                  <code>B05S</code>, <code>11v</code>, <code>Brose</code>…).
                </p>
                <div className="placeholder-tips">
                  <span>1 clic pour copier les codes articles 7 chiffres</span>
                  <span>Notes & liens bidirectionnels vélo ↔ pièces 100 % locaux</span>
                  <span>Mode hors ligne complet (IndexedDB + vignettes WebP)</span>
                </div>
              </div>
            </div>
          )}
        </section>
      </div>

      {/* Drawers / Modals */}
      <FilterDrawer
        open={filterOpen}
        filters={filters}
        facets={facets}
        resultCount={results.length}
        onChange={setFilters}
        onClose={() => setFilterOpen(false)}
      />

      <SettingsSyncModal
        open={settingsOpen}
        meta={meta}
        productsByCode={productsByCode}
        notesCount={notes.length}
        linksCount={links.length}
        isOnline={isOnline}
        theme={theme}
        syncing={syncing}
        syncProgress={syncProgress}
        onToggleTheme={() => setTheme((t) => (t === 'dark' ? 'light' : 'dark'))}
        onTriggerSync={handleSync}
        onImportLocalCatalog={handleImportLocalCatalog}
        onWorkshopReload={loadWorkshopData}
        onToast={showToast}
        onClose={() => setSettingsOpen(false)}
      />

      {toast && (
        <div className="toast" role="status" aria-live="polite">
          {toast}
        </div>
      )}
    </div>
  );
}
export default App;
