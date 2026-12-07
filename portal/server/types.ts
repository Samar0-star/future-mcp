/**
 * Future OS Reader - Server Type Definitions
 * TypeScript Strict Mode
 */

export interface SectionHeading {
  id: string;
  title: string;
  level: number;
}

export interface ReportItem {
  id: string;
  reportNumber: number | null;
  title: string;
  subtitle?: string;
  documentId?: string;
  classification?: string;
  date?: string;
  author?: string;
  platform?: string;
  category: string;
  tags: string[];
  wordCount: number;
  readingTimeMinutes: number;
  summary: string;
  sections: SectionHeading[];
  relatedReportIds: string[];
  relativePath: string;
  content?: string;
  type?: 'report' | 'digest' | 'doc' | 'mega';
}

export interface CorpusStats {
  totalReports: number;
  totalDigests: number;
  totalDocs: number;
  totalMega: number;
  totalWords: number;
  categoryCounts: Record<string, number>;
  tagCounts: Record<string, number>;
}

export interface CatalogData {
  generatedAt: string;
  stats: CorpusStats;
  reports: ReportItem[];
  digests: ReportItem[];
  docs: ReportItem[];
  mega?: ReportItem[];
}

export interface SearchResult {
  id: string;
  title: string;
  category: string;
  tags: string[];
  summary: string;
  readingTimeMinutes: number;
  score: number;
  snippet?: string;
  type: 'report' | 'digest' | 'doc' | 'mega';
}

export interface UserReadingHistoryItem {
  reportId: string;
  lastRead: string; // ISO 8601
  progress: number; // 0.0 to 1.0
  completed?: boolean;
}

export interface UserPreferences {
  theme?: string;
  fontSize?: number;
  readingWidth?: string;
  fontFamily?: string;
}

export interface UserState {
  bookmarks: string[];
  notes: Record<string, string>;
  readingHistory: UserReadingHistoryItem[];
  readStatus?: Record<string, string>;
  readProgress?: Record<string, number>;
  lastReadReportId?: string;
  preferences?: UserPreferences;
  lastUpdated?: string;
}
