import type {
  Product,
  SearchFilters,
  SearchResultItem,
  Variant,
  WorkshopLink,
  WorkshopNote,
} from '../types/catalog';

interface IndexedProduct {
  product: Product;
  modelCode: string;
  articleCodes: string[];
  eans: string[];
  nameNorm: string;
  brandNorm: string;
  subcatNorm: string;
  tagsNorm: string;
  specsNorm: string;
  allTokens: string[];
}

export function normalizeText(input: string): string {
  return (input || '')
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9./"+\-\s]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function tokenize(norm: string): string[] {
  if (!norm) return [];
  return norm.split(' ').filter(Boolean);
}

/** Fast bounded Levenshtein distance <= 1 check for typo tolerance */
function isWithinEditDistance1(a: string, b: string): boolean {
  const la = a.length;
  const lb = b.length;
  if (Math.abs(la - lb) > 1) return false;
  if (la < 4 || lb < 4) return false;
  let i = 0;
  let j = 0;
  let diffs = 0;
  while (i < la && j < lb) {
    if (a[i] === b[j]) {
      i++;
      j++;
    } else {
      diffs++;
      if (diffs > 1) return false;
      if (la > lb) i++;
      else if (lb > la) j++;
      else {
        i++;
        j++;
      }
    }
  }
  if (i < la || j < lb) diffs++;
  return diffs <= 1;
}

export class CatalogSearchEngine {
  private entries: IndexedProduct[] = [];

  constructor(products: Product[]) {
    this.reindex(products);
  }

  reindex(products: Product[]): void {
    this.entries = products.map((product) => {
      const nameNorm = normalizeText(product.name);
      const brandNorm = normalizeText(product.brand);
      const subcatNorm = normalizeText(`${product.category} ${product.subcategory}`);
      const tagsNorm = normalizeText(product.tags.join(' '));
      const keySpecValues = Object.values(product.key_specs || {}).join(' ');
      const deepSpecs = product.specs
        .flatMap((g) => g.items.map((i) => `${i.label} ${i.value}`))
        .join(' ');
      const specsNorm = normalizeText(`${keySpecValues} ${deepSpecs} ${product.summary}`);

      const articleCodes = product.variants.map((v) => v.article_code.toLowerCase());
      const eans = product.variants.map((v) => v.ean.toLowerCase()).filter(Boolean);
      const tokenSet = new Set(
        tokenize(`${nameNorm} ${brandNorm} ${subcatNorm} ${tagsNorm} ${specsNorm}`)
      );

      return {
        product,
        modelCode: product.model_code.toLowerCase(),
        articleCodes,
        eans,
        nameNorm,
        brandNorm,
        subcatNorm,
        tagsNorm,
        specsNorm,
        allTokens: Array.from(tokenSet),
      };
    });
  }

  getFacets(products: Product[]): {
    categories: string[];
    brands: string[];
    wheelSizes: string[];
    transmissions: string[];
    brakeTypes: string[];
    assistances: string[];
  } {
    const categories = new Set<string>();
    const brands = new Set<string>();
    const wheelSizes = new Set<string>();
    const transmissions = new Set<string>();
    const brakeTypes = new Set<string>();
    const assistances = new Set<string>();

    for (const p of products) {
      if (p.category) categories.add(p.category);
      if (p.brand) brands.add(p.brand);
      const ks = p.key_specs || {};
      if (ks.taille_roue) wheelSizes.add(ks.taille_roue);
      if (ks.transmission) transmissions.add(ks.transmission);
      if (ks.freinage) brakeTypes.add(ks.freinage);
      if (ks.assistance) assistances.add(ks.assistance);
    }

    const catOrder = [
      'Vélos',
      'Pièces détachées',
      'Accessoires',
      'Équipement & Textile',
      'Outillage & Entretien',
    ];
    const sortedCats = Array.from(categories).sort((a, b) => {
      const ia = catOrder.indexOf(a);
      const ib = catOrder.indexOf(b);
      if (ia !== -1 && ib !== -1) return ia - ib;
      if (ia !== -1) return -1;
      if (ib !== -1) return 1;
      return a.localeCompare(b, 'fr');
    });

    return {
      categories: sortedCats,
      brands: Array.from(brands).sort((a, b) => a.localeCompare(b, 'fr')),
      wheelSizes: Array.from(wheelSizes).sort((a, b) => a.localeCompare(b, 'fr')),
      transmissions: Array.from(transmissions).sort((a, b) => a.localeCompare(b, 'fr')),
      brakeTypes: Array.from(brakeTypes).sort((a, b) => a.localeCompare(b, 'fr')),
      assistances: Array.from(assistances).sort((a, b) => a.localeCompare(b, 'fr')),
    };
  }

