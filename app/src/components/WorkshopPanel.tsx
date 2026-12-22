import { useMemo, useState } from 'react';
import { Link2, Plus, Save, Star, Tag, Trash2, Wrench } from 'lucide-react';
import type { Product, WorkshopLink, WorkshopNote } from '../types/catalog';
import { normalizeText } from '../search/searchEngine';

interface WorkshopPanelProps {
  product: Product;
  allProducts: Product[];
  productsByCode: Map<string, Product>;
  note: WorkshopNote | undefined;
  manualLinks: WorkshopLink[];
  onSaveNote: (note: WorkshopNote) => Promise<void>;
  onAddLink: (targetCode: string, relation: string) => Promise<void>;
  onDeleteLink: (linkId: string) => Promise<void>;
  onOpenProduct: (modelCode: string) => void;
  onToast: (msg: string) => void;
}

const SUGGESTED_TAGS = ['SAV fréquent', 'Best-seller', 'Attention tirage', 'Couple spécifique', 'À vérifier'];
const SUGGESTED_RELATIONS = [
  'Plaquettes frein',
  'Patte dérailleur',
  'Chambre à air',
  'Pneu compatible',
  'Chaîne / Cassette',
  'Pièce compatible',
];

export function WorkshopPanel({
  product,
  allProducts,
  productsByCode,
  note,
  manualLinks,
  onSaveNote,
  onAddLink,
  onDeleteLink,
  onOpenProduct,
  onToast,
}: WorkshopPanelProps) {
  const [draftNote, setDraftNote] = useState(note?.note ?? '');
  const [draftTags, setDraftTags] = useState<string[]>(note?.tags ?? []);
  const [newTag, setNewTag] = useState('');
  const [saving, setSaving] = useState(false);

  const [showLinkPicker, setShowLinkPicker] = useState(false);
  const [linkQuery, setLinkQuery] = useState('');
  const [relationLabel, setRelationLabel] = useState('Pièce compatible');

  const isFavorite = Boolean(note?.favorite);

  const handleSave = async (nextFavorite = isFavorite, nextTags = draftTags, nextNote = draftNote) => {
    setSaving(true);
    try {
      await onSaveNote({
        model_code: product.model_code,
        note: nextNote,
        tags: nextTags,
        favorite: nextFavorite,
        updated_at: new Date().toISOString(),
      });
      onToast('Carnet atelier enregistré en local');
    } finally {
      setSaving(false);
    }
  };

  const toggleTag = (tag: string) => {
    const exists = draftTags.includes(tag);
    const updated = exists ? draftTags.filter((t) => t !== tag) : [...draftTags, tag];
    setDraftTags(updated);
    void handleSave(isFavorite, updated, draftNote);
  };

  const addCustomTag = () => {
    const t = newTag.trim();
    if (!t || draftTags.includes(t)) return;
    const updated = [...draftTags, t];
    setDraftTags(updated);
    setNewTag('');
    void handleSave(isFavorite, updated, draftNote);
  };

  // Combine auto-extracted compatibilities + manual bidirectional workshop links
  const combinedCompatibles = useMemo(() => {
    const rows: Array<{
      targetCode: string;
      relation: string;
      source: 'auto' | 'manual';
      linkId?: string;
    }> = [];
    const seenManualTargets = new Set<string>();

    for (const l of manualLinks) {
      const otherCode = l.source_code === product.model_code ? l.target_code : l.source_code;
      seenManualTargets.add(otherCode);
      rows.push({
        targetCode: otherCode,
        relation: l.relation,
        source: 'manual',
        linkId: l.id,
      });
    }

    for (const c of product.auto_compatibles) {
      if (!seenManualTargets.has(c.target_model_code)) {
        rows.push({
          targetCode: c.target_model_code,
          relation: c.relation,
          source: 'auto',
        });
      }
    }
    return rows;
  }, [manualLinks, product.auto_compatibles, product.model_code]);

  const linkCandidates = useMemo(() => {
    if (!showLinkPicker) return [];
    const q = normalizeText(linkQuery);
    const alreadyLinked = new Set(combinedCompatibles.map((c) => c.targetCode));
    alreadyLinked.add(product.model_code);

    return allProducts
      .filter((p) => !alreadyLinked.has(p.model_code))
      .filter((p) => {
        if (!q) return true;
        const hay = normalizeText(
          `${p.name} ${p.brand} ${p.model_code} ${p.subcategory} ${p.tags.join(' ')}`
        );
        return q.split(' ').every((tok) => hay.includes(tok));
      })
      .slice(0, 8);
  }, [allProducts, combinedCompatibles, linkQuery, product.model_code, showLinkPicker]);

  return (
    <section className="detail-section workshop-section">
      <div className="section-heading">
        <div className="section-title-row">
          <Wrench size={17} />
          <h3>Carnet Atelier (100 % local)</h3>
        </div>
        <button
          type="button"
          className={`fav-toggle-btn ${isFavorite ? 'active' : ''}`}
          onClick={() => void handleSave(!isFavorite, draftTags, draftNote)}
        >
          <Star size={15} fill={isFavorite ? 'currentColor' : 'none'} />
          {isFavorite ? 'Favori' : 'Épingler'}
        </button>
      </div>

      {/* Personal note */}
      <div className="workshop-note-box">
        <textarea
          rows={3}
          className="workshop-textarea"
          placeholder="Notes atelier perso : couples de serrage, pannes fréquentes, astuces montage, équivalences…"
          value={draftNote}
          onChange={(e) => setDraftNote(e.target.value)}
        />
        <div className="workshop-note-footer">
          <span className="muted-tiny">
            {note?.updated_at
              ? `Maj : ${new Date(note.updated_at).toLocaleDateString('fr-FR')}`
              : 'Stocké uniquement sur cet appareil'}
          </span>
          <button
            type="button"
            className="primary-btn sm"
            disabled={saving}
            onClick={() => void handleSave()}
          >
            <Save size={14} />
            Enregistrer la note
          </button>
        </div>
      </div>

      {/* Personal tags */}
      <div className="workshop-tags-block">
        <div className="sub-label">
          <Tag size={13} /> Tags perso
        </div>
        <div className="chip-row">
          {Array.from(new Set([...SUGGESTED_TAGS, ...draftTags])).map((tag) => {
            const active = draftTags.includes(tag);
            return (
              <button
                key={tag}
                type="button"
                className={`chip-toggle sm ${active ? 'selected' : ''}`}
                onClick={() => toggleTag(tag)}
              >
                {tag}
              </button>
            );
          })}
        </div>
        <div className="inline-add-row">
          <input
            type="text"
            className="compact-input"
            placeholder="Ajouter un tag perso…"
            value={newTag}
            onChange={(e) => setNewTag(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter') {
                e.preventDefault();
                addCustomTag();
              }
            }}
          />
          <button type="button" className="secondary-btn sm" onClick={addCustomTag}>
            <Plus size={14} /> Ajouter
          </button>
        </div>
      </div>

      {/* Bidirectional bike <-> spare part links */}
      <div className="compat-block">
        <div className="compat-header">
          <div className="sub-label">
            <Link2 size={14} /> Pièces & Vélos compatibles ({combinedCompatibles.length})
          </div>
          <button
            type="button"
            className="secondary-btn sm"
            onClick={() => setShowLinkPicker((v) => !v)}
          >
            <Plus size={14} />
            {showLinkPicker ? 'Fermer' : 'Lier un produit'}
          </button>
        </div>

        {showLinkPicker && (
          <div className="link-picker">
            <div className="link-picker-row">
              <select
                className="compact-input"
                value={relationLabel}
                onChange={(e) => setRelationLabel(e.target.value)}
              >
                {SUGGESTED_RELATIONS.map((r) => (
                  <option key={r} value={r}>
                    {r}
                  </option>
                ))}
              </select>
              <input
                type="search"
                className="compact-input"
                placeholder="Chercher vélo ou pièce (nom, code)…"
                value={linkQuery}
                onChange={(e) => setLinkQuery(e.target.value)}
              />
            </div>

            <div className="link-candidates">
              {linkCandidates.length === 0 ? (
                <div className="muted-tiny">Aucun produit correspondant.</div>
              ) : (
                linkCandidates.map((cand) => (
                  <button
                    key={cand.model_code}
                    type="button"
                    className="link-candidate-btn"
                    onClick={async () => {
                      await onAddLink(cand.model_code, relationLabel);
                      setLinkQuery('');
                      setShowLinkPicker(false);
                      onToast(`Lien bidirectionnel ajouté avec ${cand.model_code}`);
                    }}
                  >
                    <div>
                      <div className="cand-name">{cand.name}</div>
                      <div className="muted-tiny">
                        {cand.brand} · MOD {cand.model_code} · {cand.price.toFixed(2)} €
                      </div>
                    </div>
                    <Plus size={16} />
                  </button>
                ))
              )}
            </div>
          </div>
        )}

        {combinedCompatibles.length === 0 ? (
          <p className="muted-tiny">
            Aucune compatibilité enregistrée. Cliquez sur « Lier un produit » pour créer un lien
            bidirectionnel vélo ↔ pièce.
          </p>
        ) : (
          <div className="compat-list">
            {combinedCompatibles.map((item) => {
              const target = productsByCode.get(item.targetCode);
              return (
                <div key={`${item.source}-${item.targetCode}`} className="compat-row">
                  <button
                    type="button"
                    className="compat-main"
                    onClick={() => target && onOpenProduct(target.model_code)}
                    disabled={!target}
                  >
                    {target && (
                      <img src={`./${target.thumb}`} alt="" className="compat-thumb" loading="lazy" />
                    )}
                    <div className="compat-info">
                      <div className="compat-top">
                        <span className={`compat-origin ${item.source}`}>
                          {item.source === 'manual' ? 'Atelier' : 'Auto'}
                        </span>
                        <span className="compat-rel">{item.relation}</span>
                      </div>
                      <div className="compat-name">
                        {target ? target.name : `Modèle ${item.targetCode}`}
                      </div>
                      <div className="muted-tiny">
                        MOD {item.targetCode}
                        {target ? ` · ${target.price.toFixed(2)} €` : ''}
                      </div>
                    </div>
                  </button>
                  {item.source === 'manual' && item.linkId && (
                    <button
                      type="button"
                      className="icon-btn danger"
                      title="Supprimer ce lien bidirectionnel"
                      onClick={async () => {
                        await onDeleteLink(item.linkId!);
                        onToast('Lien supprimé');
                      }}
                    >
                      <Trash2 size={15} />
                    </button>
                  )}
                </div>
              );
            })}
          </div>
        )}
      </div>
    </section>
  );
}
