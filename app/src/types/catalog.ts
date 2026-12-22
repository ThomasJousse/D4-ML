export type ProductStatus = 'active' | 'archived';

export interface Variant {
  article_code: string;
  size: string;
  color: string;
  ean: string;
  price: number;
  weight: string;
  thumb: string;
  status: ProductStatus | string;
}

export interface SpecItem {
  label: string;
  value: string;
}

export interface SpecGroup {
  group: string;
  items: SpecItem[];
}

export interface CompatibilityRef {
  target_model_code: string;
  relation: string;
}

export interface Product {
  model_code: string;
  name: string;
  brand: string;
  category: string;
  subcategory: string;
  price: number;
  old_price: number | null;
  previous_price: number | null;
  price_delta: number | null;
  is_new: boolean;
  status: ProductStatus;
  seller: string;
  first_seen_at: string;
  last_seen_at: string;
  rating: number | null;
  review_count: number | null;
  summary: string;
  description: string;
  key_specs: Record<string, string>;
  specs: SpecGroup[];
  variants: Variant[];
  thumb: string;
  gallery_urls: string[];
  product_url: string;
  support_url: string;
  auto_compatibles: CompatibilityRef[];
  tags: string[];
}

export interface CatalogManifest {
  app: string;
  version: string;
  catalog_sha256: string;
  catalog_size_bytes: number;
  thumbs_count: number;
  thumbs_total_bytes: number;
  thumbs: string[];
  stats: {
    total_active: number;
    total_archived: number;
    total_products: number;
    new_products: number;
    price_drops: number;
    price_increases: number;
    newly_archived: number;
    reactivated: number;
    brands_count: number;
    categories: Record<string, number>;
  };
}

export interface CatalogMeta {
  key: 'current';
  version: string;
  catalog_sha256: string;
  synced_at: string;
  total_products: number;
  thumbs_cached: number;
  thumbs_total: number;
  source: 'remote' | 'local-import';
  stats?: CatalogManifest['stats'];
}

export interface WorkshopNote {
  model_code: string;
  note: string;
  tags: string[];
  favorite: boolean;
  updated_at: string;
}

export interface WorkshopLink {
  id: string; // canonical sorted "codeA::codeB"
  source_code: string;
  target_code: string;
  relation: string;
  created_at: string;
}

export interface WorkshopBackupPayload {
  app: 'D4-ML';
  schema_version: 1;
  exported_at: string;
  notes: WorkshopNote[];
  links: WorkshopLink[];
}

export interface SearchFilters {
  category: string; // '' = all
  brand: string; // '' = all
  statusMode: 'active' | 'all' | 'archived';
  onlyFavorites: boolean;
  onlyWithWorkshop: boolean;
  onlyNew: boolean;
  onlyPriceChanged: boolean;
  priceMin: string;
  priceMax: string;
  wheelSize: string;
  transmission: string;
  brakeType: string;
  assistance: string;
  sortBy: 'relevance' | 'price_asc' | 'price_desc' | 'name' | 'rating';
}

export const DEFAULT_FILTERS: SearchFilters = {
  category: '',
  brand: '',
  statusMode: 'active',
  onlyFavorites: false,
  onlyWithWorkshop: false,
  onlyNew: false,
  onlyPriceChanged: false,
  priceMin: '',
  priceMax: '',
  wheelSize: '',
  transmission: '',
  brakeType: '',
  assistance: '',
  sortBy: 'relevance',
};

export interface SearchResultItem {
  product: Product;
  score: number;
  matchedVariant?: Variant;
}
