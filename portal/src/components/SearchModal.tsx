import React, { useState, useEffect, useRef } from 'react';
import { Search, X, Clock, Layers, CornerDownLeft } from 'lucide-react';
import { useApp } from '../context/AppContext';
import { fuzzySearch, SearchMatch } from '../utils/fuzzySearch';
import { ReportItem } from '../types';

export const SearchModal: React.FC = () => {
  const {
    isSearchModalOpen,
    setIsSearchModalOpen,
    allDocuments,
    selectReportById,
  } = useApp();

  const [query, setQuery] = useState('');
  const [filterType, setFilterType] = useState<'all' | 'report' | 'digest' | 'core_doc'>('all');
  const [selectedIndex, setSelectedIndex] = useState(0);
  const inputRef = useRef<HTMLInputElement>(null);
  const listRef = useRef<HTMLDivElement>(null);

  // Focus input when opened
  useEffect(() => {
    if (isSearchModalOpen) {
      setTimeout(() => {
        inputRef.current?.focus();
      }, 50);
      setSelectedIndex(0);
    } else {
      setQuery('');
    }
  }, [isSearchModalOpen]);

  // Filter corpus by type
  const targetCorpus = React.useMemo(() => {
    if (filterType === 'all') return allDocuments;
    return allDocuments.filter((d) => (d.type || 'report') === filterType);
  }, [allDocuments, filterType]);

  // Matches from fuzzy search
  const matches: SearchMatch[] = React.useMemo(() => {
    return fuzzySearch(targetCorpus, query, 40);
  }, [targetCorpus, query]);

  // Handle keyboard navigation
  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      setSelectedIndex((prev) => (matches.length > 0 ? (prev + 1) % matches.length : 0));
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      setSelectedIndex((prev) => (matches.length > 0 ? (prev - 1 + matches.length) % matches.length : 0));
    } else if (e.key === 'Enter') {
      e.preventDefault();
      if (matches[selectedIndex]) {
        handleSelect(matches[selectedIndex].report);
      }
    } else if (e.key === 'Escape') {
      e.preventDefault();
      setIsSearchModalOpen(false);
    }
  };

  const handleSelect = (report: ReportItem) => {
    selectReportById(report.id);
    setIsSearchModalOpen(false);
  };

  if (!isSearchModalOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-16 sm:pt-24 px-4 bg-black/75 backdrop-blur-sm animate-in fade-in duration-150">
      <div
        className="relative w-full max-w-2xl bg-slate-900 border border-slate-700/80 rounded-xl shadow-2xl overflow-hidden flex flex-col max-h-[80vh]"
        onClick={(e) => e.stopPropagation()}
        onKeyDown={handleKeyDown}
      >
        {/* Search Input Bar */}
        <div className="flex items-center gap-3 px-4 py-3.5 border-b border-slate-800 bg-slate-900/90">
          <Search className="w-5 h-5 text-sky-400 shrink-0" />
          <input
            ref={inputRef}
            type="text"
            value={query}
            onChange={(e) => {
              setQuery(e.target.value);
              setSelectedIndex(0);
            }}
            placeholder="Search 118+ reports, equations, keywords, hardware..."
            className="w-full bg-transparent text-sm sm:text-base text-slate-100 placeholder-slate-500 focus:outline-none"
          />
          {query && (
            <button
              onClick={() => setQuery('')}
              className="p-1 text-slate-400 hover:text-slate-200"
              title="Clear input"
            >
              <X className="w-4 h-4" />
            </button>
          )}
          <button
            onClick={() => setIsSearchModalOpen(false)}
            className="px-1.5 py-0.5 text-xs font-mono text-slate-400 hover:text-white bg-slate-800 rounded border border-slate-700"
          >
            ESC
          </button>
        </div>

        {/* Filter Pills */}
        <div className="flex items-center gap-2 px-4 py-2 border-b border-slate-800/80 bg-slate-950/40 text-xs overflow-x-auto no-scrollbar">
          <span className="text-slate-500 font-mono text-[11px] uppercase tracking-wider">Type:</span>
          <button
            onClick={() => setFilterType('all')}
            className={`px-2 py-0.5 rounded-full transition-colors ${
              filterType === 'all'
                ? 'bg-sky-500 text-white font-semibold'
                : 'text-slate-400 hover:text-white hover:bg-slate-800'
            }`}
          >
            All Corpus ({allDocuments.length})
          </button>
          <button
            onClick={() => setFilterType('report')}
            className={`px-2 py-0.5 rounded-full transition-colors ${
              filterType === 'report'
                ? 'bg-sky-500 text-white font-semibold'
                : 'text-slate-400 hover:text-white hover:bg-slate-800'
            }`}
          >
            Reports
          </button>
          <button
            onClick={() => setFilterType('digest')}
            className={`px-2 py-0.5 rounded-full transition-colors ${
              filterType === 'digest'
                ? 'bg-emerald-500 text-white font-semibold'
                : 'text-slate-400 hover:text-white hover:bg-slate-800'
            }`}
          >
            Nightly Radar
          </button>
          <button
            onClick={() => setFilterType('core_doc')}
            className={`px-2 py-0.5 rounded-full transition-colors ${
              filterType === 'core_doc'
                ? 'bg-indigo-500 text-white font-semibold'
                : 'text-slate-400 hover:text-white hover:bg-slate-800'
            }`}
          >
            Core Strategy
          </button>
        </div>

        {/* Results List */}
        <div ref={listRef} className="overflow-y-auto p-2 divide-y divide-slate-800/50 flex-1">
          {matches.length === 0 ? (
            <div className="p-8 text-center text-slate-500">
              <p className="text-sm">No frontier reports found matching "{query}"</p>
              <p className="text-xs text-slate-600 mt-1">
                Try searching for "Ultron", "BCI", "Fusion", "Quantum", or report numbers like "105".
              </p>
            </div>
          ) : (
            matches.map((item, idx) => {
              const isSelected = idx === selectedIndex;
              return (
                <div
                  key={item.report.id}
                  onClick={() => handleSelect(item.report)}
                  onMouseEnter={() => setSelectedIndex(idx)}
                  className={`p-3 rounded-lg cursor-pointer transition-colors ${
                    isSelected ? 'bg-sky-950/40 border border-sky-500/30' : 'hover:bg-slate-800/40'
                  }`}
                >
                  <div className="flex items-center justify-between gap-2 mb-1">
                    <div className="flex items-center gap-2">
                      <span className="px-1.5 py-0.5 text-[10px] font-mono font-bold uppercase rounded bg-sky-500/20 text-sky-400 border border-sky-500/30">
                        {item.report.reportNumber ? `REPORT #${item.report.reportNumber}` : item.report.id}
                      </span>
                      <span className="text-[11px] text-slate-400 font-mono flex items-center gap-1">
                        <Layers className="w-3 h-3 text-slate-500" />
                        {item.report.category}
                      </span>
                    </div>
                    <div className="flex items-center gap-2 text-[11px] text-slate-400 font-mono">
                      <span className="flex items-center gap-1">
                        <Clock className="w-3 h-3 text-slate-500" />
                        {item.report.readingTimeMinutes} min
                      </span>
                      {isSelected && (
                        <span className="hidden sm:inline-flex items-center text-sky-400 text-xs">
                          <CornerDownLeft className="w-3.5 h-3.5 ml-1" />
                        </span>
                      )}
                    </div>
                  </div>

                  <h4
                    className="text-sm font-semibold text-slate-100 line-clamp-1"
                    dangerouslySetInnerHTML={{ __html: item.highlightTitle }}
                  />

                  {item.highlightSnippet && (
                    <p
                      className="text-xs text-slate-400 mt-1 line-clamp-2 leading-relaxed"
                      dangerouslySetInnerHTML={{ __html: item.highlightSnippet }}
                    />
                  )}
                </div>
              );
            })
          )}
        </div>

        {/* Footer shortcuts hint */}
        <div className="px-4 py-2 bg-slate-950 border-t border-slate-800 flex items-center justify-between text-[11px] font-mono text-slate-500">
          <div className="flex items-center gap-3">
            <span>↑↓ Navigate</span>
            <span>↵ Select</span>
            <span>ESC Close</span>
          </div>
          <span>{matches.length} Results</span>
        </div>
      </div>
    </div>
  );
};
