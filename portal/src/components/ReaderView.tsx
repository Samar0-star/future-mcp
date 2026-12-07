import React, { useState, useEffect, useRef } from 'react';
import {
  Bookmark,
  BookmarkCheck,
  CheckCircle2,
  Circle,
  Volume2,
  Pause,
  Play,
  Maximize2,
  Minimize2,
  Share2,
  Printer,
  ArrowLeft,
  ArrowRight,
  Clock,
  FileText,
  Cpu,
  Shield,
  Calendar,
  List,
  Edit3,
  ExternalLink,
  ArrowLeftRight,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { MarkdownRenderer } from '../utils/markdownRenderer';
import { SpeechController } from '../utils/speech';
import { SectionItem } from '../types';

interface ReaderViewProps {
  isSplitView?: boolean;
}

export const ReaderView: React.FC<ReaderViewProps> = ({ isSplitView = false }) => {
  const {
    selectedReport,
    setSelectedReport,
    selectReportById,
    previousReport,
    nextReport,
    preferences,
    setFontFamily,
    setFontSize,
    setReadingWidth,
    userState,
    toggleBookmark,
    setReportReadStatus,
    setReportNote,
    setReportProgress,
    reports,
    openInCompareMode,
  } = useApp();

  // Speech TTS state
  const [isPlayingAudio, setIsPlayingAudio] = useState(false);
  const [isAudioPaused, setIsAudioPaused] = useState(false);
  const speechRef = useRef<SpeechController | null>(null);

  // Active section for TOC ScrollSpy
  const [activeSectionId, setActiveSectionId] = useState<string>('');
  const [isTocOpen, setIsTocOpen] = useState(!isSplitView);

  // Reading progress percentage
  const [scrollProgress, setScrollProgress] = useState(0);

  // Notes state
  const [isNotesOpen, setIsNotesOpen] = useState(false);
  const [noteContent, setNoteContent] = useState('');

  // Setup speech controller
  useEffect(() => {
    speechRef.current = new SpeechController((speaking, paused) => {
      setIsPlayingAudio(speaking);
      setIsAudioPaused(paused);
    });

    return () => {
      speechRef.current?.stop();
    };
  }, []);

  // Update note content when report changes
  useEffect(() => {
    if (selectedReport) {
      setNoteContent(userState.notes[selectedReport.id] || '');
      speechRef.current?.stop();
      setIsPlayingAudio(false);
      setIsAudioPaused(false);
    }
  }, [selectedReport?.id, userState.notes]);

  // ScrollSpy & Reading Progress
  useEffect(() => {
    const handleScroll = () => {
      const scrollY = window.scrollY;
      const totalHeight = document.documentElement.scrollHeight - window.innerHeight;
      if (totalHeight > 0) {
        const pct = Math.round((scrollY / totalHeight) * 100);
        setScrollProgress(pct);
        if (selectedReport) {
          setReportProgress(selectedReport.id, pct);
        }
      }

      // Check sections
      const headings = document.querySelectorAll('h1[id], h2[id], h3[id]');
      let currentActive = '';
      for (let i = 0; i < headings.length; i++) {
        const el = headings[i] as HTMLElement;
        const top = el.getBoundingClientRect().top;
        if (top <= 140) {
          currentActive = el.id;
        }
      }
      if (currentActive) {
        setActiveSectionId(currentActive);
      }
    };

    window.addEventListener('scroll', handleScroll, { passive: true });
    handleScroll();
    return () => window.removeEventListener('scroll', handleScroll);
  }, [selectedReport, setReportProgress]);

  if (!selectedReport) return null;

  const isBookmarked = userState.bookmarks.includes(selectedReport.id);
  const isCompleted = userState.readStatus[selectedReport.id] === 'completed';

  // Toggle audio
  const handleToggleAudio = () => {
    if (!speechRef.current) return;
    if (isPlayingAudio && !isAudioPaused) {
      speechRef.current.pause();
    } else if (isPlayingAudio && isAudioPaused) {
      speechRef.current.resume();
    } else if (selectedReport.content) {
      speechRef.current.speak(selectedReport.content);
    }
  };

  // Copy Markdown Link
  const handleCopyLink = () => {
    const link = `[${selectedReport.title}](${selectedReport.id})`;
    if (typeof navigator !== 'undefined' && navigator.clipboard) {
      navigator.clipboard.writeText(link);
      alert('Markdown reference link copied to clipboard!');
    }
  };

  // Print/Export
  const handlePrint = () => {
    if (typeof window !== 'undefined') {
      window.print();
    }
  };

  // Safely compute TOC sections
  const sections: SectionItem[] = React.useMemo(() => {
    if (selectedReport.sections && selectedReport.sections.length > 0) {
      return selectedReport.sections;
    }
    const content = selectedReport.content || '';
    if (!content) return [];
    const lines = content.split('\n');
    const result: SectionItem[] = [];
    for (const line of lines) {
      const match = line.match(/^(#{1,3})\s+(.*)$/);
      if (match) {
        const title = match[2].trim();
        const id = title
          .toLowerCase()
          .replace(/[^a-z0-9]+/g, '-')
          .replace(/^-|-$/g, '');
        result.push({
          level: match[1].length,
          title,
          id,
        });
      }
    }
    return result;
  }, [selectedReport]);

  // Full Landscape Widescreen layout - spans all over screen
  const widthClass = isSplitView
    ? 'w-full px-4 sm:px-6'
    : 'w-full max-w-[1920px] mx-auto px-4 sm:px-8 lg:px-12 xl:px-16';

  // Font family class
  const fontClass =
    preferences.fontFamily === 'serif'
      ? 'font-serif'
      : preferences.fontFamily === 'mono'
      ? 'font-mono'
      : 'font-sans';

  // Cross-referenced report objects
  const relatedReports = (selectedReport.relatedReportIds || [])
    .map((rid) => reports.find((r) => r.id.toLowerCase() === rid.toLowerCase()))
    .filter(Boolean);

  const isContentLoading = !selectedReport.content || selectedReport.content.length === 0;

  return (
    <div className={`relative min-h-screen py-6 transition-colors ${fontClass}`}>
      {/* Top Reading Progress Bar */}
      <div className="fixed top-14 left-0 right-0 z-20 h-1 bg-slate-800">
        <div
          className="h-full bg-sky-400 transition-all duration-150"
          style={{ width: `${scrollProgress}%` }}
        />
      </div>

      <div className={`${widthClass} flex gap-8 items-start`}>
        {/* Main Article Container */}
        <article className="flex-1 min-w-0 pb-16">
          {/* Top Bar: Back to Directory & Quick Navigation */}
          <div className="flex items-center justify-between mb-4">
            <button
              onClick={() => setSelectedReport(null)}
              className="flex items-center gap-1.5 text-xs font-medium text-slate-400 hover:text-sky-400 transition-colors py-1 px-2.5 rounded-lg bg-slate-900/60 hover:bg-slate-800 border border-slate-800"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              <span>Back to Directory</span>
            </button>
            <div className="flex items-center gap-2 text-xs font-mono text-slate-400">
              <span>Read: {scrollProgress}%</span>
              <span>•</span>
              <span>{selectedReport.wordCount.toLocaleString()} words</span>
            </div>
          </div>

          {/* Quick Action Toolbar */}
          <div className="mb-6 p-2 rounded-xl bg-slate-900/70 border border-slate-800 backdrop-blur-md flex flex-wrap items-center justify-between gap-2 shadow-sm">
            {/* Left Actions: Bookmark & Read Status */}
            <div className="flex items-center gap-1.5">
              <button
                onClick={() => toggleBookmark(selectedReport.id)}
                className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                  isBookmarked
                    ? 'bg-amber-500/20 text-amber-300 border border-amber-500/40'
                    : 'text-slate-400 hover:text-white hover:bg-slate-800/60'
                }`}
                title="Star / Bookmark Report"
              >
                {isBookmarked ? (
                  <BookmarkCheck className="w-4 h-4 text-amber-400" />
                ) : (
                  <Bookmark className="w-4 h-4" />
                )}
                <span>{isBookmarked ? 'Starred' : 'Bookmark'}</span>
              </button>

              <button
                onClick={() =>
                  setReportReadStatus(
                    selectedReport.id,
                    isCompleted ? 'unread' : 'completed'
                  )
                }
                className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                  isCompleted
                    ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40'
                    : 'text-slate-400 hover:text-white hover:bg-slate-800/60'
                }`}
                title="Mark as Read"
              >
                {isCompleted ? (
                  <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                ) : (
                  <Circle className="w-4 h-4" />
                )}
                <span>{isCompleted ? 'Completed' : 'Mark as Read'}</span>
              </button>

              {/* Text-to-speech audio button */}
              <div className="flex items-center gap-1 pl-2 border-l border-slate-800">
                <button
                  onClick={handleToggleAudio}
                  className={`flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-medium transition-all ${
                    isPlayingAudio
                      ? 'bg-sky-500/20 text-sky-300 border border-sky-500/40'
                      : 'text-slate-400 hover:text-white hover:bg-slate-800/60'
                  }`}
                  title="Listen Aloud (Speech Synthesis)"
                >
                  {isPlayingAudio && !isAudioPaused ? (
                    <>
                      <Pause className="w-3.5 h-3.5 text-sky-400" />
                      <span>Pause</span>
                    </>
                  ) : isPlayingAudio && isAudioPaused ? (
                    <>
                      <Play className="w-3.5 h-3.5 text-sky-400" />
                      <span>Resume</span>
                    </>
                  ) : (
                    <>
                      <Volume2 className="w-3.5 h-3.5" />
                      <span>Listen Aloud</span>
                    </>
                  )}
                </button>
              </div>
            </div>

            {/* Right Actions: Typography, Width, Print & Notes */}
            <div className="flex items-center gap-1">
              {/* Font Size controls */}
              <div className="flex items-center rounded-lg bg-slate-800/60 border border-slate-700/50 p-0.5 text-xs text-slate-300">
                <button
                  onClick={() => setFontSize((s) => Math.max(13, s - 1))}
                  className="px-2 py-1 rounded hover:bg-slate-700 font-bold"
                  title="Decrease Font Size"
                >
                  A-
                </button>
                <span className="px-1 text-[11px] font-mono text-slate-400">
                  {preferences.fontSize}px
                </span>
                <button
                  onClick={() => setFontSize((s) => Math.min(24, s + 1))}
                  className="px-2 py-1 rounded hover:bg-slate-700 font-bold"
                  title="Increase Font Size"
                >
                  A+
                </button>
              </div>

              {/* Font Family selector */}
              <div className="hidden sm:flex items-center rounded-lg bg-slate-800/60 border border-slate-700/50 p-0.5 text-xs">
                <button
                  onClick={() => setFontFamily('inter')}
                  className={`px-2 py-1 rounded transition-colors ${
                    preferences.fontFamily === 'inter'
                      ? 'bg-sky-500/20 text-sky-300 font-semibold'
                      : 'text-slate-400 hover:text-slate-200'
                  }`}
                  title="Clean Sans-serif font"
                >
                  Sans
                </button>
                <button
                  onClick={() => setFontFamily('serif')}
                  className={`px-2 py-1 rounded font-serif transition-colors ${
                    preferences.fontFamily === 'serif'
                      ? 'bg-sky-500/20 text-sky-300 font-semibold'
                      : 'text-slate-400 hover:text-slate-200'
                  }`}
                  title="Editorial Serif font"
                >
                  Serif
                </button>
                <button
                  onClick={() => setFontFamily('mono')}
                  className={`px-2 py-1 rounded font-mono transition-colors ${
                    preferences.fontFamily === 'mono'
                      ? 'bg-sky-500/20 text-sky-300 font-semibold'
                      : 'text-slate-400 hover:text-slate-200'
                  }`}
                  title="Technical Monospace font"
                >
                  Mono
                </button>
              </div>

              {/* Column Width */}
              {!isSplitView && (
                <button
                  onClick={() =>
                    setReadingWidth(
                      preferences.readingWidth === 'normal'
                        ? 'wide'
                        : preferences.readingWidth === 'wide'
                        ? 'fullscreen'
                        : 'normal'
                    )
                  }
                  className="p-1.5 rounded-lg bg-slate-800/60 hover:bg-slate-700 border border-slate-700/50 text-slate-300 transition-colors"
                  title={`Toggle Reading Width (Current: ${preferences.readingWidth})`}
                >
                  {preferences.readingWidth === 'fullscreen' ? (
                    <Minimize2 className="w-4 h-4" />
                  ) : (
                    <Maximize2 className="w-4 h-4" />
                  )}
                </button>
              )}

              {/* Share link */}
              <button
                onClick={handleCopyLink}
                className="p-1.5 rounded-lg bg-slate-800/60 hover:bg-slate-700 border border-slate-700/50 text-slate-300 transition-colors"
                title="Copy Markdown Reference"
              >
                <Share2 className="w-4 h-4" />
              </button>

              {/* Print */}
              <button
                onClick={handlePrint}
                className="p-1.5 rounded-lg bg-slate-800/60 hover:bg-slate-700 border border-slate-700/50 text-slate-300 transition-colors"
                title="Print Report"
              >
                <Printer className="w-4 h-4" />
              </button>

              {/* Split screen compare button */}
              {!isSplitView && (
                <button
                  onClick={() => openInCompareMode(selectedReport.id)}
                  className="p-1.5 rounded-lg bg-slate-800/60 hover:bg-slate-700 border border-slate-700/50 text-sky-400 hover:text-sky-300 transition-colors"
                  title="Split Screen: Compare side-by-side with another report (like VS Code)"
                >
                  <ArrowLeftRight className="w-4 h-4" />
                </button>
              )}

              {/* Table of Contents toggle */}
              {!isSplitView && sections.length > 0 && (
                <button
                  onClick={() => setIsTocOpen(!isTocOpen)}
                  className={`p-1.5 rounded-lg border transition-colors ${
                    isTocOpen
                      ? 'bg-sky-500/20 text-sky-300 border-sky-500/40'
                      : 'bg-slate-800/60 hover:bg-slate-700 border-slate-700/50 text-slate-300'
                  }`}
                  title={isTocOpen ? 'Hide Outline (Max Landscape Width)' : 'Show Outline'}
                >
                  <List className="w-4 h-4" />
                </button>
              )}

              {/* Notes toggle */}
              <button
                onClick={() => setIsNotesOpen((prev) => !prev)}
                className={`p-1.5 rounded-lg border transition-colors ${
                  isNotesOpen || noteContent
                    ? 'bg-indigo-500/20 text-indigo-300 border-indigo-500/40'
                    : 'bg-slate-800/60 hover:bg-slate-700 border-slate-700/50 text-slate-300'
                }`}
                title="Personal Research Notes"
              >
                <Edit3 className="w-4 h-4" />
              </button>
            </div>
          </div>

          {/* Research Notes Panel */}
          {isNotesOpen && (
            <div className="mb-6 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-md">
              <div className="flex items-center justify-between mb-2">
                <span className="text-xs font-mono font-bold uppercase tracking-wider text-slate-300 flex items-center gap-1.5">
                  <Edit3 className="w-3.5 h-3.5 text-sky-400" />
                  Personal Research Notes
                </span>
                <span className="text-[10px] text-slate-500 font-mono">Auto-saved</span>
              </div>
              <textarea
                value={noteContent}
                onChange={(e) => {
                  setNoteContent(e.target.value);
                  setReportNote(selectedReport.id, e.target.value);
                }}
                placeholder="Record notes, questions, or key takeaways for this report..."
                rows={4}
                className="w-full bg-slate-950 border border-slate-800 rounded-lg p-3 text-xs sm:text-sm text-slate-200 placeholder-slate-500 focus:outline-none focus:border-sky-500 font-mono resize-y"
              />
            </div>
          )}

          {/* Report Metadata Header */}
          <header className="mb-8 pb-6 border-b border-slate-800">
            {/* Badge & Domain */}
            <div className="flex flex-wrap items-center gap-2 mb-3">
              <span className={`px-2.5 py-0.5 rounded-md text-xs font-mono font-bold uppercase ${
                selectedReport.type === 'mega'
                  ? 'bg-amber-500/15 text-amber-300 border border-amber-500/40'
                  : 'bg-sky-500/15 text-sky-400 border border-sky-500/30'
              }`}>
                {selectedReport.type === 'mega'
                  ? `MEGA SYNTHESIS #${selectedReport.id.slice(0, 2)}`
                  : selectedReport.reportNumber
                  ? `REPORT #${selectedReport.reportNumber}`
                  : selectedReport.id}
              </span>
              <span className="px-2.5 py-0.5 rounded-md text-xs font-medium text-slate-300 bg-slate-800 border border-slate-700/60">
                {selectedReport.category}
              </span>
              {selectedReport.classification && (
                <span className="px-2.5 py-0.5 rounded-md text-xs font-mono text-slate-400 bg-slate-850 border border-slate-800 flex items-center gap-1">
                  <Shield className="w-3 h-3 text-slate-400" />
                  {selectedReport.classification}
                </span>
              )}
            </div>

            {/* Document Title */}
            <h1 className="text-2xl sm:text-3xl lg:text-4xl font-extrabold tracking-tight leading-tight text-slate-100 mb-4">
              {selectedReport.title}
            </h1>

            {/* Metadata Grid */}
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 py-3 px-4 rounded-xl bg-slate-900/50 border border-slate-800 text-xs font-mono text-slate-400">
              <div className="flex items-center gap-2">
                <Clock className="w-4 h-4 text-sky-400 shrink-0" />
                <div>
                  <div className="text-[10px] text-slate-500 uppercase">Read Time</div>
                  <div className="text-slate-200">{selectedReport.readingTimeMinutes} min</div>
                </div>
              </div>

              <div className="flex items-center gap-2">
                <FileText className="w-4 h-4 text-emerald-400 shrink-0" />
                <div>
                  <div className="text-[10px] text-slate-500 uppercase">Word Count</div>
                  <div className="text-slate-200">{selectedReport.wordCount.toLocaleString()} words</div>
                </div>
              </div>

              <div className="flex items-center gap-2">
                <Cpu className="w-4 h-4 text-purple-400 shrink-0" />
                <div>
                  <div className="text-[10px] text-slate-500 uppercase">Hardware</div>
                  <div className="text-slate-200 truncate" title={selectedReport.hardwareEnvelope || 'Local Workstation'}>
                    {selectedReport.hardwareEnvelope || 'local developer workstation'}
                  </div>
                </div>
              </div>

              <div className="flex items-center gap-2">
                <Calendar className="w-4 h-4 text-amber-400 shrink-0" />
                <div>
                  <div className="text-[10px] text-slate-500 uppercase">Date of Record</div>
                  <div className="text-slate-200">{selectedReport.date || 'Late 2026'}</div>
                </div>
              </div>
            </div>

            {/* Tags */}
            {selectedReport.tags && selectedReport.tags.length > 0 && (
              <div className="flex flex-wrap items-center gap-1.5 mt-4">
                {selectedReport.tags.map((t) => (
                  <span
                    key={t}
                    className="px-2 py-0.5 text-[11px] font-mono rounded bg-slate-800/80 text-slate-400 border border-slate-700/40"
                  >
                    #{t}
                  </span>
                ))}
              </div>
            )}
          </header>

          {/* Rendered Markdown Body */}
          <div
            className="prose prose-invert max-w-none text-slate-200 leading-relaxed transition-all"
            style={{ fontSize: `${preferences.fontSize}px` }}
          >
            {isContentLoading ? (
              <div className="space-y-4 py-8 animate-pulse">
                <div className="h-7 bg-slate-800 rounded-lg w-3/4"></div>
                <div className="h-4 bg-slate-800/60 rounded w-full"></div>
                <div className="h-4 bg-slate-800/60 rounded w-5/6"></div>
                <div className="h-4 bg-slate-800/60 rounded w-4/6"></div>
                <div className="h-40 bg-slate-800/40 rounded-xl w-full my-6"></div>
                <div className="h-4 bg-slate-800/60 rounded w-full"></div>
                <div className="h-4 bg-slate-800/60 rounded w-2/3"></div>
              </div>
            ) : (
              <MarkdownRenderer
                content={selectedReport.content}
                onReportClick={(rid) => selectReportById(rid)}
              />
            )}
          </div>

          {/* Connected Frontiers & Citations Section */}
          {relatedReports.length > 0 && (
            <section className="mt-12 pt-8 border-t border-slate-800">
              <div className="flex items-center gap-2 text-sm font-bold uppercase tracking-wider text-slate-300 mb-4">
                <ExternalLink className="w-4 h-4 text-sky-400" />
                <span>Connected Frontiers & Cross-Citations</span>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                {relatedReports.map((rel) => {
                  if (!rel) return null;
                  return (
                    <div
                      key={rel.id}
                      onClick={() => selectReportById(rel.id)}
                      className="p-3.5 rounded-xl bg-slate-900/50 hover:bg-slate-850 border border-slate-800 hover:border-sky-500/40 cursor-pointer transition-all group shadow-sm"
                    >
                      <div className="flex items-center justify-between gap-2 mb-1">
                        <span className="text-[10px] font-mono uppercase font-bold text-sky-400">
                          {rel.reportNumber ? `REPORT #${rel.reportNumber}` : rel.id}
                        </span>
                        <span className="text-[10px] font-mono text-slate-500">
                          {rel.readingTimeMinutes} min
                        </span>
                      </div>
                      <h4 className="text-xs font-semibold text-slate-200 group-hover:text-sky-300 line-clamp-2 transition-colors">
                        {rel.title}
                      </h4>
                    </div>
                  );
                })}
              </div>
            </section>
          )}

          {/* Footer Pagination: Previous Report / Next Report */}
          <footer className="mt-12 pt-8 border-t border-slate-800/80 flex flex-col sm:flex-row items-center justify-between gap-4">
            {previousReport ? (
              <button
                onClick={() => selectReportById(previousReport.id)}
                className="w-full sm:w-auto flex items-center gap-3 p-3 rounded-xl bg-slate-900/40 hover:bg-slate-800/60 border border-slate-800 hover:border-slate-700 text-left transition-all group"
              >
                <ArrowLeft className="w-4 h-4 text-slate-400 group-hover:text-sky-400 group-hover:-translate-x-1 transition-all" />
                <div>
                  <div className="text-[10px] font-mono uppercase text-slate-500">Previous Report</div>
                  <div className="text-xs font-semibold text-slate-200 group-hover:text-sky-300 line-clamp-1 max-w-xs">
                    {previousReport.title}
                  </div>
                </div>
              </button>
            ) : (
              <div />
            )}

            {nextReport ? (
              <button
                onClick={() => selectReportById(nextReport.id)}
                className="w-full sm:w-auto flex items-center gap-3 p-3 rounded-xl bg-slate-900/40 hover:bg-slate-800/60 border border-slate-800 hover:border-slate-700 text-right transition-all group justify-end"
              >
                <div>
                  <div className="text-[10px] font-mono uppercase text-slate-500">Next Report</div>
                  <div className="text-xs font-semibold text-slate-200 group-hover:text-sky-300 line-clamp-1 max-w-xs">
                    {nextReport.title}
                  </div>
                </div>
                <ArrowRight className="w-4 h-4 text-slate-400 group-hover:text-sky-400 group-hover:translate-x-1 transition-all" />
              </button>
            ) : (
              <div />
            )}
          </footer>
        </article>

        {/* Floating Table of Contents Sidebar (Desktop) */}
        {!isSplitView && isTocOpen && sections.length > 0 && (
          <aside className="hidden xl:block w-72 shrink-0 sticky top-24 max-h-[calc(100vh-8rem)] overflow-y-auto no-scrollbar pb-8">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <div className="flex items-center justify-between gap-2 mb-3 pb-2 border-b border-slate-800">
                <span className="text-xs font-mono font-bold uppercase tracking-wider text-slate-300 flex items-center gap-1.5">
                  <List className="w-3.5 h-3.5 text-sky-400" />
                  Outline ({sections.length})
                </span>
                <span className="text-[10px] text-slate-500 font-mono">{scrollProgress}%</span>
              </div>

              <nav className="space-y-1 text-xs">
                {sections.map((sec, idx) => {
                  const isActive = activeSectionId === sec.id;
                  const pl = sec.level === 1 ? 'pl-2' : sec.level === 2 ? 'pl-4' : 'pl-6';
                  return (
                    <a
                      key={`${sec.id}-${idx}`}
                      href={`#${sec.id}`}
                      className={`block py-1 rounded transition-colors truncate ${pl} ${
                        isActive
                          ? 'text-sky-400 font-semibold bg-sky-500/10'
                          : 'text-slate-400 hover:text-slate-200'
                      }`}
                      title={sec.title}
                    >
                      {sec.title}
                    </a>
                  );
                })}
              </nav>
            </div>
          </aside>
        )}
      </div>
    </div>
  );
};
