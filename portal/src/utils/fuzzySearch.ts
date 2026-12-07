import { ReportItem } from '../types';

export interface SearchMatch {
  report: ReportItem;
  score: number;
  highlightTitle: string;
  highlightSnippet: string;
}

/**
 * Escapes regex special characters in a string
 */
function escapeRegex(text: string): string {
  return text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/**
 * Wraps matched terms in <mark> tags for visual highlighting
 */
export function highlightText(text: string, query: string): string {
  if (!query || !query.trim() || !text) return text;
  const terms = query.trim().split(/\s+/).filter(Boolean);
  if (terms.length === 0) return text;

  const pattern = new RegExp(`(${terms.map(escapeRegex).join('|')})`, 'gi');
  return text.replace(pattern, '<mark class="bg-amber-400/30 text-amber-300 rounded px-0.5">$1</mark>');
}

/**
 * Performs fast fuzzy/token search across reports catalog
 */
export function fuzzySearch(reports: ReportItem[], query: string, maxResults = 30): SearchMatch[] {
  const cleanQuery = query.trim().toLowerCase();
  if (!cleanQuery) {
    return reports.slice(0, maxResults).map((r) => ({
      report: r,
      score: 1,
      highlightTitle: r.title,
      highlightSnippet: r.summary ? r.summary.slice(0, 160) + '...' : '',
    }));
  }

  const queryTerms = cleanQuery.split(/\s+/).filter(Boolean);
  const matches: SearchMatch[] = [];

  for (const report of reports) {
    let score = 0;
    const titleLower = report.title.toLowerCase();
    const idLower = report.id.toLowerCase();
    const categoryLower = report.category.toLowerCase();
    const tagsLower = report.tags.map((t) => t.toLowerCase());
    const summaryLower = report.summary.toLowerCase();

    // Check exact report ID or number
    if (report.reportNumber !== null && cleanQuery === String(report.reportNumber)) {
      score += 200;
    }
    if (idLower === cleanQuery || idLower === `report_${cleanQuery}`) {
      score += 250;
    }

    let allTermsMatch = true;

    for (const term of queryTerms) {
      let termMatched = false;

      if (titleLower.includes(term)) {
        score += 50;
        if (titleLower.startsWith(term)) score += 20;
        termMatched = true;
      }
      if (idLower.includes(term)) {
        score += 40;
        termMatched = true;
      }
      if (tagsLower.some((t) => t.includes(term))) {
        score += 25;
        termMatched = true;
      }
      if (categoryLower.includes(term)) {
        score += 20;
        termMatched = true;
      }
      if (summaryLower.includes(term)) {
        score += 15;
        termMatched = true;
      }

      if (!termMatched) {
        allTermsMatch = false;
      }
    }

    if (score > 0 && allTermsMatch) {
      // Find a relevant snippet around the match
      let snippet = report.summary;
      if (summaryLower.length > 180) {
        const firstTermIdx = summaryLower.indexOf(queryTerms[0]);
        if (firstTermIdx > 40) {
          const start = Math.max(0, firstTermIdx - 30);
          snippet = '...' + report.summary.slice(start, start + 180) + '...';
        } else {
          snippet = report.summary.slice(0, 180) + '...';
        }
      }

      matches.push({
        report,
        score,
        highlightTitle: highlightText(report.title, query),
        highlightSnippet: highlightText(snippet, query),
      });
    }
  }

  matches.sort((a, b) => b.score - a.score);
  return matches.slice(0, maxResults);
}
