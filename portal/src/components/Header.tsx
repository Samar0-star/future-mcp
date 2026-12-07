import React from 'react';
import {
  Search,
  BookOpen,
  Radio,
  FileText,
  BarChart3,
  Moon,
  Sun,
  Coffee,
  Share2,
  Sparkles,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { TabKey, ThemeMode } from '../types';

export const Header: React.FC = () => {
  const {
    activeTab,
    setActiveTab,
    setSelectedReport,
    setIsSearchModalOpen,
    preferences,
    setTheme,
    megaReports,
    reports,
    digests,
    coreDocs,
    allDocuments,
    setViewMode,
  } = useApp();

  const handleTabClick = (tab: TabKey) => {
    setActiveTab(tab);
    setSelectedReport(null);
    setViewMode('tabs');
  };

  const themeOptions: { id: ThemeMode; label: string; icon: React.ReactNode }[] = [
    { id: 'dark', label: 'Dark', icon: <Moon className="w-3.5 h-3.5" /> },
    { id: 'light', label: 'Light', icon: <Sun className="w-3.5 h-3.5" /> },
    { id: 'sepia', label: 'Sepia', icon: <Coffee className="w-3.5 h-3.5" /> },
  ];

  return (
    <header className="sticky top-0 z-30 w-full backdrop-blur-md bg-opacity-95 border-b border-slate-800 bg-[#090d16] transition-colors">
      <div className="w-full px-4 sm:px-8 lg:px-12 h-14 flex items-center justify-between gap-3 sm:gap-4">
        {/* Brand Logo & Title */}
        <div
          onClick={() => handleTabClick('all')}
          className="flex items-center gap-2.5 cursor-pointer shrink-0 select-none group"
        >
          <div className="w-7 h-7 rounded-lg bg-sky-500/20 border border-sky-500/40 flex items-center justify-center shadow-sm">
            <BookOpen className="w-4 h-4 text-sky-400" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="font-bold tracking-tight text-sm text-slate-100">
                Future OS Reader
              </span>
              <span className="text-[10px] font-mono px-1.5 py-0.2 rounded bg-slate-800 text-slate-400 border border-slate-700/60">
                {allDocuments.length || 163} Docs
              </span>
            </div>
          </div>
        </div>

        {/* Center: Main Section Tabs */}
        <nav className="flex items-center gap-1 overflow-x-auto no-scrollbar py-1">
          <button
            onClick={() => handleTabClick('mega')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
              activeTab === 'mega'
                ? 'bg-amber-500/15 text-amber-300 border border-amber-500/40 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-850'
            }`}
          >
            <Sparkles className="w-3.5 h-3.5 text-amber-400" />
            <span>Mega Synthesis</span>
            <span className="text-[10px] px-1.5 py-0.2 rounded-full bg-slate-800 text-amber-400 font-mono font-bold">
              {megaReports.length || 5}
            </span>
          </button>

          <button
            onClick={() => handleTabClick('all')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
              activeTab === 'all'
                ? 'bg-slate-800 text-slate-100 border border-slate-700 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-850'
            }`}
          >
            <BookOpen className="w-3.5 h-3.5 text-sky-400" />
            <span>Reports</span>
            <span className="text-[10px] px-1.5 py-0.2 rounded-full bg-slate-800 text-slate-400 font-mono">
              {reports.length || 118}
            </span>
          </button>

          <button
            onClick={() => handleTabClick('radar')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
              activeTab === 'radar'
                ? 'bg-slate-800 text-slate-100 border border-slate-700 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-850'
            }`}
          >
            <Radio className="w-3.5 h-3.5 text-emerald-400" />
            <span>Radar</span>
            <span className="text-[10px] px-1.5 py-0.2 rounded-full bg-slate-800 text-slate-400 font-mono">
              {digests.length || 17}
            </span>
          </button>

          <button
            onClick={() => handleTabClick('core')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
              activeTab === 'core'
                ? 'bg-slate-800 text-slate-100 border border-slate-700 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-850'
            }`}
          >
            <FileText className="w-3.5 h-3.5 text-purple-400" />
            <span>Strategy</span>
            <span className="text-[10px] px-1.5 py-0.2 rounded-full bg-slate-800 text-slate-400 font-mono">
              {coreDocs.length || 18}
            </span>
          </button>

          <button
            onClick={() => handleTabClick('graph')}
            className={`hidden sm:flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
              activeTab === 'graph'
                ? 'bg-slate-800 text-slate-100 border border-slate-700 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-850'
            }`}
          >
            <Share2 className="w-3.5 h-3.5 text-amber-400" />
            <span>Graph</span>
          </button>

          <button
            onClick={() => handleTabClick('stats')}
            className={`hidden sm:flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
              activeTab === 'stats'
                ? 'bg-slate-800 text-slate-100 border border-slate-700 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-850'
            }`}
          >
            <BarChart3 className="w-3.5 h-3.5 text-cyan-400" />
            <span>Stats</span>
          </button>
        </nav>

        {/* Right: Quick Search Button & Theme Selector */}
        <div className="flex items-center gap-2 shrink-0">
          {/* Quick Search Button */}
          <button
            onClick={() => setIsSearchModalOpen(true)}
            className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-slate-850 hover:bg-slate-800 text-slate-300 border border-slate-800 hover:border-slate-700 text-xs transition-all"
            title="Search all reports (Cmd+K)"
          >
            <Search className="w-3.5 h-3.5 text-slate-400" />
            <span className="hidden md:inline">Search...</span>
            <kbd className="hidden md:inline-block px-1.5 py-0.5 text-[10px] font-mono bg-slate-800 text-slate-400 rounded border border-slate-700/60">
              ⌘K
            </kbd>
          </button>

          {/* Theme Switcher */}
          <div className="flex items-center bg-slate-850 border border-slate-800 rounded-lg p-0.5">
            {themeOptions.map((opt) => (
              <button
                key={opt.id}
                onClick={() => setTheme(opt.id)}
                className={`p-1.5 rounded-md text-xs transition-all ${
                  preferences.theme === opt.id
                    ? 'bg-slate-700 text-slate-100 shadow-sm'
                    : 'text-slate-400 hover:text-slate-200'
                }`}
                title={`Switch to ${opt.label} Mode`}
              >
                {opt.icon}
              </button>
            ))}
          </div>
        </div>
      </div>
    </header>
  );
};
