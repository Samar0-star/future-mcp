export interface SectionItem {
  id: string;
  title: string;
  level: number;
}

export type ReadStatus = 'unread' | 'reading' | 'completed' | 'starred';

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
  hardwareEnvelope?: string;
  category: string;
  tags: string[];
  wordCount: number;
  readingTimeMinutes: number;
  summary: string;
  sections: SectionItem[];
  relatedReportIds: string[];
  relativePath: string;
  content: string;
  type?: 'report' | 'digest' | 'core_doc' | 'mega';
}

export interface OpenTab {
  id: string;
  title: string;
  reportNumber: number | null;
  type?: 'report' | 'digest' | 'core_doc' | 'mega';
  category?: string;
}

export type ThemeMode = 'dark' | 'light' | 'sepia';
export type FontFamily = 'inter' | 'serif' | 'mono';
export type ReadingWidth = 'normal' | 'wide' | 'fullscreen';
export type TabKey = 'all' | 'mega' | 'radar' | 'core' | 'graph' | 'stats';
export type ViewMode = 'tabs' | 'split' | 'compare' | 'catalog';
export type SortOption = 'number' | 'date' | 'time' | 'title';

export interface UserPreferences {
  theme: ThemeMode;
  fontFamily: FontFamily;
  fontSize: number; // in pixels
  readingWidth: ReadingWidth;
  speechRate: number;
  viewMode: ViewMode;
}

export interface UserState {
  bookmarks: string[]; // report IDs
  readStatus: Record<string, ReadStatus>;
  notes: Record<string, string>; // report ID -> markdown note
  readProgress: Record<string, number>; // percentage 0 - 100
  lastReadReportId?: string;
  openTabs: OpenTab[];
  activeTabId: string | null;
}

export interface GraphNode {
  id: string;
  title: string;
  category: string;
  reportNumber: number | null;
  val: number; // size/weight
  type: 'report' | 'digest' | 'core_doc' | 'mega';
  x?: number;
  y?: number;
}

export interface GraphEdge {
  source: string;
  target: string;
  label?: string;
}

export interface KnowledgeGraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}
