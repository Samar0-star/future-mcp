import React, { Component, ErrorInfo, ReactNode } from 'react';
import { AppProvider, useApp } from './context/AppContext';
import { Header } from './components/Header';
import { TabBar } from './components/TabBar';
import { Sidebar } from './components/Sidebar';
import { ReportGrid } from './components/ReportGrid';
import { ReaderView } from './components/ReaderView';
import { DualReaderView } from './components/DualReaderView';
import { SearchModal } from './components/SearchModal';
import { KnowledgeGraphView } from './components/KnowledgeGraphView';
import { ReadingStatsView } from './components/ReadingStatsView';
import { FileText } from 'lucide-react';

interface ErrorBoundaryProps {
  children: ReactNode;
}

interface ErrorBoundaryState {
  hasError: boolean;
  error: Error | null;
}

class ErrorBoundary extends Component<ErrorBoundaryProps, ErrorBoundaryState> {
  constructor(props: ErrorBoundaryProps) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error: Error): ErrorBoundaryState {
    return { hasError: true, error };
  }

  componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('Portal ErrorBoundary caught error:', error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen flex items-center justify-center bg-slate-950 p-6 text-slate-200">
          <div className="max-w-md p-6 rounded-2xl bg-slate-900 border border-slate-800 text-center shadow-xl">
            <h2 className="text-lg font-bold text-red-400 mb-2">Rendering Error</h2>
            <p className="text-xs text-slate-400 mb-4 leading-relaxed">
              {this.state.error?.message || 'An unexpected rendering error occurred.'}
            </p>
            <button
              onClick={() => {
                this.setState({ hasError: false, error: null });
                window.location.reload();
              }}
              className="px-4 py-2 rounded-lg bg-sky-500 hover:bg-sky-400 text-slate-950 font-bold text-xs transition-colors"
            >
              Reload Portal
            </button>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}

const MainContent: React.FC = () => {
  const { selectedReport, activeTab, viewMode } = useApp();

  return (
    <div className="flex-1 flex flex-col min-h-screen bg-[#070a12] text-slate-100">
      <Header />
      <TabBar />

      <main className="flex-1 flex overflow-x-hidden">
        {activeTab === 'graph' ? (
          <KnowledgeGraphView />
        ) : activeTab === 'stats' ? (
          <ReadingStatsView />
        ) : viewMode === 'compare' ? (
          /* Side-by-Side Dual Analysis (Half screen 1 report, half screen another) */
          <DualReaderView />
        ) : viewMode === 'split' ? (
          /* Split View: Left file browser + Right live reader preview */
          <div className="flex-1 flex flex-col md:flex-row w-full h-[calc(100vh-7rem)] overflow-hidden">
            <Sidebar />
            <ReportGrid isSplitView={true} />
            <div className="flex-1 overflow-y-auto bg-[#070a12]">
              {selectedReport ? (
                <ReaderView isSplitView={true} />
              ) : (
                <div className="flex-1 h-full flex flex-col items-center justify-center p-12 text-center text-slate-500">
                  <FileText className="w-12 h-12 text-slate-700 mb-3" />
                  <h3 className="text-sm font-semibold text-slate-300">No document selected</h3>
                  <p className="text-xs text-slate-500 mt-1 max-w-sm">
                    Click any report or document from the list on the left to preview it here instantly.
                  </p>
                </div>
              )}
            </div>
          </div>
        ) : selectedReport ? (
          /* Standard Fullscreen / Tabbed Reader View */
          <div className="flex-1 w-full bg-[#070a12]">
            <ReaderView />
          </div>
        ) : (
          /* Directory Catalog View */
          <div className="flex-1 flex flex-col md:flex-row w-full">
            <Sidebar />
            <ReportGrid />
          </div>
        )}
      </main>

      <SearchModal />
    </div>
  );
};

export const App: React.FC = () => {
  return (
    <ErrorBoundary>
      <AppProvider>
        <MainContent />
      </AppProvider>
    </ErrorBoundary>
  );
};

export default App;
