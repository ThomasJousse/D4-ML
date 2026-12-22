# D4-ML — Catalogue Cycle Portable Hors Ligne

Application PWA hors ligne + pipeline d'ingestion Python conçus pour un vendeur / technicien cycle Decathlon.
Pensée pour une utilisation **ultra rapide à une main sur Android** en rayon/atelier (et en double-volet sur PC Windows).

---

## Fonctionnalités clés

- **100 % Hors ligne (PWA Android + PC)** : stockage persistant dans `IndexedDB` + mise en cache des vignettes WebP dans `Cache Storage` via Service Worker.
- **Recherche instantanée (< 15 ms)** : recherche tolérante aux fautes par **nom**, **marque**, **code modèle (8 chiffres)**, **code article (7 chiffres)**, **EAN-13**, **caractéristiques techniques** (`29"`, `B05S`, `11v`, `Brose`, `40-622`…) et **notes personnelles**.
- **Tableau des variantes & codes articles 7 chiffres** : copie en **1 clic** (avec mise en surbrillance de la variante si recherchée par code article ou EAN).
- **Fiche technique exhaustive** : repères rapides + sections techniques complètes + liens directs en ligne vers `decathlon.fr` et le SAV `support.decathlon.fr`.
- **Carnet Atelier personnel (100 % local, jamais publié)** :
  - Notes libres par produit (couples de serrage, pannes fréquentes, astuces montage).
  - Favoris & tags personnalisés.
  - **Liens bidirectionnels Vélo ↔ Pièces compatibles** (compatibilités automatiques + ajouts manuels visibles dans les deux sens).
  - Sauvegarde & transfert PC ↔ Android en **JSON** ou **CSV (Excel)**.
- **Cycle de vie & Diff catalogue** :
  - Exclusion automatique des vendeurs tiers Marketplace (catalogue Decathlon uniquement).
  - **Archivage « Fin de série / SAV »** automatique des modèles disparus entre deux exports (masqués par défaut, réaffichables en 1 clic).
  - Badges **Nouveautés** et **Variations de prix (Δ)** entre deux mises à jour.
- **Ergonomie terrain** : barre de recherche en bas d'écran (pouce), mode **Sombre (Atelier)** / **Clair (Rayon)**, blocage indexation moteurs de recherche (`robots.txt` + `noindex`).

---

## Structure du projet

```text
D4-ML/
├── pipeline/                  # Pipeline Python 3.13 d'ingestion & publication
│   ├── ingest.py              # CLI principale (CSV / XLSX / JSON / NDJSON / XML -> pack PWA)
│   ├── parsers.py             # Parseurs multi-formats + filtre Decathlon-only + compatibilités auto
│   ├── diff_engine.py         # Nouveautés, variations de prix, archivage Fin de série
│   ├── media.py               # Compression vignettes WebP (320px) + fallback propre
│   ├── seed_demo.py           # Jeu de données réaliste Cycle (50 produits)
│   ├── mapping.example.json   # Mapping de colonnes personnalisable
│   └── publish_gh_pages.ps1   # Script Windows de build & déploiement GitHub Pages
├── data/
│   ├── source/                # Déposez ici vos exports autorisés (.csv, .xlsx, .json, .xml)
│   ├── history/               # Snapshots historiques locaux (pour le diff)
│   ├── demo_cycle_catalog.json
│   └── sample_import_template.csv
└── app/                       # PWA React + TypeScript + Vite
    ├── public/catalog/        # Pack généré (manifest.json, catalog.json, thumbs/*.webp)
    └── src/
```

---

## Démarrage rapide (Windows PowerShell)

### 1. Importer un fichier catalogue (CSV, Excel `.xlsx`, JSON ou XML)

```powershell
# Exemple avec le jeu de données Cycle inclus :
python pipeline\ingest.py --input data\demo_cycle_catalog.json

# Exemple avec votre propre export CSV / Excel (.xlsx) / XML :
python pipeline\ingest.py --input data\source\export_cycle.xlsx --mapping pipeline\mapping.example.json --images-dir C:\PhotosCycle
```

> Les colonnes personnalisées préfixées par `spec_` (ex: `spec_taille_roue`, `spec_transmission`, `spec_freinage`) sont automatiquement extraites dans les repères rapides et les filtres de l'application.
> Les produits appartenant à des vendeurs tiers Marketplace sont automatiquement exclus (sauf si `--include-marketplace` est passé).

### 2. Tester en local sur PC

```powershell
cd app
cmd /c npm run dev
```

Ouvrez ensuite l'URL affichée (`http://localhost:5173`).

### 3. Publier sur GitHub Pages (HTTPS pour installation PWA sur Android)

**Option A — Script PowerShell local (recommandé pour ne pas alourdir l'historique Git avec les vignettes WebP) :**

```powershell
.\pipeline\publish_gh_pages.ps1 -InputFile .\data\source\mon_export.xlsx -DeployBranch
```

Dans les réglages GitHub du dépôt (`Settings → Pages`), sélectionnez la branche `gh-pages` (`/(root)`).

**Option B — GitHub Actions (optionnel) :**
Un modèle de workflow est fourni dans `pipeline/deploy-pages.workflow.example.yml` (à copier dans `.github/workflows/deploy-pages.yml` si vous souhaitez un déploiement automatique sur `git push`).

### 4. Installer sur Android & synchroniser en Wi-Fi

1. Ouvrez l'URL HTTPS GitHub Pages dans **Chrome / Edge** sur votre smartphone Android.
2. Appuyez sur le menu `⋮` → **Ajouter à l'écran d'accueil / Installer l'application**.
3. Ouvrez **D4-ML**, cliquez sur l'icône **Synchronisation** (en haut à droite) → **Mettre à jour (Wi-Fi)** : la base et toutes les vignettes WebP sont stockées localement.
4. Vous pouvez passer en **mode avion** : tout le catalogue et votre carnet atelier fonctionnent instantanément sans réseau.

> **Confidentialité** : Si vous importez un export interne non public, n'utilisez pas un dépôt GitHub Pages public pour les données. Hébergez uniquement l'application (ou gardez le jeu de démo sur Pages) et utilisez le bouton **« Importer un fichier catalog.json en local (mode 100% privé) »** dans les paramètres de l'app.
