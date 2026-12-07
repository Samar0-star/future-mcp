import React, { createContext, useContext, useState, useEffect, useMemo, useRef, ReactNode } from 'react';
import {
  ReportItem,
  TabKey,
  ThemeMode,
  FontFamily,
  ReadingWidth,
  ViewMode,
  SortOption,
  ReadStatus,
  UserPreferences,
  UserState,
  OpenTab,
} from '../types';
import {
  loadUserPreferences,
  saveUserPreferences,
  loadUserState,
  saveUserState,
  DEFAULT_PREFERENCES,
  DEFAULT_USER_STATE,
} from '../utils/storage';
import { fetchAllCatalog, fetchReportById, saveUserDataToBackend } from '../api/client';

interface AppContextType {
  // Catalog
  megaReports: ReportItem[];
  reports: ReportItem[];
  digests: ReportItem[];
  coreDocs: ReportItem[];
  allDocuments: ReportItem[];
  loading: boolean;
  selectedReport: ReportItem | null;
  setSelectedReport: (report: ReportItem | null) => void;
  selectReportById: (id: string) => void;

  // Open Document Tabs
  openTabs: OpenTab[];
  activeTabId: string | null;
  openReportInTab: (id: string) => void;
  closeTab: (id: string) => void;
  closeOtherTabs: (id: string) => void;
  closeAllTabs: () => void;
  switchTab: (id: string) => void;

  // Tabs & Navigation
  activeTab: TabKey;
  setActiveTab: (tab: TabKey) => void;
  previousReport: ReportItem | null;
  nextReport: ReportItem | null;

  // View Mode: 'tabs' (full reader) | 'split' (directory + live preview) | 'compare' (dual side-by-side) | 'catalog'
  viewMode: ViewMode;
  setViewMode: (mode: ViewMode) => void;

  // Dual Pane Comparison
  compareLeftReport: ReportItem | null;
  compareRightReport: ReportItem | null;
  setCompareLeftReport: (report: ReportItem | null) => void;
  setCompareRightReport: (report: ReportItem | null) => void;
  openInCompareMode: (leftId?: string, rightId?: string) => void;
  swapComparePanes: () => void;

  // Filters & Sorting
  searchQuery: string;
  setSearchQuery: (query: string) => void;
  selectedCategory: string;
  setSelectedCategory: (cat: string) => void;
  selectedTag: string;
  setSelectedTag: (tag: string) => void;
  sortOption: SortOption;
  setSortOption: (sort: SortOption) => void;
  statusFilter: ReadStatus | 'all';
  setStatusFilter: (status: ReadStatus | 'all') => void;

  // Search Modal
  isSearchModalOpen: boolean;
  setIsSearchModalOpen: (open: boolean) => void;

  // Preferences & User State
  preferences: UserPreferences;
  setTheme: (theme: ThemeMode) => void;
  setFontFamily: (font: FontFamily) => void;
  setFontSize: (size: number | ((prev: number) => number)) => void;
  setReadingWidth: (width: ReadingWidth) => void;
  setSpeechRate: (rate: number) => void;

  userState: UserState;
  toggleBookmark: (reportId: string) => void;
  setReportReadStatus: (reportId: string, status: ReadStatus) => void;
  setReportNote: (reportId: string, note: string) => void;
  setReportProgress: (reportId: string, progress: number) => void;

  // Computed & helper data
  categories: string[];
  tags: string[];
  filteredReports: ReportItem[];
}

const AppContext = createContext<AppContextType | undefined>(undefined);

