import { CatalogManager } from './catalog.js';
import { SearchResult } from './types.js';
import { sanitizeString } from './security.js';

export class SearchEngine {
  private catalog: CatalogManager;

  constructor(catalog: CatalogManager) {
    this.catalog = catalog;
  }

  public search(query: string, options: { type?: 'report' | 'digest' | 'doc' | 'mega'; category?: string; limit?: number } = {}): SearchResult[] {
    const cleanQuery = sanitizeString(query, 120).toLowerCase();
    if (!cleanQuery) return [];

    const terms = cleanQuery
      .split(/\s+/)
      .map((t) => t.trim())
      .filter((t) => t.length > 1);

    if (terms.length === 0) return [];

    const raw = this.catalog.getRawItems();
    let candidates = [...raw.mega, ...raw.reports, ...raw.digests, ...raw.docs];

    if (options.type) {
      candidates = candidates.filter((c) => c.type === options.type);
    }
    if (options.category) {
      candidates = candidates.filter((c) => c.category.toLowerCase() === options.category!.toLowerCase());
    }

    const results: SearchResult[] = [];

    for (const item of candidates) {
      let score = 0;
      const lowerTitle = item.title.toLowerCase();
      const lowerSummary = item.summary.toLowerCase();
      const lowerCategory = item.category.toLowerCase();
      const lowerTags = item.tags.map((t) => t.toLowerCase());

      // Exact title phrase match
      if (lowerTitle.includes(cleanQuery)) {
        score += 25;
      }

      // Check each search term
      for (const term of terms) {
        if (lowerTitle.includes(term)) {
          score += 12;
        }
        if (lowerTags.some((t) => t.includes(term))) {
          score += 8;
        }
        if (lowerCategory.includes(term)) {
          score += 6;
        }
        if (lowerSummary.includes(term)) {
          score += 4;
        }

        // Full content term match (lightweight check on first 4000 chars)
        if (item.content) {
          const sample = item.content.slice(0, 4000).toLowerCase();
          const count = (sample.match(new RegExp(term, 'g')) || []).length;
          score += Math.min(count * 2, 10);
        }
      }

      if (score > 0) {
        const snippet = this.generateSnippet(item.summary, item.content || '', terms);
        results.push({
          id: item.id,
          title: item.title,
          category: item.category,
          tags: item.tags,
          summary: item.summary,
          readingTimeMinutes: item.readingTimeMinutes,
          score,
          snippet,
          type: item.type || 'report',
        });
      }
    }

    results.sort((a, b) => b.score - a.score);

    const limit = options.limit || 50;
    return results.slice(0, limit);
  }

  private generateSnippet(summary: string, content: string, terms: string[]): string {
    const text = summary || content.replace(/[*_#`\n]/g, ' ');
    const lower = text.toLowerCase();

    for (const term of terms) {
      const idx = lower.indexOf(term);
      if (idx !== -1) {
        const start = Math.max(0, idx - 60);
        const end = Math.min(text.length, idx + term.length + 80);
        return (start > 0 ? '...' : '') + text.slice(start, end).trim() + (end < text.length ? '...' : '');
      }
    }

    return text.slice(0, 150) + '...';
  }
}