  search(
    query: string,
    filters: SearchFilters,
    notesByCode: Map<string, WorkshopNote>,
    linksByCode: Map<string, WorkshopLink[]>
  ): SearchResultItem[] {
    const qNorm = normalizeText(query);
    const qTokens = tokenize(qNorm);
    const minP = filters.priceMin !== '' ? Number(filters.priceMin) : null;
    const maxP = filters.priceMax !== '' ? Number(filters.priceMax) : null;

    const results: SearchResultItem[] = [];

    for (const entry of this.entries) {
      const p = entry.product;
      const note = notesByCode.get(p.model_code);
      const manualLinks = linksByCode.get(p.model_code);

      // 1. Apply structured filters first (ultra fast)
      if (filters.statusMode === 'active' && p.status !== 'active') continue;
      if (filters.statusMode === 'archived' && p.status !== 'archived') continue;
      if (filters.category && p.category !== filters.category) continue;
      if (filters.brand && p.brand !== filters.brand) continue;
      if (filters.onlyFavorites && !note?.favorite) continue;
      if (
        filters.onlyWithWorkshop &&
        !note?.note &&
        !(note?.tags?.length) &&
        !(manualLinks?.length)
      ) {
        continue;
      }
      if (filters.onlyNew && !p.is_new) continue;
      if (filters.onlyPriceChanged && (p.price_delta === null || p.price_delta === 0)) continue;
      if (minP !== null && !Number.isNaN(minP) && p.price < minP) continue;
      if (maxP !== null && !Number.isNaN(maxP) && p.price > maxP) continue;

      const ks = p.key_specs || {};
      if (filters.wheelSize && ks.taille_roue !== filters.wheelSize) continue;
      if (filters.transmission && ks.transmission !== filters.transmission) continue;
      if (filters.brakeType && ks.freinage !== filters.brakeType) continue;
      if (filters.assistance && ks.assistance !== filters.assistance) continue;

      // 2. No query -> direct pass
      if (qTokens.length === 0) {
        results.push({ product: p, score: p.status === 'active' ? 10 : 1 });
        continue;
      }

      // 3. Score against codes, name, brand, specs, and personal workshop notes
      let score = 0;
      let matchedVariant: Variant | undefined;
      let allMatched = true;
      const noteNorm = note ? normalizeText(`${note.note} ${note.tags.join(' ')}`) : '';

      // Direct full-query code shortcuts (8-digit model, 7-digit article, 13-digit EAN)
      if (entry.modelCode === qNorm) {
        score += 500;
      } else if (entry.modelCode.startsWith(qNorm)) {
        score += 220;
      }

      for (const v of p.variants) {
        const ac = v.article_code.toLowerCase();
        const ean = v.ean.toLowerCase();
        if (ac === qNorm || (ean && ean === qNorm)) {
          score += 600;
          matchedVariant = v;
          break;
        }
        if (ac.startsWith(qNorm) || (ean && ean.startsWith(qNorm))) {
          score += 260;
          matchedVariant = v;
          break;
        }
      }

      if (score === 0) {
        for (const token of qTokens) {
          let tokenScore = 0;

          if (entry.modelCode.includes(token)) {
            tokenScore = Math.max(tokenScore, 140);
          }
          for (let idx = 0; idx < entry.articleCodes.length; idx++) {
            if (entry.articleCodes[idx].includes(token) || (entry.eans[idx] && entry.eans[idx].includes(token))) {
              tokenScore = Math.max(tokenScore, 160);
              matchedVariant = p.variants[idx];
            }
          }
          if (entry.brandNorm === token) {
            tokenScore = Math.max(tokenScore, 95);
          } else if (entry.brandNorm.includes(token)) {
            tokenScore = Math.max(tokenScore, 70);
          }
          if (entry.nameNorm.includes(token)) {
            tokenScore = Math.max(tokenScore, 110);
          }
          if (entry.tagsNorm.includes(token)) {
            tokenScore = Math.max(tokenScore, 80);
          }
          if (entry.subcatNorm.includes(token)) {
            tokenScore = Math.max(tokenScore, 60);
          }
          if (entry.specsNorm.includes(token)) {
            tokenScore = Math.max(tokenScore, 45);
          }
          if (noteNorm && noteNorm.includes(token)) {
            tokenScore = Math.max(tokenScore, 75);
          }

          // Typo tolerance fallback (edit distance <= 1 for tokens >= 4 chars)
          if (tokenScore === 0 && token.length >= 4) {
            for (const cand of entry.allTokens) {
              if (isWithinEditDistance1(token, cand)) {
                tokenScore = 30;
                break;
              }
            }
          }

          if (tokenScore === 0) {
            allMatched = false;
            break;
          }
          score += tokenScore;
        }
      }

      if (allMatched && score > 0) {
        if (p.status === 'active') score += 15;
        if (note?.favorite) score += 8;
        results.push({ product: p, score, matchedVariant });
      }
    }

    // 4. Sort
    results.sort((a, b) => {
      switch (filters.sortBy) {
        case 'price_asc':
          return a.product.price - b.product.price;
        case 'price_desc':
          return b.product.price - a.product.price;
        case 'name':
          return a.product.name.localeCompare(b.product.name, 'fr');
        case 'rating':
          return (b.product.rating ?? 0) - (a.product.rating ?? 0);
        case 'relevance':
        default:
          if (b.score !== a.score) return b.score - a.score;
          if (a.product.status !== b.product.status) {
            return a.product.status === 'active' ? -1 : 1;
          }
          return a.product.name.localeCompare(b.product.name, 'fr');
      }
    });

    return results;
  }
}
