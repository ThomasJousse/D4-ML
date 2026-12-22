import { useEffect, useRef, useState } from 'react';
import {
  CheckCircle2,
  Database,
  Download,
  FileSpreadsheet,
  FolderUp,
  HardDrive,
  Moon,
  RefreshCw,
  Sun,
  Upload,
  X,
} from 'lucide-react';
import type { CatalogMeta, Product } from '../types/catalog';
import {
  exportWorkshopBackup,
  exportWorkshopCsv,
  getStorageEstimate,
  importWorkshopBackup,
  importWorkshopCsv,
} from '../db/indexedDb';
import type { SyncProgress } from '../db/sync';

interface SettingsSyncModalProps {
  open: boolean;
  meta: CatalogMeta | null;
  productsByCode: Map<string, Product>;
  notesCount: number;
  linksCount: number;
  isOnline: boolean;
  theme: 'dark' | 'light';
  syncing: boolean;
  syncProgress: SyncProgress | null;
  onToggleTheme: () => void;
  onTriggerSync: (force?: boolean) => Promise<void>;
  onImportLocalCatalog: (file: File) => Promise<void>;
  onWorkshopReload: () => Promise<void>;
  onToast: (msg: string) => void;
  onClose: () => void;
}

function downloadBlob(filename: string, content: string, mime: string) {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
}

