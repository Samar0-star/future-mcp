import React, { useState, useEffect, useRef } from 'react';
import {
  ArrowLeftRight,
  Maximize2,
  X,
  FileText,
  Bookmark,
  BookmarkCheck,
  Layers,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { MarkdownRenderer } from '../utils/markdownRenderer';
import { ReportItem } from '../types';
import { fetchReportById } from '../api/client';

export const DualReaderView: React.FC = () => {
  const {
    compareLeftReport,
    compareRightReport,
    setCompareLeftReport,
    setCompareRightReport,
    swapComparePanes,
    setViewMode,
    setSelectedReport,
    allDocuments,
    userState,
    toggleBookmark,
    preferences,
  } = useApp();

  const [leftContent, setLeftContent] = useState<ReportItem | null>(compareLeftReport);
  const [rightContent, setRightContent] = useState<ReportItem | null>(compareRightReport);

  const [isSyncScroll, setIsSyncScroll] = useState(false);
  const leftScrollRef = useRef<HTMLDivElement>(null!);
  const rightScrollRef = useRef<HTMLDivElement>(null!);

  // Sync content when context changes
  useEffect(() => {
    if (compareLeftReport) {
      if (!compareLeftReport.content) {
        fetchReportById(compareLeftReport.id).then((full) => {
          if (full) setLeftContent(full);
        });
      } else {
        setLeftContent(compareLeftReport);
      }
    }
  }, [compareLeftReport?.id, compareLeftReport?.content]);

  useEffect(() => {
    if (compareRightReport) {
      if (!compareRightReport.content) {
        fetchReportById(compareRightReport.id).then((full) => {
          if (full) setRightContent(full);
        });
      } else {
        setRightContent(compareRightReport);
      }
    }
  }, [compareRightReport?.id, compareRightReport?.content]);

  // Synchronized scrolling handler
  const handleLeftScroll = () => {
    if (!isSyncScroll || !leftScrollRef.current || !rightScrollRef.current) return;
    const l = leftScrollRef.current;
    const r = rightScrollRef.current;
    const scrollPct = l.scrollTop / (l.scrollHeight - l.clientHeight || 1);
    r.scrollTop = scrollPct * (r.scrollHeight - r.clientHeight);
  };

  const handleRightScroll = () => {
    if (!isSyncScroll || !leftScrollRef.current || !rightScrollRef.current) return;
    const l = leftScrollRef.current;
    const r = rightScrollRef.current;
    const scrollPct = r.scrollTop / (r.scrollHeight - r.clientHeight || 1);
    l.scrollTop = scrollPct * (l.scrollHeight - l.clientHeight);
  };

  const fontClass =
    preferences.fontFamily === 'serif'
      ? 'font-serif'
      : preferences.fontFamily === 'mono'
      ? 'font-mono'
      : 'font-sans';

  const renderPane = (
    report: ReportItem | null,
    setReport: (r: ReportItem | null) => void,
    scrollRef: React.RefObject<HTMLDivElement>,
    onScroll: () => void,
    side: 'left' | 'right'
  ) => {
    if (!report) {
      return (
        <div className="flex-1 flex flex-col items-center justify-center p-8 bg-[#0b0f19] rounded-2xl border border-slate-800 text-center">
          <FileText className="w-10 h-10 text-slate-600 mb-3" />
          <p className="text-sm font-semibold text-slate-300">Select a report to analyze</p>
          <div className="mt-4 w-64">
            <select
              onChange={(e) => {
                const match = allDocuments.find((d) => d.id === e.target.value);
                if (match) setReport(match);
              }}
              className="w-full p-2 bg-slate-900 border border-slate-700 rounded-lg text-xs text-slate-200"
            >
              <option value="">Choose document...</option>
              {allDocuments.map((d) => (
                <option key={d.id} value={d.id}>
                  {d.reportNumber ? `#${d.reportNumber} - ` : ''}
                  {d.title.slice(0, 45)}
                </option>
              ))}
            </select>
          </div>
        </div>
      );
    }

    const isBookmarked = userState.bookmarks.includes(report.id);
    const sections = report.sections || [];

    return (
      <div className="flex-1 flex flex-col h-full bg-[#0b0f19] rounded-2xl border border-slate-800 overflow-hidden shadow-md">
        {/* Pane Control Header */}
        <div className="p-3 bg-[#0e1320] border-b border-slate-800 flex flex-wrap items-center justify-between gap-2 shrink-0 select-none">
          {/* Document Picker Dropdown */}
          <div className="flex items-center gap-2 flex-1 min-w-0">
            <span className="text-[10px] font-mono uppercase font-bold px-1.5 py-0.5 rounded bg-sky-500/15 text-sky-400 shrink-0">
              {side === 'left' ? 'PANE 1' : 'PANE 2'}
            </span>

            <select
              value={report.id}
              onChange={(e) => {
                const match = allDocuments.find((d) => d.id === e.target.value);
                if (match) {
                  setReport(match);
                  if (!match.content) {
                    fetchReportById(match.id).then((full) => {
                      if (full) setReport(full);
                    });
                  }
                }
              }}
              className="bg-slate-900/90 border border-slate-700/80 rounded-lg px-2.5 py-1 text-xs text-slate-200 font-semibold focus:outline-none focus:border-sky-400 max-w-[240px] truncate"
            >
              {allDocuments.map((d) => (
                <option key={d.id} value={d.id}>
                  {d.reportNumber ? `REPORT #${d.reportNumber}: ` : ''}
                  {d.title}
                </option>
              ))}
            </select>
          </div>

          {/* Quick Actions */}
          <div className="flex items-center gap-1 shrink-0">
            {/* Outline Jump Dropdown */}
            {sections.length > 0 && (
              <select
                onChange={(e) => {
                  if (e.target.value) {
                    const el = scrollRef.current?.querySelector(`#${e.target.value}`);
                    el?.scrollIntoView({ behavior: 'smooth' });
                  }
                }}
                className="bg-slate-850 border border-slate-750 text-[11px] text-slate-300 rounded px-1.5 py-1 max-w-[120px] truncate"
                title="Jump to Section"
              >
                <option value="">Jump section...</option>
                {sections.map((s, idx) => (
                  <option key={`${s.id}-${idx}`} value={s.id}>
                    {s.title}
                  </option>
                ))}
              </select>
            )}

            <button
              onClick={() => toggleBookmark(report.id)}
              className="p-1 rounded text-slate-400 hover:text-amber-400"
              title="Bookmark"
            >
              {isBookmarked ? (
                <BookmarkCheck className="w-3.5 h-3.5 text-amber-400" />
              ) : (
                <Bookmark className="w-3.5 h-3.5" />
              )}
            </button>

            <button
              onClick={() => {
                setSelectedReport(report);
                setViewMode('tabs');
              }}
              className="p-1 rounded text-slate-400 hover:text-white"
              title="Maximize to Single Reader"
            >
              <Maximize2 className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>

        {/* Scrollable Reader Content */}
        <div
          ref={scrollRef}
          onScroll={onScroll}
          className={`flex-1 overflow-y-auto p-4 sm:p-6 lg:p-8 space-y-6 text-slate-200 ${fontClass}`}
          style={{ fontSize: `${preferences.fontSize}px` }}
        >
          {/* Header */}
          <div className="border-b border-slate-800 pb-4">
            <div className="flex items-center gap-2 mb-2">
              <span className={`text-[11px] font-mono font-bold px-2 py-0.5 rounded ${
                report.type === 'mega'
                  ? 'text-amber-300 bg-amber-500/15 border border-amber-500/30'
                  : 'text-sky-400 bg-slate-800'
              }`}>
                {report.type === 'mega'
                  ? `MEGA #${report.id.slice(0, 2)}`
                  : report.reportNumber
                  ? `REPORT #${report.reportNumber}`
                  : report.id}
              </span>
              <span className="text-xs text-slate-400">{report.category}</span>
              <span className="text-xs text-slate-500 font-mono ml-auto">
                {report.readingTimeMinutes} min read
              </span>
            </div>
            <h2 className="text-lg sm:text-xl font-bold text-slate-100 leading-snug">
              {report.title}
            </h2>
          </div>

          {/* Body */}
          {!report.content ? (
            <div className="space-y-4 py-8 animate-pulse">
              <div className="h-6 bg-slate-800 rounded w-3/4"></div>
              <div className="h-4 bg-slate-800/60 rounded w-full"></div>
              <div className="h-4 bg-slate-800/60 rounded w-5/6"></div>
              <div className="h-40 bg-slate-800/40 rounded-xl w-full"></div>
            </div>
          ) : (
            <MarkdownRenderer
              content={report.content}
              onReportClick={(targetId) => {
                const match = allDocuments.find((d) => d.id === targetId || d.id.startsWith(targetId));
                if (match) {
                  setReport(match);
                }
              }}
            />
          )}
        </div>
      </div>
    );
  };

  return (
    <div className="flex-1 flex flex-col h-[calc(100vh-7rem)] w-full overflow-hidden p-2 sm:p-4 bg-[#070a12]">
      {/* Top Dual View Toolbar */}
      <div className="mb-3 px-3 py-2 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3 shrink-0 shadow-sm">
        <div className="flex items-center gap-2">
          <span className="text-xs font-bold uppercase tracking-wider text-slate-200 flex items-center gap-1.5">
            <Layers className="w-4 h-4 text-sky-400" />
            Side-by-Side Dual Analysis (50/50 Split Editor)
          </span>
          <span className="text-[11px] text-slate-500 font-mono hidden sm:inline">
            Compare any 2 reports simultaneously across landscape screen
          </span>
        </div>

        <div className="flex items-center gap-2">
          {/* Synchronize Scrolling */}
          <button
            onClick={() => setIsSyncScroll(!isSyncScroll)}
            className={`px-2.5 py-1 rounded-lg text-xs font-medium border transition-colors ${
              isSyncScroll
                ? 'bg-sky-500/20 text-sky-300 border-sky-500/40'
                : 'bg-slate-800 text-slate-400 border-slate-700 hover:text-slate-200'
            }`}
            title="Toggle Synchronized Scrolling"
          >
            {isSyncScroll ? 'Sync Scroll: ON' : 'Sync Scroll: OFF'}
          </button>

          {/* Swap Panes */}
          <button
            onClick={swapComparePanes}
            className="flex items-center gap-1 px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-xs text-slate-300 font-medium transition-colors"
            title="Swap Left and Right reports"
          >
            <ArrowLeftRight className="w-3.5 h-3.5 text-sky-400" />
            <span>Swap</span>
          </button>

          {/* Exit Compare Mode */}
          <button
            onClick={() => setViewMode('tabs')}
            className="p-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-slate-400 hover:text-slate-200 transition-colors"
            title="Exit Side-by-Side View"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* The 2 Side-by-Side Panes */}
      <div className="flex-1 grid grid-cols-1 lg:grid-cols-2 gap-3 overflow-hidden min-h-0">
        {renderPane(leftContent, setCompareLeftReport, leftScrollRef, handleLeftScroll, 'left')}
        {renderPane(rightContent, setCompareRightReport, rightScrollRef, handleRightScroll, 'right')}
      </div>
    </div>
  );
};
