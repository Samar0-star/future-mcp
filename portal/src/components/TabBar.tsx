import React, { useRef } from 'react';
import {
  FileText,
  Radio,
  Shield,
  X,
  LayoutGrid,
  Columns,
  ArrowLeftRight,
  Trash2,
  ChevronLeft,
  ChevronRight,
  Sparkles,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { OpenTab } from '../types';

export const TabBar: React.FC = () => {
  const {
    openTabs,
    switchTab,
    closeTab,
    closeAllTabs,
    setSelectedReport,
    selectedReport,
    viewMode,
    setViewMode,
    openInCompareMode,
    allDocuments,
  } = useApp();

  const scrollRef = useRef<HTMLDivElement>(null);

  const scrollLeft = () => {
    if (scrollRef.current) {
      scrollRef.current.scrollBy({ left: -200, behavior: 'smooth' });
    }
  };

  const scrollRight = () => {
    if (scrollRef.current) {
      scrollRef.current.scrollBy({ left: 200, behavior: 'smooth' });
    }
  };

  const getTabIcon = (tab: OpenTab) => {
    if (tab.type === 'mega') {
      return <Sparkles className="w-3.5 h-3.5 text-amber-400 shrink-0" />;
    }
    if (tab.type === 'digest') {
      return <Radio className="w-3.5 h-3.5 text-emerald-400 shrink-0" />;
    }
    if (tab.type === 'core_doc') {
      return <Shield className="w-3.5 h-3.5 text-purple-400 shrink-0" />;
    }
    return <FileText className="w-3.5 h-3.5 text-sky-400 shrink-0" />;
  };

  const isDirectoryActive = !selectedReport && viewMode !== 'split';

  return (
    <div className="w-full bg-[#0d121c] border-b border-slate-800/90 flex items-center justify-between px-2 sm:px-4 select-none z-20">
      {/* Left: Directory / Catalog Pill Button */}
      <div className="flex items-center gap-1 shrink-0 py-1.5">
        <button
          onClick={() => {
            setSelectedReport(null);
            if (viewMode === 'tabs') {
              setViewMode('catalog');
            }
          }}
          className={`flex items-center gap-2 px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
            isDirectoryActive
              ? 'bg-sky-500/20 text-sky-300 border border-sky-500/40 shadow-sm'
              : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/50'
          }`}
          title="Browse All Files & Catalog"
        >
          <LayoutGrid className="w-3.5 h-3.5 text-sky-400" />
          <span>Directory</span>
          <span className="text-[10px] px-1.5 py-0.2 rounded-full bg-slate-800 text-slate-300 font-mono">
            {allDocuments.length || 153}
          </span>
        </button>

        {openTabs.length > 0 && (
          <div className="h-4 w-px bg-slate-800 mx-1 hidden sm:block" />
        )}
      </div>

      {/* Middle: Scrollable Open Tabs Bar */}
      {openTabs.length > 0 && (
        <div className="relative flex-1 flex items-center min-w-0 mx-2">
          {/* Scroll arrow buttons for overflow */}
          <button
            onClick={scrollLeft}
            className="hidden md:flex p-1 text-slate-500 hover:text-slate-300 rounded hover:bg-slate-800/50"
            title="Scroll tabs left"
          >
            <ChevronLeft className="w-3.5 h-3.5" />
          </button>

          <div
            ref={scrollRef}
            className="flex-1 flex items-center gap-1.5 overflow-x-auto no-scrollbar py-1.5 px-1"
          >
            {openTabs.map((tab) => {
              const isActive = selectedReport?.id === tab.id;
              const label = tab.type === 'mega'
                ? (tab.id.startsWith('0') ? `MEGA ${tab.id.slice(0, 2)}` : 'MEGA')
                : tab.reportNumber
                ? `#${tab.reportNumber}`
                : tab.id.slice(0, 10);

              return (
                <div
                  key={tab.id}
                  onClick={() => switchTab(tab.id)}
                  className={`group relative flex items-center gap-2 pl-3 pr-2 py-1.5 rounded-lg text-xs font-medium cursor-pointer border transition-all shrink-0 max-w-[220px] ${
                    isActive
                      ? 'bg-slate-800/90 text-slate-100 border-sky-500/40 shadow-sm'
                      : 'bg-slate-900/40 text-slate-400 hover:text-slate-200 hover:bg-slate-800/50 border-slate-800/60'
                  }`}
                  title={tab.title}
                >
                  {getTabIcon(tab)}

                  <span className="text-[10px] font-mono px-1 py-0.2 rounded bg-slate-800 text-sky-400 shrink-0">
                    {label}
                  </span>

                  <span className="truncate text-xs font-medium max-w-[110px]">
                    {tab.title}
                  </span>

                  <button
                    onClick={(e) => {
                      e.stopPropagation();
                      closeTab(tab.id);
                    }}
                    className="p-0.5 rounded text-slate-500 hover:text-slate-200 hover:bg-slate-700/60 transition-colors ml-0.5"
                    title="Close tab (Ctrl+W)"
                  >
                    <X className="w-3 h-3" />
                  </button>
                </div>
              );
            })}
          </div>

          <button
            onClick={scrollRight}
            className="hidden md:flex p-1 text-slate-500 hover:text-slate-300 rounded hover:bg-slate-800/50"
            title="Scroll tabs right"
          >
            <ChevronRight className="w-3.5 h-3.5" />
          </button>
        </div>
      )}

      {/* Right: View Mode Toggle & Close All */}
      <div className="flex items-center gap-1.5 shrink-0 py-1.5">
        {/* Dual Pane Comparison (Side-by-side 2 Reports) */}
        <button
          onClick={() => {
            if (viewMode === 'compare') {
              setViewMode('tabs');
            } else {
              openInCompareMode();
            }
          }}
          className={`flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-all ${
            viewMode === 'compare'
              ? 'bg-sky-500/20 text-sky-300 border border-sky-500/40 shadow-sm'
              : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/50 border border-transparent'
          }`}
          title="Compare 2 Reports Side-by-Side (Half screen 1 report, half another like VS Code)"
        >
          <ArrowLeftRight className="w-3.5 h-3.5 text-sky-400" />
          <span className="hidden sm:inline">Compare 2 Reports</span>
        </button>

        {/* Split View Toggle */}
        <button
          onClick={() => setViewMode(viewMode === 'split' ? 'tabs' : 'split')}
          className={`flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-medium transition-all ${
            viewMode === 'split'
              ? 'bg-indigo-500/20 text-indigo-300 border border-indigo-500/40'
              : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/50'
          }`}
          title="Toggle Split View (Side-by-side Directory & Document Preview)"
        >
          <Columns className="w-3.5 h-3.5" />
          <span className="hidden lg:inline">{viewMode === 'split' ? 'Split List' : 'Split List'}</span>
        </button>

        {openTabs.length > 1 && (
          <button
            onClick={closeAllTabs}
            className="p-1.5 rounded-lg text-slate-500 hover:text-slate-300 hover:bg-slate-800/50 transition-colors"
            title="Close All Tabs"
          >
            <Trash2 className="w-3.5 h-3.5" />
          </button>
        )}
      </div>
    </div>
  );
};