export function SettingsSyncModal({
  open,
  meta,
  productsByCode,
  notesCount,
  linksCount,
  isOnline,
  theme,
  syncing,
  syncProgress,
  onToggleTheme,
  onTriggerSync,
  onImportLocalCatalog,
  onWorkshopReload,
  onToast,
  onClose,
}: SettingsSyncModalProps) {
  const [storage, setStorage] = useState({ usedBytes: 0, quotaBytes: 0, persisted: false });
  const catalogFileRef = useRef<HTMLInputElement>(null);
  const workshopFileRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (open) {
      void getStorageEstimate().then(setStorage);
    }
  }, [open, meta]);

  if (!open) return null;

  const handleExportJson = async () => {
    const backup = await exportWorkshopBackup();
    const date = new Date().toISOString().slice(0, 10);
    downloadBlob(
      `d4ml-carnet-atelier-${date}.json`,
      JSON.stringify(backup, null, 2),
      'application/json'
    );
    onToast('Carnet atelier exporté en JSON');
  };

  const handleExportCsv = async () => {
    const csv = await exportWorkshopCsv(productsByCode);
    const date = new Date().toISOString().slice(0, 10);
    downloadBlob(`d4ml-carnet-atelier-${date}.csv`, csv, 'text/csv;charset=utf-8');
    onToast('Carnet atelier exporté en CSV (Excel)');
  };

  const handleWorkshopImport = async (file: File) => {
    try {
      const text = await file.text();
      if (file.name.toLowerCase().endsWith('.csv')) {
        const res = await importWorkshopCsv(text);
        await onWorkshopReload();
        onToast(`Import CSV : ${res.notesCount} note(s) & ${res.linksCount} lien(s) fusionnés`);
      } else {
        const payload = JSON.parse(text);
        const res = await importWorkshopBackup(payload, 'merge');
        await onWorkshopReload();
        onToast(`Import JSON : ${res.notesCount} note(s) & ${res.linksCount} lien(s) fusionnés`);
      }
    } catch (err) {
      onToast(`Erreur import carnet : ${(err as Error).message}`);
    }
  };

  const usedMb = (storage.usedBytes / (1024 * 1024)).toFixed(1);
  const quotaGb = storage.quotaBytes > 0 ? (storage.quotaBytes / (1024 * 1024 * 1024)).toFixed(1) : '?';

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="sheet-modal" onClick={(e) => e.stopPropagation()}>
        <div className="sheet-header">
          <h2>Synchronisation & Carnet Atelier</h2>
          <button type="button" className="icon-btn" onClick={onClose} aria-label="Fermer">
            <X size={20} />
          </button>
        </div>

        <div className="sheet-body settings-body">
          {/* Catalog Sync Card */}
          <div className="settings-card">
            <div className="settings-card-title">
              <Database size={16} />
              <span>Catalogue hors ligne</span>
            </div>
            <div className="stats-mini-grid">
              <div>
                <span className="muted-tiny">Produits</span>
                <strong>{meta?.total_products ?? productsByCode.size}</strong>
              </div>
              <div>
                <span className="muted-tiny">Vignettes WebP</span>
                <strong>
                  {meta ? `${meta.thumbs_cached}/${meta.thumbs_total}` : '—'}
                </strong>
              </div>
              <div>
                <span className="muted-tiny">Dernière synchro</span>
                <strong>
                  {meta?.synced_at
                    ? new Date(meta.synced_at).toLocaleDateString('fr-FR', {
                        day: '2-digit',
                        month: '2-digit',
                        hour: '2-digit',
                        minute: '2-digit',
                      })
                    : 'Jamais'}
                </strong>
              </div>
            </div>

            {meta?.stats && (
              <div className="diff-summary-bar">
                <span>Actifs : {meta.stats.total_active}</span>
                <span>Archivés SAV : {meta.stats.total_archived}</span>
                <span>Nouveaux : {meta.stats.new_products}</span>
                <span>Prix Δ : {meta.stats.price_drops + meta.stats.price_increases}</span>
              </div>
            )}

            {syncProgress && (
              <div className="sync-progress-box">
                <div className="sync-msg">{syncProgress.message}</div>
                {syncProgress.total && syncProgress.total > 0 && (
                  <div className="progress-track">
                    <div
                      className="progress-fill"
                      style={{
                        width: `${Math.min(
                          100,
                          Math.round(((syncProgress.current ?? 0) / syncProgress.total) * 100)
                        )}%`,
                      }}
                    />
                  </div>
                )}
              </div>
            )}

            <div className="btn-row">
              <button
                type="button"
                className="primary-btn"
                disabled={syncing || !isOnline}
                onClick={() => void onTriggerSync(false)}
              >
                <RefreshCw size={15} className={syncing ? 'spin' : ''} />
                {syncing ? 'Synchronisation…' : 'Mettre à jour (Wi-Fi)'}
              </button>
              <button
                type="button"
                className="secondary-btn"
                disabled={syncing || !isOnline}
                onClick={() => void onTriggerSync(true)}
                title="Forcer le re-téléchargement complet du catalogue et des vignettes"
              >
                Forcer sync
              </button>
            </div>

            <div className="local-import-row">
              <input
                ref={catalogFileRef}
                type="file"
                accept=".json"
                hidden
                onChange={(e) => {
                  const f = e.target.files?.[0];
                  if (f) void onImportLocalCatalog(f);
                  e.target.value = '';
                }}
              />
              <button
                type="button"
                className="ghost-btn full-width"
                onClick={() => catalogFileRef.current?.click()}
              >
                <FolderUp size={15} />
                Importer un fichier catalog.json en local (mode 100% privé)
              </button>
            </div>
          </div>

          {/* Workshop Backup Card */}
          <div className="settings-card">
            <div className="settings-card-title">
              <CheckCircle2 size={16} />
              <span>Carnet Atelier Personnel (jamais publié)</span>
            </div>
            <p className="muted-sm">
              <strong>{notesCount}</strong> fiche(s) annotée(s)/favorite(s) et{' '}
              <strong>{linksCount}</strong> lien(s) bidirectionnel(s) stockés localement. Exportez
              pour sauvegarder ou transférer entre votre PC et votre Android.
            </p>
            <div className="btn-row">
              <button type="button" className="secondary-btn" onClick={() => void handleExportJson()}>
                <Download size={14} /> Export JSON
              </button>
              <button type="button" className="secondary-btn" onClick={() => void handleExportCsv()}>
                <FileSpreadsheet size={14} /> Export CSV
              </button>
              <input
                ref={workshopFileRef}
                type="file"
                accept=".json,.csv"
                hidden
                onChange={(e) => {
                  const f = e.target.files?.[0];
                  if (f) void handleWorkshopImport(f);
                  e.target.value = '';
                }}
              />
              <button
                type="button"
                className="secondary-btn"
                onClick={() => workshopFileRef.current?.click()}
              >
                <Upload size={14} /> Importer JSON/CSV
              </button>
            </div>
          </div>

          {/* Storage & Appearance */}
          <div className="settings-card">
            <div className="settings-card-title">
              <HardDrive size={16} />
              <span>Stockage & Affichage</span>
            </div>
            <div className="storage-line">
              <span>
                Espace utilisé : <strong>{usedMb} Mo</strong> / {quotaGb} Go
              </span>
              <span className={`persist-pill ${storage.persisted ? 'ok' : ''}`}>
                {storage.persisted ? 'Stockage persistant actif' : 'Stockage standard'}
              </span>
            </div>
            <button type="button" className="secondary-btn full-width" onClick={onToggleTheme}>
              {theme === 'dark' ? <Sun size={15} /> : <Moon size={15} />}
              {theme === 'dark'
                ? 'Passer au thème Clair (Rayon)'
                : 'Passer au thème Sombre (Atelier)'}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
