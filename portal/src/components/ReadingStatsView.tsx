import React from 'react';
import {
  BarChart3,
  BookOpen,
  CheckCircle2,
  Clock,
  Bookmark,
  Edit3,
  Layers,
  ArrowRight,
} from 'lucide-react';
import { useApp } from '../context/AppContext';

export const ReadingStatsView: React.FC = () => {
  const { reports, userState, selectReportById, categories } = useApp();

  const totalReports = reports.length || 118;
  const completedReports = reports.filter((r) => userState.readStatus[r.id] === 'completed');
  const starredReports = reports.filter((r) => userState.bookmarks.includes(r.id));

  // Compute words read
  let totalWordsRead = 0;
  reports.forEach((r) => {
    const progress = userState.readProgress[r.id] || 0;
    if (userState.readStatus[r.id] === 'completed') {
      totalWordsRead += r.wordCount;
    } else if (progress > 0) {
      totalWordsRead += Math.round((r.wordCount * progress) / 100);
    }
  });

  const totalCorpusWords = reports.reduce((acc, r) => acc + r.wordCount, 0);
  const completionPct = totalReports > 0 ? Math.round((completedReports.length / totalReports) * 100) : 0;
  const hoursRead = (totalWordsRead / (200 * 60)).toFixed(1);

  // Breakdown by category
  const domainBreakdown = categories.map((cat) => {
    const catReports = reports.filter((r) => r.category === cat);
    const catCompleted = catReports.filter((r) => userState.readStatus[r.id] === 'completed');
    const catPct = catReports.length > 0 ? Math.round((catCompleted.length / catReports.length) * 100) : 0;
    return {
      category: cat,
      total: catReports.length,
      completed: catCompleted.length,
      percent: catPct,
    };
  });

  // Notes list
  const notesEntries = Object.entries(userState.notes).filter(([, note]) => note && note.trim());

  return (
    <div className="flex-1 p-4 sm:p-6 lg:p-8 max-w-7xl mx-auto w-full">
      {/* Top Banner */}
      <div className="mb-8 pb-6 border-b border-slate-800">
        <div className="flex items-center gap-2.5 mb-2">
          <BarChart3 className="w-6 h-6 text-sky-400" />
          <h1 className="text-2xl sm:text-3xl font-extrabold text-slate-100 tracking-tight">
            Reading & Ingestion Analytics
          </h1>
        </div>
        <p className="text-xs sm:text-sm text-slate-400">
          Operator intellectual mastery across the 118+ Future OS frontier research corpus.
        </p>
      </div>

      {/* Metric Cards Grid */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        <div className="p-5 rounded-2xl bg-slate-900/50 border border-slate-800/80 shadow-md">
          <div className="flex items-center justify-between text-slate-400 mb-2">
            <span className="text-xs font-mono uppercase">Completed Reports</span>
            <CheckCircle2 className="w-4 h-4 text-emerald-400" />
          </div>
          <div className="text-2xl sm:text-3xl font-extrabold text-slate-100">
            {completedReports.length}{' '}
            <span className="text-xs font-normal text-slate-500">/ {totalReports}</span>
          </div>
          <div className="mt-2 text-xs text-emerald-400 font-mono">
            {completionPct}% Corpus Completion
          </div>
        </div>

        <div className="p-5 rounded-2xl bg-slate-900/50 border border-slate-800/80 shadow-md">
          <div className="flex items-center justify-between text-slate-400 mb-2">
            <span className="text-xs font-mono uppercase">Total Words Ingested</span>
            <BookOpen className="w-4 h-4 text-sky-400" />
          </div>
          <div className="text-2xl sm:text-3xl font-extrabold text-slate-100">
            {totalWordsRead.toLocaleString()}
          </div>
          <div className="mt-2 text-xs text-slate-500 font-mono">
            of {totalCorpusWords.toLocaleString()} total
          </div>
        </div>

        <div className="p-5 rounded-2xl bg-slate-900/50 border border-slate-800/80 shadow-md">
          <div className="flex items-center justify-between text-slate-400 mb-2">
            <span className="text-xs font-mono uppercase">Immersion Time</span>
            <Clock className="w-4 h-4 text-purple-400" />
          </div>
          <div className="text-2xl sm:text-3xl font-extrabold text-slate-100">
            {hoursRead} <span className="text-sm font-normal text-slate-400">hours</span>
          </div>
          <div className="mt-2 text-xs text-purple-400 font-mono">
            @ 200 WPM reading velocity
          </div>
        </div>

        <div className="p-5 rounded-2xl bg-slate-900/50 border border-slate-800/80 shadow-md">
          <div className="flex items-center justify-between text-slate-400 mb-2">
            <span className="text-xs font-mono uppercase">Starred & Notes</span>
            <Bookmark className="w-4 h-4 text-amber-400" />
          </div>
          <div className="text-2xl sm:text-3xl font-extrabold text-slate-100">
            {starredReports.length}{' '}
            <span className="text-sm font-normal text-slate-400">starred</span>
          </div>
          <div className="mt-2 text-xs text-amber-400 font-mono">
            {notesEntries.length} personal notes saved
          </div>
        </div>
      </div>

      {/* Frontier Domain Breakdown */}
      <section className="mb-10">
        <div className="flex items-center gap-2 mb-4">
          <Layers className="w-4 h-4 text-sky-400" />
          <h2 className="text-lg font-bold text-slate-100">Frontier Domain Breakdown</h2>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {domainBreakdown.map((item) => (
            <div
              key={item.category}
              className="p-4 rounded-xl bg-slate-900/40 border border-slate-800/80 shadow-sm"
            >
              <div className="flex items-center justify-between text-xs font-medium mb-1.5">
                <span className="text-slate-200 truncate pr-2">{item.category}</span>
                <span className="font-mono text-slate-400 shrink-0">
                  {item.completed} / {item.total} ({item.percent}%)
                </span>
              </div>
              <div className="w-full bg-slate-800 rounded-full h-2 overflow-hidden">
                <div
                  className="bg-gradient-to-r from-sky-400 to-indigo-500 h-full transition-all duration-300"
                  style={{ width: `${item.percent}%` }}
                />
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Starred Reports & Personal Notes Two Column */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Starred */}
        <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800">
          <div className="flex items-center gap-2 mb-4 text-sm font-bold text-amber-300 uppercase tracking-wider font-mono">
            <Bookmark className="w-4 h-4 text-amber-400" />
            <span>Starred Frontiers ({starredReports.length})</span>
          </div>
          {starredReports.length === 0 ? (
            <p className="text-xs text-slate-500 py-6 text-center">
              No reports bookmarked yet. Click the bookmark icon on any report to save it here.
            </p>
          ) : (
            <div className="space-y-2 max-h-80 overflow-y-auto pr-1">
              {starredReports.map((r) => (
                <div
                  key={r.id}
                  onClick={() => selectReportById(r.id)}
                  className="p-3 rounded-xl bg-slate-900/80 hover:bg-slate-800/80 border border-slate-800 hover:border-amber-500/40 cursor-pointer transition-all flex items-center justify-between gap-3 group"
                >
                  <div className="min-w-0">
                    <span className="text-[10px] font-mono text-amber-400 uppercase">
                      {r.reportNumber ? `REPORT #${r.reportNumber}` : r.id}
                    </span>
                    <h4 className="text-xs font-semibold text-slate-200 group-hover:text-amber-300 line-clamp-1">
                      {r.title}
                    </h4>
                  </div>
                  <ArrowRight className="w-4 h-4 text-slate-500 group-hover:text-amber-300 shrink-0 group-hover:translate-x-0.5 transition-transform" />
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Research Notes */}
        <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800">
          <div className="flex items-center gap-2 mb-4 text-sm font-bold text-indigo-300 uppercase tracking-wider font-mono">
            <Edit3 className="w-4 h-4 text-indigo-400" />
            <span>Operator Research Notes ({notesEntries.length})</span>
          </div>
          {notesEntries.length === 0 ? (
            <p className="text-xs text-slate-500 py-6 text-center">
              No notes recorded yet. Use the notes button in the reading view to capture insights.
            </p>
          ) : (
            <div className="space-y-3 max-h-80 overflow-y-auto pr-1">
              {notesEntries.map(([rid, note]) => {
                const report = reports.find((r) => r.id === rid);
                return (
                  <div
                    key={rid}
                    onClick={() => selectReportById(rid)}
                    className="p-3 rounded-xl bg-slate-900/80 hover:bg-slate-800/80 border border-slate-800 hover:border-indigo-500/40 cursor-pointer transition-all"
                  >
                    <div className="text-[10px] font-mono text-indigo-400 uppercase mb-1">
                      {report?.title || rid}
                    </div>
                    <p className="text-xs font-mono text-slate-300 line-clamp-2 italic bg-slate-950/60 p-2 rounded">
                      "{note}"
                    </p>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
