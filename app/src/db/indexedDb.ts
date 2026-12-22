import type {
  CatalogMeta,
  Product,
  WorkshopBackupPayload,
  WorkshopLink,
  WorkshopNote,
} from '../types/catalog';

const DB_NAME = 'd4ml_offline_catalog';
const DB_VERSION = 1;

const STORE_PRODUCTS = 'products';
const STORE_META = 'meta';
const STORE_NOTES = 'workshop_notes';
const STORE_LINKS = 'workshop_links';

let dbPromise: Promise<IDBDatabase> | null = null;

function openDb(): Promise<IDBDatabase> {
  if (dbPromise) return dbPromise;
  dbPromise = new Promise((resolve, reject) => {
    const req = indexedDB.open(DB_NAME, DB_VERSION);
    req.onupgradeneeded = () => {
      const db = req.result;
      if (!db.objectStoreNames.contains(STORE_PRODUCTS)) {
        db.createObjectStore(STORE_PRODUCTS, { keyPath: 'model_code' });
      }
      if (!db.objectStoreNames.contains(STORE_META)) {
        db.createObjectStore(STORE_META, { keyPath: 'key' });
      }
      if (!db.objectStoreNames.contains(STORE_NOTES)) {
        db.createObjectStore(STORE_NOTES, { keyPath: 'model_code' });
      }
      if (!db.objectStoreNames.contains(STORE_LINKS)) {
        db.createObjectStore(STORE_LINKS, { keyPath: 'id' });
      }
    };
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
  return dbPromise;
}

function txDone(tx: IDBTransaction): Promise<void> {
  return new Promise((resolve, reject) => {
    tx.oncomplete = () => resolve();
    tx.onerror = () => reject(tx.error);
    tx.onabort = () => reject(tx.error);
  });
}

function reqPromise<T>(req: IDBRequest<T>): Promise<T> {
  return new Promise((resolve, reject) => {
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
}

export async function requestPersistentStorage(): Promise<boolean> {
  try {
    if (navigator.storage && navigator.storage.persist) {
      return await navigator.storage.persist();
    }
  } catch {
    // ignore
  }
  return false;
}

export async function getStorageEstimate(): Promise<{
  usedBytes: number;
  quotaBytes: number;
  persisted: boolean;
}> {
  let usedBytes = 0;
  let quotaBytes = 0;
  let persisted = false;
  try {
    if (navigator.storage?.estimate) {
      const est = await navigator.storage.estimate();
      usedBytes = est.usage ?? 0;
      quotaBytes = est.quota ?? 0;
    }
    if (navigator.storage?.persisted) {
      persisted = await navigator.storage.persisted();
    }
  } catch {
    // ignore
  }
  return { usedBytes, quotaBytes, persisted };
}

export async function getAllProducts(): Promise<Product[]> {
  const db = await openDb();
  const tx = db.transaction(STORE_PRODUCTS, 'readonly');
  return reqPromise(tx.objectStore(STORE_PRODUCTS).getAll());
}

export async function replaceCatalogProducts(
  products: Product[],
  meta: CatalogMeta
): Promise<void> {
  const db = await openDb();
  const tx = db.transaction([STORE_PRODUCTS, STORE_META], 'readwrite');
  const prodStore = tx.objectStore(STORE_PRODUCTS);
  prodStore.clear();
  for (const p of products) {
    prodStore.put(p);
  }
  tx.objectStore(STORE_META).put(meta);
  await txDone(tx);
}

export async function getCatalogMeta(): Promise<CatalogMeta | null> {
  const db = await openDb();
  const tx = db.transaction(STORE_META, 'readonly');
  const res = await reqPromise(tx.objectStore(STORE_META).get('current'));
  return res ?? null;
}

export async function getAllWorkshopNotes(): Promise<WorkshopNote[]> {
  const db = await openDb();
  const tx = db.transaction(STORE_NOTES, 'readonly');
  return reqPromise(tx.objectStore(STORE_NOTES).getAll());
}

export async function saveWorkshopNote(note: WorkshopNote): Promise<void> {
  const db = await openDb();
  const tx = db.transaction(STORE_NOTES, 'readwrite');
  const cleanNote = note.note.trim();
  const cleanTags = note.tags.map((t) => t.trim()).filter(Boolean);
  if (!cleanNote && cleanTags.length === 0 && !note.favorite) {
    tx.objectStore(STORE_NOTES).delete(note.model_code);
  } else {
    tx.objectStore(STORE_NOTES).put({
      ...note,
      note: cleanNote,
      tags: cleanTags,
      updated_at: new Date().toISOString(),
    });
  }
  await txDone(tx);
}

export async function getAllWorkshopLinks(): Promise<WorkshopLink[]> {
  const db = await openDb();
  const tx = db.transaction(STORE_LINKS, 'readonly');
  return reqPromise(tx.objectStore(STORE_LINKS).getAll());
}

export function makeCanonicalLinkId(codeA: string, codeB: string): string {
  return [codeA.trim(), codeB.trim()].sort().join('::');
}

export async function addWorkshopLink(
  sourceCode: string,
  targetCode: string,
  relation: string
): Promise<WorkshopLink> {
  const a = sourceCode.trim();
  const b = targetCode.trim();
  const link: WorkshopLink = {
    id: makeCanonicalLinkId(a, b),
    source_code: a,
    target_code: b,
    relation: relation.trim() || 'Pièce compatible',
    created_at: new Date().toISOString(),
  };
  const db = await openDb();
  const tx = db.transaction(STORE_LINKS, 'readwrite');
  tx.objectStore(STORE_LINKS).put(link);
  await txDone(tx);
  return link;
}

export async function deleteWorkshopLink(linkId: string): Promise<void> {
  const db = await openDb();
  const tx = db.transaction(STORE_LINKS, 'readwrite');
  tx.objectStore(STORE_LINKS).delete(linkId);
  await txDone(tx);
}

export async function exportWorkshopBackup(): Promise<WorkshopBackupPayload> {
  const [notes, links] = await Promise.all([
    getAllWorkshopNotes(),
    getAllWorkshopLinks(),
  ]);
  return {
    app: 'D4-ML',
    schema_version: 1,
    exported_at: new Date().toISOString(),
    notes,
    links,
  };
}

export async function importWorkshopBackup(
  payload: WorkshopBackupPayload,
  mode: 'merge' | 'replace' = 'merge'
): Promise<{ notesCount: number; linksCount: number }> {
  const db = await openDb();
  const tx = db.transaction([STORE_NOTES, STORE_LINKS], 'readwrite');
  const noteStore = tx.objectStore(STORE_NOTES);
  const linkStore = tx.objectStore(STORE_LINKS);

  if (mode === 'replace') {
    noteStore.clear();
    linkStore.clear();
  }

  let notesCount = 0;
  for (const n of payload.notes ?? []) {
    if (!n.model_code) continue;
    noteStore.put({
      model_code: String(n.model_code).trim(),
      note: String(n.note ?? ''),
      tags: Array.isArray(n.tags) ? n.tags.map(String) : [],
      favorite: Boolean(n.favorite),
      updated_at: n.updated_at || new Date().toISOString(),
    });
    notesCount++;
  }

  let linksCount = 0;
  for (const l of payload.links ?? []) {
    if (!l.source_code || !l.target_code) continue;
    const id = makeCanonicalLinkId(l.source_code, l.target_code);
    linkStore.put({
      id,
      source_code: String(l.source_code).trim(),
      target_code: String(l.target_code).trim(),
      relation: String(l.relation || 'Pièce compatible'),
      created_at: l.created_at || new Date().toISOString(),
    });
    linksCount++;
  }

  await txDone(tx);
  return { notesCount, linksCount };
}

function escapeCsv(val: string): string {
  const s = val.replace(/\r?\n/g, ' ');
  if (s.includes(';') || s.includes('"')) {
    return `"${s.replace(/"/g, '""')}"`;
  }
  return s;
}

export async function exportWorkshopCsv(productsByCode: Map<string, Product>): Promise<string> {
  const [notes, links] = await Promise.all([
    getAllWorkshopNotes(),
    getAllWorkshopLinks(),
  ]);
  const lines = [
    'type;model_code;product_name;favorite;tags;note_or_relation;target_model_code;target_name;updated_at',
  ];
  for (const n of notes) {
    const p = productsByCode.get(n.model_code);
    lines.push(
      [
        'note',
        n.model_code,
        escapeCsv(p?.name ?? ''),
        n.favorite ? 'oui' : 'non',
        escapeCsv(n.tags.join(', ')),
        escapeCsv(n.note),
        '',
        '',
        n.updated_at,
      ].join(';')
    );
  }
  for (const l of links) {
    const p1 = productsByCode.get(l.source_code);
    const p2 = productsByCode.get(l.target_code);
    lines.push(
      [
        'link',
        l.source_code,
        escapeCsv(p1?.name ?? ''),
        '',
        '',
        escapeCsv(l.relation),
        l.target_code,
        escapeCsv(p2?.name ?? ''),
        l.created_at,
      ].join(';')
    );
  }
  return '\uFEFF' + lines.join('\n');
}

export async function importWorkshopCsv(
  csvText: string
): Promise<{ notesCount: number; linksCount: number }> {
  const cleaned = csvText.replace(/^\uFEFF/, '');
  const lines = cleaned.split(/\r?\n/).filter((l) => l.trim().length > 0);
  if (lines.length < 2) return { notesCount: 0, linksCount: 0 };

  const delimiter = lines[0].includes(';') ? ';' : ',';
  const parseLine = (line: string): string[] => {
    const cols: string[] = [];
    let cur = '';
    let inQuotes = false;
    for (let i = 0; i < line.length; i++) {
      const ch = line[i];
      if (ch === '"') {
        if (inQuotes && line[i + 1] === '"') {
          cur += '"';
          i++;
        } else {
          inQuotes = !inQuotes;
        }
      } else if (ch === delimiter && !inQuotes) {
        cols.push(cur);
        cur = '';
      } else {
        cur += ch;
      }
    }
    cols.push(cur);
    return cols;
  };

  const notes: WorkshopNote[] = [];
  const links: WorkshopLink[] = [];

  for (let i = 1; i < lines.length; i++) {
    const cols = parseLine(lines[i]);
    const type = (cols[0] ?? '').trim().toLowerCase();
    const modelCode = (cols[1] ?? '').trim();
    if (!modelCode) continue;
    if (type === 'note') {
      notes.push({
        model_code: modelCode,
        favorite: ['oui', 'true', '1', 'yes'].includes((cols[3] ?? '').trim().toLowerCase()),
        tags: (cols[4] ?? '')
          .split(',')
          .map((t) => t.trim())
          .filter(Boolean),
        note: (cols[5] ?? '').trim(),
        updated_at: (cols[8] ?? '').trim() || new Date().toISOString(),
      });
    } else if (type === 'link') {
      const targetCode = (cols[6] ?? '').trim();
      if (targetCode) {
        links.push({
          id: makeCanonicalLinkId(modelCode, targetCode),
          source_code: modelCode,
          target_code: targetCode,
          relation: (cols[5] ?? '').trim() || 'Pièce compatible',
          created_at: (cols[8] ?? '').trim() || new Date().toISOString(),
        });
      }
    }
  }

  return importWorkshopBackup(
    {
      app: 'D4-ML',
      schema_version: 1,
      exported_at: new Date().toISOString(),
      notes,
      links,
    },
    'merge'
  );
}