export const AppProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [megaReports, setMegaReports] = useState<ReportItem[]>([]);
  const [reports, setReports] = useState<ReportItem[]>([]);
  const [digests, setDigests] = useState<ReportItem[]>([]);
  const [coreDocs, setCoreDocs] = useState<ReportItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedReport, setSelectedReport] = useState<ReportItem | null>(null);

  // In-memory full content cache (id -> full ReportItem)
  const contentCache = useRef<Map<string, ReportItem>>(new Map());

  // Document Tabs
  const [openTabs, setOpenTabs] = useState<OpenTab[]>([]);
  const [activeTabId, setActiveTabId] = useState<string | null>(null);

  // Dual Pane Comparison
  const [compareLeftReport, setCompareLeftReport] = useState<ReportItem | null>(null);
  const [compareRightReport, setCompareRightReport] = useState<ReportItem | null>(null);

  const [activeTab, setActiveTab] = useState<TabKey>('all');
  const [viewMode, setViewModeState] = useState<ViewMode>('tabs');
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<string>('all');
  const [selectedTag, setSelectedTag] = useState<string>('all');
  const [sortOption, setSortOption] = useState<SortOption>('number');
  const [statusFilter, setStatusFilter] = useState<ReadStatus | 'all'>('all');
  const [isSearchModalOpen, setIsSearchModalOpen] = useState(false);

  const [preferences, setPreferences] = useState<UserPreferences>(DEFAULT_PREFERENCES);
  const [userState, setUserState] = useState<UserState>(DEFAULT_USER_STATE);

  // Initialize preferences and state from storage
  useEffect(() => {
    const loadedPrefs = loadUserPreferences();
    const loadedState = loadUserState();
    setPreferences(loadedPrefs);
    setUserState(loadedState);
    setViewModeState(loadedPrefs.viewMode || 'tabs');

    if (loadedState.openTabs && loadedState.openTabs.length > 0) {
      setOpenTabs(loadedState.openTabs);
      setActiveTabId(loadedState.activeTabId || loadedState.openTabs[0].id);
    }

    // Apply theme class to document body
    document.body.className = `theme-${loadedPrefs.theme}`;
  }, []);

  // Save preferences when changed
  const updatePreferences = (newPrefs: Partial<UserPreferences>) => {
    setPreferences((prev) => {
      const updated = { ...prev, ...newPrefs };
      saveUserPreferences(updated);
      if (newPrefs.theme) {
        document.body.className = `theme-${newPrefs.theme}`;
      }
      return updated;
    });
  };

  const setViewMode = (mode: ViewMode) => {
    setViewModeState(mode);
    updatePreferences({ viewMode: mode });
  };

  const setTheme = (theme: ThemeMode) => updatePreferences({ theme });
  const setFontFamily = (fontFamily: FontFamily) => updatePreferences({ fontFamily });
  const setFontSize = (sizeOrFn: number | ((prev: number) => number)) => {
    setPreferences((prev) => {
      const nextSize = typeof sizeOrFn === 'function' ? sizeOrFn(prev.fontSize) : sizeOrFn;
      const clamped = Math.max(12, Math.min(28, nextSize));
      const updated = { ...prev, fontSize: clamped };
      saveUserPreferences(updated);
      return updated;
    });
  };
  const setReadingWidth = (readingWidth: ReadingWidth) => updatePreferences({ readingWidth });
  const setSpeechRate = (speechRate: number) => updatePreferences({ speechRate });

  // Update user state
  const updateUserState = (updater: (prev: UserState) => UserState) => {
    setUserState((prev) => {
      const updated = updater(prev);
      saveUserState(updated);
      saveUserDataToBackend(updated);
      return updated;
    });
  };

  const toggleBookmark = (reportId: string) => {
    updateUserState((prev) => {
      const isBookmarked = prev.bookmarks.includes(reportId);
      const bookmarks = isBookmarked
        ? prev.bookmarks.filter((id) => id !== reportId)
        : [...prev.bookmarks, reportId];

      const readStatus = { ...prev.readStatus };
      if (!isBookmarked && readStatus[reportId] !== 'completed') {
        readStatus[reportId] = 'starred';
      } else if (isBookmarked && readStatus[reportId] === 'starred') {
        readStatus[reportId] = 'unread';
      }

      return { ...prev, bookmarks, readStatus };
    });
  };

  const setReportReadStatus = (reportId: string, status: ReadStatus) => {
    updateUserState((prev) => ({
      ...prev,
      readStatus: { ...prev.readStatus, [reportId]: status },
    }));
  };

  const setReportNote = (reportId: string, note: string) => {
    updateUserState((prev) => ({
      ...prev,
      notes: { ...prev.notes, [reportId]: note },
    }));
  };

  const setReportProgress = (reportId: string, progress: number) => {
    updateUserState((prev) => {
      const clamped = Math.max(0, Math.min(100, progress));
      const newStatus = { ...prev.readStatus };
      if (clamped >= 95 && newStatus[reportId] !== 'completed') {
        newStatus[reportId] = 'completed';
      } else if (clamped > 0 && clamped < 95 && !newStatus[reportId]) {
        newStatus[reportId] = 'reading';
      }
      return {
        ...prev,
        readProgress: { ...prev.readProgress, [reportId]: clamped },
        readStatus: newStatus,
        lastReadReportId: reportId,
      };
    });
  };

  // Fetch catalog on mount
  useEffect(() => {
    let mounted = true;
    setLoading(true);
    fetchAllCatalog().then((cat) => {
      if (!mounted) return;
      setMegaReports(cat.mega || []);
      setReports(cat.reports || []);
      setDigests(cat.digests || []);
      setCoreDocs(cat.coreDocs || []);
      setLoading(false);
    });

    return () => {
      mounted = false;
    };
  }, []);

  const allDocuments = useMemo(() => {
    return [...megaReports, ...reports, ...digests, ...coreDocs];
  }, [megaReports, reports, digests, coreDocs]);

  // Load document content safely with caching
  const loadDocumentContent = (doc: ReportItem) => {
    if (contentCache.current.has(doc.id)) {
      const cached = contentCache.current.get(doc.id)!;
      setSelectedReport(cached);
      return;
    }

    // Set document metadata first so UI updates immediately
    setSelectedReport(doc);

    // Fetch full content
    fetchReportById(doc.id).then((full) => {
      if (full) {
        contentCache.current.set(doc.id, full);
        setSelectedReport(full);
      }
    });
  };

  // Open a report in tabs
  const openReportInTab = (id: string) => {
    const cleanId = id.trim().toLowerCase();
    const reportNumMatch = cleanId.match(/^report[_\s]?(\d+)$/);
    const targetNum = reportNumMatch ? parseInt(reportNumMatch[1], 10) : null;

    const match = allDocuments.find((doc) => {
      const docId = doc.id.toLowerCase();
      if (docId === cleanId) return true;
      if (targetNum !== null && doc.reportNumber === targetNum) return true;
      if (docId.startsWith(cleanId + '_')) return true;
      return false;
    });

    if (match) {
      // Add to open tabs if not present
      setOpenTabs((prev) => {
        const exists = prev.some((t) => t.id === match.id);
        const nextTabs = exists
          ? prev
          : [
              ...prev,
              {
                id: match.id,
                title: match.title,
                reportNumber: match.reportNumber,
                type: match.type,
                category: match.category,
              },
            ];
        updateUserState((u) => ({
          ...u,
          openTabs: nextTabs,
          activeTabId: match.id,
        }));
        return nextTabs;
      });

      setActiveTabId(match.id);
      loadDocumentContent(match);

      if (typeof window !== 'undefined') {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    } else {
      // Direct fetch if not yet in initial list
      fetchReportById(id).then((full) => {
        if (full) {
          contentCache.current.set(full.id, full);
          setSelectedReport(full);
          setActiveTabId(full.id);
          setOpenTabs((prev) => {
            const exists = prev.some((t) => t.id === full.id);
            const nextTabs = exists
              ? prev
              : [
                  ...prev,
                  {
                    id: full.id,
                    title: full.title,
                    reportNumber: full.reportNumber,
                    type: full.type,
                    category: full.category,
                  },
                ];
            updateUserState((u) => ({
              ...u,
              openTabs: nextTabs,
              activeTabId: full.id,
            }));
            return nextTabs;
          });
        }
      });
    }
  };

  const switchTab = (id: string) => {
    setActiveTabId(id);
    const match = allDocuments.find((d) => d.id === id);
    if (match) {
      loadDocumentContent(match);
    } else if (contentCache.current.has(id)) {
      setSelectedReport(contentCache.current.get(id)!);
    } else {
      openReportInTab(id);
    }
    updateUserState((u) => ({ ...u, activeTabId: id }));
  };

  const closeTab = (id: string) => {
    setOpenTabs((prev) => {
      const idx = prev.findIndex((t) => t.id === id);
      const nextTabs = prev.filter((t) => t.id !== id);

      let nextActiveId: string | null = activeTabId;
      if (activeTabId === id) {
        if (nextTabs.length > 0) {
          const nextIdx = Math.min(idx, nextTabs.length - 1);
          nextActiveId = nextTabs[nextIdx].id;
          switchTab(nextActiveId);
        } else {
          nextActiveId = null;
          setSelectedReport(null);
        }
      }

      updateUserState((u) => ({
        ...u,
        openTabs: nextTabs,
        activeTabId: nextActiveId,
      }));

      return nextTabs;
    });
  };

  const closeOtherTabs = (id: string) => {
    setOpenTabs((prev) => {
      const nextTabs = prev.filter((t) => t.id === id);
      setActiveTabId(id);
      switchTab(id);
      updateUserState((u) => ({
        ...u,
        openTabs: nextTabs,
        activeTabId: id,
      }));
      return nextTabs;
    });
  };

  const closeAllTabs = () => {
    setOpenTabs([]);
    setActiveTabId(null);
    setSelectedReport(null);
    updateUserState((u) => ({
      ...u,
      openTabs: [],
      activeTabId: null,
    }));
  };

  const selectReportById = (id: string) => {
    openReportInTab(id);
  };

  // Keyboard shortcut Cmd+K or Ctrl+K for search, and Ctrl+W to close tab
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault();
        setIsSearchModalOpen((prev) => !prev);
      } else if (e.key === 'Escape' && isSearchModalOpen) {
        setIsSearchModalOpen(false);
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isSearchModalOpen]);

  // Derive categories & tags
  const categories = useMemo(() => {
    const set = new Set<string>();
    for (const r of allDocuments) {
      if (r.category) set.add(r.category);
    }
    return Array.from(set).sort();
  }, [allDocuments]);

  const tags = useMemo(() => {
    const set = new Set<string>();
    for (const r of allDocuments) {
      r.tags?.forEach((t) => set.add(t));
    }
    return Array.from(set).sort();
  }, [allDocuments]);

  // Current list based on active tab
  const activeCorpus = useMemo(() => {
    if (activeTab === 'mega') return megaReports;
    if (activeTab === 'radar') return digests;
    if (activeTab === 'core') return coreDocs;
    return reports;
  }, [activeTab, megaReports, reports, digests, coreDocs]);

  // Filter & sort active list
  const filteredReports = useMemo(() => {
    let result = [...activeCorpus];

    // Category filter
    if (selectedCategory !== 'all') {
      result = result.filter((r) => r.category === selectedCategory);
    }

    // Tag filter
    if (selectedTag !== 'all') {
      result = result.filter((r) => r.tags?.includes(selectedTag));
    }

    // Read status filter
    if (statusFilter !== 'all') {
      result = result.filter((r) => {
        const status = userState.readStatus[r.id] || 'unread';
        return status === statusFilter;
      });
    }

    // Search query filter
    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase().trim();
      result = result.filter(
        (r) =>
          r.title.toLowerCase().includes(q) ||
          r.summary.toLowerCase().includes(q) ||
          r.id.toLowerCase().includes(q) ||
          (r.reportNumber && `report ${r.reportNumber}`.includes(q)) ||
          r.tags?.some((t) => t.toLowerCase().includes(q))
      );
    }

    // Sorting
    result.sort((a, b) => {
      if (sortOption === 'number') {
        const aNum = a.reportNumber ?? 9999;
        const bNum = b.reportNumber ?? 9999;
        return aNum - bNum;
      }
      if (sortOption === 'date') {
        return (b.date || '').localeCompare(a.date || '');
      }
      if (sortOption === 'time') {
        return b.readingTimeMinutes - a.readingTimeMinutes;
      }
      if (sortOption === 'title') {
        return a.title.localeCompare(b.title);
      }
      return 0;
    });

    return result;
  }, [activeCorpus, selectedCategory, selectedTag, statusFilter, searchQuery, sortOption, userState.readStatus]);

  // Dual Pane Comparison
  const swapComparePanes = () => {
    const temp = compareLeftReport;
    setCompareLeftReport(compareRightReport);
    setCompareRightReport(temp);
  };

  const openInCompareMode = (leftId?: string, rightId?: string) => {
    const lId = leftId || selectedReport?.id || (openTabs[0]?.id) || (reports[0]?.id);
    const rId = rightId || (openTabs.find((t) => t.id !== lId)?.id) || (nextReport?.id) || (reports[1]?.id);

    if (lId) {
      const matchL = allDocuments.find((d) => d.id === lId);
      if (matchL) {
        if (!matchL.content) {
          fetchReportById(matchL.id).then((full) => {
            if (full) setCompareLeftReport(full);
          });
        }
        setCompareLeftReport(matchL);
      }
    }

    if (rId && rId !== lId) {
      const matchR = allDocuments.find((d) => d.id === rId);
      if (matchR) {
        if (!matchR.content) {
          fetchReportById(matchR.id).then((full) => {
            if (full) setCompareRightReport(full);
          });
        }
        setCompareRightReport(matchR);
      }
    } else {
      const fallback = reports.find((r) => r.id !== lId) || reports[1];
      if (fallback) {
        if (!fallback.content) {
          fetchReportById(fallback.id).then((full) => {
            if (full) setCompareRightReport(full);
          });
        }
        setCompareRightReport(fallback);
      }
    }

    setViewMode('compare');
  };

  // Previous & next report relative to current
  const { previousReport, nextReport } = useMemo(() => {
    if (!selectedReport) return { previousReport: null, nextReport: null };
    const idx = reports.findIndex((r) => r.id === selectedReport.id);
    if (idx === -1) return { previousReport: null, nextReport: null };
    return {
      previousReport: idx > 0 ? reports[idx - 1] : null,
      nextReport: idx < reports.length - 1 ? reports[idx + 1] : null,
    };
  }, [selectedReport, reports]);

  return (
    <AppContext.Provider
      value={{
        megaReports,
        reports,
        digests,
        coreDocs,
        allDocuments,
        loading,
        selectedReport,
        setSelectedReport,
        selectReportById,

        openTabs,
        activeTabId,
        openReportInTab,
        closeTab,
        closeOtherTabs,
        closeAllTabs,
        switchTab,

        activeTab,
        setActiveTab,
        previousReport,
        nextReport,

        viewMode,
        setViewMode,

        compareLeftReport,
        compareRightReport,
        setCompareLeftReport,
        setCompareRightReport,
        openInCompareMode,
        swapComparePanes,

        searchQuery,
        setSearchQuery,
        selectedCategory,
        setSelectedCategory,
        selectedTag,
        setSelectedTag,
        sortOption,
        setSortOption,
        statusFilter,
        setStatusFilter,

        isSearchModalOpen,
        setIsSearchModalOpen,

        preferences,
        setTheme,
        setFontFamily,
        setFontSize,
        setReadingWidth,
        setSpeechRate,

        userState,
        toggleBookmark,
        setReportReadStatus,
        setReportNote,
        setReportProgress,

        categories,
        tags,
        filteredReports,
      }}
    >
      {children}
    </AppContext.Provider>
  );
};

export const useApp = (): AppContextType => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useApp must be used within an AppProvider');
  }
  return context;
};
