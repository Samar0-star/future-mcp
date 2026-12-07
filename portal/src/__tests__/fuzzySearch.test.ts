import { fuzzySearch, highlightText } from '../utils/fuzzySearch';
import { ReportItem } from '../types';

const mockReports: ReportItem[] = [
  {
    id: 'REPORT_105',
    reportNumber: 105,
    title: 'Ultron 2.0 Production Specification',
    category: 'Frontier AI & Autonomous Systems',
    tags: ['ultron', 'kuzudb', 'lean4'],
    wordCount: 8500,
    readingTimeMinutes: 43,
    summary: 'Ultron 2.0 resolves this crisis by abandoning single-model ideation.',
    sections: [],
    relatedReportIds: ['REPORT_17'],
    relativePath: 'docs/reports/REPORT_105.md',
    content: '# Report 105',
  },
  {
    id: 'REPORT_109',
    reportNumber: 109,
    title: 'High-Temperature Superconducting Magnets for Commercial Fusion',
    category: 'Terrestrial Energy & Power',
    tags: ['fusion', 'hts', 'tokamak'],
    wordCount: 7200,
    readingTimeMinutes: 36,
    summary: 'HTS magnets operate at 20+ Tesla magnetic fields.',
    sections: [],
    relatedReportIds: [],
    relativePath: 'docs/reports/REPORT_109.md',
    content: '# Report 109',
  },
  {
    id: 'REPORT_101',
    reportNumber: 101,
    title: 'Glial Barricade Collapse: gSGFET Neural Mesh BCI',
    category: 'BCI & Longevity',
    tags: ['bci', 'neural', 'graphene'],
    wordCount: 6500,
    readingTimeMinutes: 33,
    summary: 'Next-generation neural recording with sub-cellular resolution.',
    sections: [],
    relatedReportIds: [],
    relativePath: 'docs/reports/REPORT_101.md',
    content: '# Report 101',
  },
];

describe('Fuzzy Search Utility Tests', () => {
  test('returns all reports if query is empty', () => {
    const results = fuzzySearch(mockReports, '');
    expect(results.length).toBe(3);
  });

  test('matches by report number exactly', () => {
    const results = fuzzySearch(mockReports, '105');
    expect(results.length).toBeGreaterThan(0);
    expect(results[0].report.id).toBe('REPORT_105');
  });

  test('matches by keyword in title', () => {
    const results = fuzzySearch(mockReports, 'Fusion');
    expect(results.length).toBe(1);
    expect(results[0].report.id).toBe('REPORT_109');
  });

  test('matches by tag', () => {
    const results = fuzzySearch(mockReports, 'graphene');
    expect(results.length).toBe(1);
    expect(results[0].report.id).toBe('REPORT_101');
  });

  test('highlightText marks matching terms', () => {
    const text = 'Ultron 2.0 Production Specification';
    const highlighted = highlightText(text, 'Ultron');
    expect(highlighted).toContain('<mark');
    expect(highlighted).toContain('Ultron');
  });
});
