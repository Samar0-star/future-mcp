import React, { useState } from 'react';
import {
  Filter,
  ChevronLeft,
  ChevronRight,
  BookMarked,
  CheckCircle2,
  Clock,
  Layers,
  Tag,
  ArrowUpDown,
  Search,
  X,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { SortOption } from '../types';

export const Sidebar: React.FC = () => {
  const {
    reports,
    allDocuments,
    activeTab,
    selectedCategory,
    setSelectedCategory,
    selectedTag,
    setSelectedTag,
    sortOption,
    setSortOption,
    statusFilter,
    setStatusFilter,
    categories,
    tags,
    searchQuery,
    setSearchQuery,
    userState,
  } = useApp();

  const [collapsed, setCollapsed] = useState(false);

  // Compute status counts
  const starredCount = userState.bookmarks.length;
  const completedCount = Object.values(userState.readStatus).filter((s) => s === 'completed').length;
  const readingCount = Object.values(userState.readStatus).filter((s) => s === 'reading').length;
  const totalCount = allDocuments.length || 163;

  // Category counts
  const categoryCounts = React.useMemo(() => {
    const counts: Record<string, number> = {};
    for (const r of allDocuments) {
      counts[r.category] = (counts[r.category] || 0) + 1;
    }
    return counts;
  }, [allDocuments]);

  // Don't show sidebar category filters on graph/stats tabs
  if (activeTab === 'graph' || activeTab === 'stats') {
    return null;
  }

  if (collapsed) {
    return (
      <aside className="w-12 shrink-0 border-r border-slate-800/80 bg-slate-900/40 p-2 flex flex-col items-center gap-4 transition-all">
        <button
          onClick={() => setCollapsed(false)}
          aria-label="Expand sidebar"
          className="p-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition-colors"
          title="Expand Filters"
        >
          <ChevronRight className="w-4 h-4" />
        </button>
        <div className="writing-vertical text-xs font-mono tracking-widest text-slate-500 uppercase rotate-180 my-4 select-none">
          FILTERS & DOMAINS
        </div>
      </aside>
    );
  }

  return (
    <aside className="w-72 shrink-0 border-r border-slate-800/80 bg-slate-900/30 p-4 flex flex-col gap-5 overflow-y-auto max-h-[calc(100vh-4rem)] transition-all">
      {/* Sidebar Header & Collapse Toggle */}
      <div className="flex items-center justify-between border-b border-slate-800/80 pb-3">
        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-300">
          <Filter className="w-4 h-4 text-sky-400" />
          <span>Filters & Domains</span>
        </div>
        <button
          onClick={() => setCollapsed(true)}
          aria-label="Collapse sidebar"
          className="p-1 rounded-md text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
          title="Collapse Sidebar"
        >
          <ChevronLeft className="w-4 h-4" />
        </button>
      </div>

      {/* Quick Search inside Sidebar */}
      <div className="relative">
        <Search className="w-3.5 h-3.5 absolute left-3 top-2.5 text-slate-400" />
        <input
          type="text"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          placeholder="Filter current view..."
          className="w-full bg-slate-800/70 border border-slate-700/60 rounded-lg pl-8 pr-7 py-1.5 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-sky-500 transition-colors"
        />
        {searchQuery && (
          <button
            onClick={() => setSearchQuery('')}
            aria-label="Clear filter search"
            className="absolute right-2.5 top-2.5 text-slate-400 hover:text-slate-200"
          >
            <X className="w-3.5 h-3.5" />
          </button>
        )}
      </div>

      {/* Reading Status Badges Filter */}
      <div>
        <label className="block text-[11px] font-mono uppercase tracking-wider text-slate-400 mb-2">
          Reading Status
        </label>
        <div className="grid grid-cols-2 gap-1.5 text-xs">
          <button
            onClick={() => setStatusFilter('all')}
            className={`flex items-center justify-between px-2.5 py-1.5 rounded-lg border transition-all ${
              statusFilter === 'all'
                ? 'bg-sky-500/20 text-sky-300 border-sky-500/40 font-semibold'
                : 'bg-slate-800/40 text-slate-400 border-slate-800 hover:bg-slate-800'
            }`}
          >
            <span>All</span>
            <span className="text-[10px] font-mono text-slate-500">{totalCount}</span>
          </button>

          <button
            onClick={() => setStatusFilter('starred')}
            className={`flex items-center justify-between px-2.5 py-1.5 rounded-lg border transition-all ${
              statusFilter === 'starred'
                ? 'bg-amber-500/20 text-amber-300 border-amber-500/40 font-semibold'
                : 'bg-slate-800/40 text-slate-400 border-slate-800 hover:bg-slate-800'
            }`}
          >
            <span className="flex items-center gap-1">
              <BookMarked className="w-3 h-3 text-amber-400" />
              Starred
            </span>
            <span className="text-[10px] font-mono text-slate-500">{starredCount}</span>
          </button>

          <button
            onClick={() => setStatusFilter('reading')}
            className={`flex items-center justify-between px-2.5 py-1.5 rounded-lg border transition-all ${
              statusFilter === 'reading'
                ? 'bg-purple-500/20 text-purple-300 border-purple-500/40 font-semibold'
                : 'bg-slate-800/40 text-slate-400 border-slate-800 hover:bg-slate-800'
            }`}
          >
            <span className="flex items-center gap-1">
              <Clock className="w-3 h-3 text-purple-400" />
              Reading
            </span>
            <span className="text-[10px] font-mono text-slate-500">{readingCount}</span>
          </button>

          <button
            onClick={() => setStatusFilter('completed')}
            className={`flex items-center justify-between px-2.5 py-1.5 rounded-lg border transition-all ${
              statusFilter === 'completed'
                ? 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40 font-semibold'
                : 'bg-slate-800/40 text-slate-400 border-slate-800 hover:bg-slate-800'
            }`}
          >
            <span className="flex items-center gap-1">
              <CheckCircle2 className="w-3 h-3 text-emerald-400" />
              Read
            </span>
            <span className="text-[10px] font-mono text-slate-500">{completedCount}</span>
          </button>
        </div>
      </div>

      {/* Sort Option Selector */}
      <div>
        <label className="flex items-center gap-1.5 text-[11px] font-mono uppercase tracking-wider text-slate-400 mb-2">
          <ArrowUpDown className="w-3 h-3 text-sky-400" />
          <span>Sort Order</span>
        </label>
        <select
          value={sortOption}
          onChange={(e) => setSortOption(e.target.value as SortOption)}
          aria-label="Sort reports"
          className="w-full bg-slate-800/70 border border-slate-700/60 rounded-lg px-2.5 py-1.5 text-xs text-slate-200 focus:outline-none focus:border-sky-500"
        >
          <option value="number">Report # (Sequential)</option>
          <option value="date">Date of Record (Latest First)</option>
          <option value="time">Reading Time (Shortest First)</option>
          <option value="title">Title (Alphabetical)</option>
        </select>
      </div>

      {/* Domain Categories */}
      {categories.length > 0 && (
        <div>
          <div className="flex items-center justify-between mb-2">
            <label className="flex items-center gap-1.5 text-[11px] font-mono uppercase tracking-wider text-slate-400">
              <Layers className="w-3 h-3 text-sky-400" />
              <span>Frontier Domains</span>
            </label>
            {selectedCategory !== 'all' && (
              <button
                onClick={() => setSelectedCategory('all')}
                className="text-[10px] text-sky-400 hover:underline"
              >
                Reset
              </button>
            )}
          </div>
          <div className="space-y-1">
            <button
              onClick={() => setSelectedCategory('all')}
              className={`w-full flex items-center justify-between px-2.5 py-1.5 rounded-lg text-xs text-left transition-colors ${
                selectedCategory === 'all'
                  ? 'bg-sky-500/20 text-sky-300 font-semibold'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <span>All Domains</span>
              <span className="text-[10px] font-mono opacity-60">{reports.length}</span>
            </button>
            {categories.map((cat) => (
              <button
                key={cat}
                onClick={() => setSelectedCategory(cat)}
                className={`w-full flex items-center justify-between px-2.5 py-1.5 rounded-lg text-xs text-left transition-colors truncate ${
                  selectedCategory === cat
                    ? 'bg-sky-500/20 text-sky-300 font-semibold'
                    : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
                }`}
                title={cat}
              >
                <span className="truncate pr-2">{cat}</span>
                <span className="text-[10px] font-mono opacity-60 shrink-0">
                  {categoryCounts[cat] || 0}
                </span>
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Popular Tags Filter */}
      {tags.length > 0 && (
        <div>
          <div className="flex items-center justify-between mb-2">
            <label className="flex items-center gap-1.5 text-[11px] font-mono uppercase tracking-wider text-slate-400">
              <Tag className="w-3 h-3 text-sky-400" />
              <span>Keywords & Tags</span>
            </label>
            {selectedTag !== 'all' && (
              <button
                onClick={() => setSelectedTag('all')}
                className="text-[10px] text-sky-400 hover:underline"
              >
                Reset
              </button>
            )}
          </div>
          <div className="flex flex-wrap gap-1 max-h-36 overflow-y-auto p-0.5">
            {tags.slice(0, 25).map((t) => (
              <button
                key={t}
                onClick={() => setSelectedTag(selectedTag === t ? 'all' : t)}
                className={`px-2 py-0.5 rounded-md text-[11px] transition-colors ${
                  selectedTag === t
                    ? 'bg-sky-500 text-white font-semibold shadow-sm'
                    : 'bg-slate-800/70 text-slate-400 hover:bg-slate-700/80 hover:text-slate-200'
                }`}
              >
                #{t}
              </button>
            ))}
          </div>
        </div>
      )}
    </aside>
  );
};
