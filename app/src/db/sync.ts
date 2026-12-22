import type { CatalogManifest, CatalogMeta, Product } from '../types/catalog';
import { getCatalogMeta, replaceCatalogProducts } from './indexedDb';

const CATALOG_CACHE = 'd4ml-catalog-v1';

export interface SyncProgress {
  phase: 'checking' | 'downloading-catalog' | 'caching-thumbs' | 'saving' | 'done' | 'up-to-date';
  message: string;
  current?: number;
  total?: number;
}

export async function countCachedThumbnails(thumbPaths: string[]): Promise<number> {
  if (!('caches' in window)) return 0;
  try {
    const cache = await caches.open(CATALOG_CACHE);
    let count = 0;
    for (const rel of thumbPaths) {
      const url = new URL(`./${rel}`, window.location.href).toString();
      const match = await cache.match(url);
      if (match) count++;
    }
    return count;
  } catch {
    return 0;
  }
}

export async function syncCatalogFromHost(
  onProgress?: (p: SyncProgress) => void,
  force = false
): Promise<{
  updated: boolean;
  products: Product[] | null;
  meta: CatalogMeta | null;
}> {
  onProgress?.({ phase: 'checking', message: 'Vérification de la version du catalogue…' });

  const manifestRes = await fetch(`./catalog/manifest.json?t=${Date.now()}`, {
    cache: 'no-store',
  });
  if (!manifestRes.ok) {
    throw new Error(`Impossible de charger manifest.json (HTTP ${manifestRes.status})`);
  }
  const manifest: CatalogManifest = await manifestRes.json();
  const currentMeta = await getCatalogMeta();

  const needsDataUpdate =
    force || !currentMeta || currentMeta.catalog_sha256 !== manifest.catalog_sha256;

  let products: Product[] | null = null;
  if (needsDataUpdate) {
    onProgress?.({
      phase: 'downloading-catalog',
      message: `Téléchargement du catalogue (${Math.round(manifest.catalog_size_bytes / 1024)} Ko)…`,
    });
    const catRes = await fetch(`./catalog/catalog.json?v=${encodeURIComponent(manifest.version)}`, {
      cache: 'no-store',
    });
    if (!catRes.ok) {
      throw new Error(`Impossible de charger catalog.json (HTTP ${catRes.status})`);
    }
    const payload = await catRes.json();
    products = Array.isArray(payload.products) ? payload.products : [];
  }

  // Incrementally cache all WebP thumbnails into Cache Storage so 100% work offline
  let cachedCount = 0;
  const thumbs = manifest.thumbs ?? [];
  if ('caches' in window && thumbs.length > 0) {
    const cache = await caches.open(CATALOG_CACHE);
    const missing: string[] = [];
    for (const rel of thumbs) {
      const url = new URL(`./${rel}`, window.location.href).toString();
      const existing = await cache.match(url);
      if (existing && !force) {
        cachedCount++;
      } else {
        missing.push(rel);
      }
    }

    if (missing.length > 0) {
      const batchSize = 8;
      let done = 0;
      for (let i = 0; i < missing.length; i += batchSize) {
        const batch = missing.slice(i, i + batchSize);
        await Promise.all(
          batch.map(async (rel) => {
            try {
              const url = new URL(`./${rel}`, window.location.href).toString();
              const res = await fetch(url);
              if (res.ok) {
                await cache.put(url, res.clone());
                cachedCount++;
              }
            } catch {
              // skip individual failure
            } finally {
              done++;
              onProgress?.({
                phase: 'caching-thumbs',
                message: `Mise en cache hors ligne des vignettes (${cachedCount}/${thumbs.length})…`,
                current: done,
                total: missing.length,
              });
            }
          })
        );
      }
    }
  }

  if (!needsDataUpdate && currentMeta && currentMeta.thumbs_cached === cachedCount) {
    onProgress?.({ phase: 'up-to-date', message: 'Catalogue déjà à jour et prêt hors ligne.' });
    return { updated: false, products: null, meta: currentMeta };
  }

  const newMeta: CatalogMeta = {
    key: 'current',
    version: manifest.version,
    catalog_sha256: manifest.catalog_sha256,
    synced_at: new Date().toISOString(),
    total_products: products ? products.length : (currentMeta?.total_products ?? manifest.stats.total_products),
    thumbs_cached: cachedCount,
    thumbs_total: thumbs.length,
    source: 'remote',
    stats: manifest.stats,
  };

  if (products) {
    onProgress?.({ phase: 'saving', message: 'Enregistrement dans IndexedDB…' });
    await replaceCatalogProducts(products, newMeta);
  }

  onProgress?.({
    phase: 'done',
    message: `Synchronisé : ${newMeta.total_products} produits & ${cachedCount} vignettes WebP hors ligne.`,
  });

  return { updated: true, products, meta: newMeta };
}

export async function importLocalCatalogFile(file: File): Promise<{
  products: Product[];
  meta: CatalogMeta;
}> {
  const text = await file.text();
  const parsed = JSON.parse(text);
  const products: Product[] = Array.isArray(parsed)
    ? parsed
    : Array.isArray(parsed.products)
      ? parsed.products
      : [];

  if (products.length === 0) {
    throw new Error('Aucun produit trouvé dans ce fichier JSON.');
  }

  const now = new Date().toISOString();
  const meta: CatalogMeta = {
    key: 'current',
    version: parsed.version || now,
    catalog_sha256: `local-${file.name}-${file.size}-${Date.now()}`,
    synced_at: now,
    total_products: products.length,
    thumbs_cached: 0,
    thumbs_total: products.length,
    source: 'local-import',
  };

  await replaceCatalogProducts(products, meta);
  return { products, meta };
}
