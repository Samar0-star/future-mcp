import React from 'react';
import {
  Clock,
  Bookmark,
  BookmarkCheck,
  CheckCircle2,
  Layers,
  FilterX,
  Radio,
  FileText,
  Shield,
  ChevronRight,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { ReportItem } from '../types';

interface ReportGridProps {
  isSplitView?: boolean;
}

export const ReportGrid: React.FC<ReportGridProps> = ({ isSplitView = false }) => {
  const {
    filteredReports,
    openReportInTab,
    selectedReport,
    activeTab,
    setSelectedCategory,
    setSelectedTag,
    setStatusFilter,
    setSearchQuery,
    userState,
    toggleBookmark,
    loading,
  } = useApp();

  const totalWordsInView = filteredReports.reduce((acc, r) => acc + r.wordCount, 0);

  const getTabTitle = () => {
    if (activeTab === 'mega') return 'Mega Knowledge Synthesis (5 Master Monographs)';
    if (activeTab === 'radar') return 'Nightly Frontier Radar Scans';
    if (activeTab === 'core') return 'Core System Strategy & Documentation';
    return 'Deep-Tech Frontier Research Reports';
  };

  const getTabSubtitle = () => {
    if (activeTab === 'mega') {
      return 'Unified foundational extract across all domains: Compute & Energy, AI Agents & Crypto, Biology & Nanotech, Space & Defense, and Cross-Domain Master Synthesis.';
    }
    if (activeTab === 'radar') {
      return '17 nightly autonomous breakthrough ingestion logs.';
    }
    if (activeTab === 'core') {
      return 'Strategic architecture docs, masterplans, and founder directives.';
    }
    return 'Monographs across physics, energy, AI compute, semiconductors, BCI, and space.';
  };

  if (loading) {
    return (
      <div className="flex-1 flex flex-col items-center justify-center p-16">
        <div className="w-8 h-8 border-3 border-sky-500/20 border-t-sky-400 rounded-full animate-spin mb-4" />
        <p className="text-xs font-mono text-slate-400">Loading catalog...</p>
      </div>
    );
  }

  // Split View: Compact Master List
  if (isSplitView) {
    return (
      <div className="w-full lg:w-96 shrink-0 border-r border-slate-800 bg-[#0b0f19] h-[calc(100vh-7rem)] overflow-y-auto no-scrollbar p-3 space-y-2">
        <div className="px-2 py-1 mb-2 flex items-center justify-between text-xs text-slate-400">
          <span className="font-semibold text-slate-300">{filteredReports.length} documents</span>
          <span className="font-mono text-[11px]">{totalWordsInView.toLocaleString()} words</span>
        </div>

        {filteredReports.map((report) => {
          const isSelected = selectedReport?.id === report.id;
          const isBookmarked = userState.bookmarks.includes(report.id);
          const isCompleted = userState.readStatus[report.id] === 'completed';

          return (
            <div
              key={report.id}
              onClick={() => openReportInTab(report.id)}
              className={`p-3 rounded-xl border cursor-pointer transition-all ${
                isSelected
                  ? 'bg-slate-800/90 border-sky-500/50 shadow-sm'
                  : 'bg-slate-900/40 hover:bg-slate-800/50 border-slate-850'
              }`}
            >
              <div className="flex items-center justify-between gap-2 mb-1.5">
                <span className="text-[10px] font-mono font-bold px-1.5 py-0.2 rounded bg-slate-800 text-sky-400">
                  {report.reportNumber ? `#${report.reportNumber}` : report.id.slice(0, 12)}
                </span>
                <div className="flex items-center gap-1">
                  {isCompleted && <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />}
                  {isBookmarked && <BookmarkCheck className="w-3.5 h-3.5 text-amber-400" />}
                  <span className="text-[10px] text-slate-500 font-mono">
                    {report.readingTimeMinutes}m
                  </span>
                </div>
              </div>

              <h4 className={`text-xs font-semibold line-clamp-2 leading-snug ${isSelected ? 'text-white' : 'text-slate-200'}`}>
                {report.title}
              </h4>

              <div className="flex items-center justify-between mt-2 pt-1.5 border-t border-slate-800/50 text-[10px] text-slate-400">
                <span className="truncate max-w-[180px]">{report.category}</span>
                <ChevronRight className="w-3 h-3 text-slate-500" />
              </div>
            </div>
          );
        })}
      </div>
    );
  }

  // Full Grid View
  return (
    <div className="flex-1 p-4 sm:p-6 lg:p-10 w-full">
      {/* Tab Banner */}
      <div className="mb-6 pb-5 border-b border-slate-800/80 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-2 mb-1">
            {activeTab === 'radar' ? (
              <Radio className="w-5 h-5 text-emerald-400" />
            ) : activeTab === 'core' ? (
              <Shield className="w-5 h-5 text-purple-400" />
            ) : (
              <FileText className="w-5 h-5 text-sky-400" />
            )}
            <h1 className="text-xl sm:text-2xl font-bold tracking-tight text-slate-100">
              {getTabTitle()}
            </h1>
          </div>
          <p className="text-xs sm:text-sm text-slate-400">{getTabSubtitle()}</p>
        </div>

        {/* Aggregate Stats */}
        <div className="flex items-center gap-4 text-xs font-mono text-slate-400 bg-slate-900/60 border border-slate-800 px-3.5 py-2 rounded-xl shrink-0">
          <div>
            <span className="text-slate-500 uppercase text-[10px] block">Showing</span>
            <span className="text-slate-200 font-bold">{filteredReports.length} documents</span>
          </div>
          <div className="border-l border-slate-800 pl-4">
            <span className="text-slate-500 uppercase text-[10px] block">Volume</span>
            <span className="text-slate-200 font-bold">{totalWordsInView.toLocaleString()} words</span>
          </div>
        </div>
      </div>

      {/* Empty State */}
      {filteredReports.length === 0 ? (
        <div className="p-12 text-center rounded-2xl bg-slate-900/30 border border-slate-800/80 my-8">
          <FilterX className="w-12 h-12 text-slate-600 mx-auto mb-3" />
          <h3 className="text-base font-bold text-slate-200">No matching reports found</h3>
          <p className="text-xs text-slate-400 mt-1 max-w-md mx-auto">
            No documents matched your active filters or search terms.
          </p>
          <div className="mt-4 flex justify-center gap-2">
            <button
              onClick={() => {
                setSelectedCategory('all');
                setSelectedTag('all');
                setStatusFilter('all');
                setSearchQuery('');
              }}
              className="px-3 py-1.5 rounded-lg bg-sky-500/20 text-sky-300 text-xs font-semibold hover:bg-sky-500/30 transition-colors"
            >
              Reset All Filters
            </button>
          </div>
        </div>
      ) : (
        /* Report Cards Grid */
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
          {filteredReports.map((report: ReportItem) => {
            const isBookmarked = userState.bookmarks.includes(report.id);
            const status = userState.readStatus[report.id] || 'unread';
            const progress = userState.readProgress[report.id] || 0;

            return (
              <div
                key={report.id}
                onClick={() => openReportInTab(report.id)}
                className="group relative flex flex-col justify-between p-5 rounded-2xl bg-[#0f1420] hover:bg-[#151c2c] border border-slate-800/90 hover:border-sky-500/40 transition-all duration-200 cursor-pointer shadow-sm hover:shadow-md"
              >
                {/* Top Row: Report Number Badge & Bookmark Button */}
                <div>
                  <div className="flex items-center justify-between gap-2 mb-2.5">
                    <span className="px-2 py-0.5 rounded-md text-[11px] font-mono font-bold uppercase tracking-wider bg-slate-800 text-sky-400 border border-slate-700/60">
                      {report.reportNumber ? `REPORT #${report.reportNumber}` : report.id}
                    </span>

                    <div className="flex items-center gap-1">
                      {status === 'completed' && (
                        <span className="flex items-center gap-1 text-[10px] font-mono text-emerald-400 bg-emerald-500/10 px-1.5 py-0.5 rounded border border-emerald-500/20">
                          <CheckCircle2 className="w-3 h-3" />
                          Done
                        </span>
                      )}

                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          toggleBookmark(report.id);
                        }}
                        className={`p-1.5 rounded-lg transition-colors ${
                          isBookmarked
                            ? 'text-amber-400 hover:text-amber-300'
                            : 'text-slate-500 hover:text-slate-300'
                        }`}
                        title={isBookmarked ? 'Remove Star' : 'Star Report'}
                      >
                        {isBookmarked ? (
                          <BookmarkCheck className="w-4 h-4 fill-amber-400/20" />
                        ) : (
                          <Bookmark className="w-4 h-4" />
                        )}
                      </button>
                    </div>
                  </div>

                  {/* Title */}
                  <h3 className="text-sm font-bold text-slate-100 group-hover:text-sky-300 line-clamp-2 transition-colors mb-2 leading-snug">
                    {report.title}
                  </h3>

                  {/* Summary excerpt */}
                  <p className="text-xs text-slate-400 line-clamp-3 leading-relaxed mb-4">
                    {report.summary}
                  </p>
                </div>

                {/* Bottom Row: Category, Read time & Progress */}
                <div>
                  <div className="flex items-center justify-between gap-2 pt-3 border-t border-slate-800/60 text-[11px] font-mono text-slate-400">
                    <span className="flex items-center gap-1 truncate text-slate-400">
                      <Layers className="w-3 h-3 text-slate-500 shrink-0" />
                      <span className="truncate">{report.category}</span>
                    </span>

                    <span className="flex items-center gap-1 shrink-0 text-slate-400">
                      <Clock className="w-3 h-3" />
                      {report.readingTimeMinutes} min
                    </span>
                  </div>

                  {/* Mini Progress Bar if started */}
                  {progress > 0 && (
                    <div className="mt-2.5 w-full bg-slate-800 rounded-full h-1 overflow-hidden">
                      <div
                        className="bg-sky-400 h-full transition-all duration-300"
                        style={{ width: `${progress}%` }}
                      />
                    </div>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
