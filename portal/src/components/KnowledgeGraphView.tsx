import React, { useState, useMemo, useRef } from 'react';
import {
  Share2,
  ZoomIn,
  ZoomOut,
  RotateCcw,
  BookOpen,
  Info,
  X,
  Search,
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { ReportItem } from '../types';

interface GraphNodeItem {
  id: string;
  report: ReportItem;
  x: number;
  y: number;
  radius: number;
  color: string;
}

interface GraphLinkItem {
  sourceId: string;
  targetId: string;
  sourceX: number;
  sourceY: number;
  targetX: number;
  targetY: number;
}

const CATEGORY_COLORS: Record<string, string> = {
  'Mega Knowledge Synthesis': '#f59e0b', // amber gold
  'Frontier AI & Autonomous Systems': '#38bdf8', // sky
  'Terrestrial Energy & Power': '#f97316', // orange
  'Space & Orbital Megastructures': '#a855f7', // purple
  'BCI & Longevity': '#f43f5e', // rose
  'Semiconductors & Physics': '#3b82f6', // blue
  'Quantum & Post-Quantum Crypto': '#10b981', // emerald
  'Robotics & Kinetic Systems': '#ec4899', // pink
  'Synthetic Biology & Food': '#84cc16', // lime
  'Post-AGI Economics & Governance': '#eab308', // yellow
  'Nightly Frontier Radar': '#06b6d4', // cyan
  'Core System Strategy': '#6366f1', // indigo
};

export const KnowledgeGraphView: React.FC = () => {
  const { megaReports, reports, digests, coreDocs, selectReportById } = useApp();

  const [activeCategoryFilter, setActiveCategoryFilter] = useState<string>('all');
  const [graphSearch, setGraphSearch] = useState('');
  const [selectedNode, setSelectedNode] = useState<ReportItem | null>(null);

  // Pan & Zoom state
  const [zoom, setZoom] = useState(1);
  const [pan, setPan] = useState({ x: 0, y: 0 });
  const [isDragging, setIsDragging] = useState(false);
  const [dragStart, setDragStart] = useState({ x: 0, y: 0 });

  const containerRef = useRef<HTMLDivElement>(null);

  const corpus = useMemo(() => {
    return [...megaReports, ...reports, ...digests, ...coreDocs];
  }, [megaReports, reports, digests, coreDocs]);

  // Layout nodes in clustered circular frontiers
  const { nodes, links } = useMemo(() => {
    const width = 1200;
    const height = 800;
    const centerX = width / 2;
    const centerY = height / 2;

    const filtered = activeCategoryFilter === 'all'
      ? corpus
      : corpus.filter((r) => r.category === activeCategoryFilter);

    // Group by category to position in clusters
    const categoriesList = Array.from(new Set(filtered.map((r) => r.category)));
    const categoryAngles: Record<string, number> = {};
    categoriesList.forEach((cat, idx) => {
      categoryAngles[cat] = (idx / Math.max(1, categoriesList.length)) * 2 * Math.PI;
    });

    const nodeMap = new Map<string, GraphNodeItem>();
    const nodeItems: GraphNodeItem[] = [];

    // Distribute nodes
    filtered.forEach((report, i) => {
      const catAngle = categoryAngles[report.category] || 0;
      const clusterDistance = 260 + (i % 3) * 60;
      const jitterAngle = catAngle + ((i % 7) - 3) * 0.12;

      const x = centerX + Math.cos(jitterAngle) * clusterDistance + (Math.sin(i * 1.5) * 40);
      const y = centerY + Math.sin(jitterAngle) * clusterDistance + (Math.cos(i * 1.5) * 40);

      const color = CATEGORY_COLORS[report.category] || '#94a3b8';
      const radius = report.reportNumber ? 8 + Math.min(6, Math.floor(report.wordCount / 1000)) : 7;

      const item: GraphNodeItem = {
        id: report.id,
        report,
        x,
        y,
        radius,
        color,
      };

      nodeMap.set(report.id.toLowerCase(), item);
      nodeItems.push(item);
    });

    // Build edges from cross citations
    const linkItems: GraphLinkItem[] = [];
    filtered.forEach((r) => {
      const srcNode = nodeMap.get(r.id.toLowerCase());
      if (!srcNode) return;

      (r.relatedReportIds || []).forEach((relId) => {
        const tgtNode = nodeMap.get(relId.toLowerCase());
        if (tgtNode && srcNode.id !== tgtNode.id) {
          linkItems.push({
            sourceId: srcNode.id,
            targetId: tgtNode.id,
            sourceX: srcNode.x,
            sourceY: srcNode.y,
            targetX: tgtNode.x,
            targetY: tgtNode.y,
          });
        }
      });
    });

    return { nodes: nodeItems, links: linkItems };
  }, [corpus, activeCategoryFilter]);

  // Handle Dragging / Panning
  const handleMouseDown = (e: React.MouseEvent) => {
    if (e.button !== 0) return; // left click only
    setIsDragging(true);
    setDragStart({ x: e.clientX - pan.x, y: e.clientY - pan.y });
  };

  const handleMouseMove = (e: React.MouseEvent) => {
    if (!isDragging) return;
    setPan({
      x: e.clientX - dragStart.x,
      y: e.clientY - dragStart.y,
    });
  };

  const handleMouseUp = () => {
    setIsDragging(false);
  };

  const resetView = () => {
    setZoom(1);
    setPan({ x: 0, y: 0 });
  };

  return (
    <div className="flex-1 flex flex-col h-[calc(100vh-4rem)] overflow-hidden bg-[#06090e]">
      {/* Top Graph Controls Bar */}
      <div className="p-4 border-b border-slate-800 bg-slate-900/60 backdrop-blur-md flex flex-wrap items-center justify-between gap-3 z-10">
        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2">
            <Share2 className="w-5 h-5 text-purple-400" />
            <h2 className="text-base font-bold text-slate-100">Frontier Knowledge Graph</h2>
          </div>
          <span className="text-xs font-mono text-slate-400 bg-slate-800 px-2 py-0.5 rounded-full border border-slate-700">
            {nodes.length} Nodes • {links.length} Bridges
          </span>
        </div>

        {/* Category Filter Pills */}
        <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar py-1">
          <button
            onClick={() => setActiveCategoryFilter('all')}
            className={`px-2.5 py-1 text-xs rounded-lg transition-colors ${
              activeCategoryFilter === 'all'
                ? 'bg-purple-500 text-white font-bold'
                : 'text-slate-400 hover:bg-slate-800 hover:text-white'
            }`}
          >
            All Frontiers
          </button>
          {Object.keys(CATEGORY_COLORS).slice(0, 6).map((cat) => (
            <button
              key={cat}
              onClick={() => setActiveCategoryFilter(activeCategoryFilter === cat ? 'all' : cat)}
              className={`px-2.5 py-1 text-xs rounded-lg transition-colors truncate max-w-[150px] ${
                activeCategoryFilter === cat
                  ? 'text-white font-bold'
                  : 'text-slate-400 hover:bg-slate-800 hover:text-white'
              }`}
              style={{
                backgroundColor: activeCategoryFilter === cat ? CATEGORY_COLORS[cat] : undefined,
              }}
              title={cat}
            >
              {cat.split('&')[0].trim()}
            </button>
          ))}
        </div>

        {/* Search inside graph */}
        <div className="relative">
          <Search className="w-3.5 h-3.5 absolute left-2.5 top-2.5 text-slate-400" />
          <input
            type="text"
            value={graphSearch}
            onChange={(e) => setGraphSearch(e.target.value)}
            placeholder="Highlight node..."
            className="bg-slate-800/80 border border-slate-700 rounded-lg pl-8 pr-3 py-1.5 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-purple-400"
          />
        </div>

        {/* Zoom & Reset Controls */}
        <div className="flex items-center gap-1.5 bg-slate-800/80 p-1 rounded-lg border border-slate-700">
          <button
            onClick={() => setZoom((z) => Math.min(2.5, z + 0.2))}
            className="p-1 hover:text-white text-slate-300 rounded hover:bg-slate-700"
            title="Zoom In"
          >
            <ZoomIn className="w-4 h-4" />
          </button>
          <span className="text-[11px] font-mono text-slate-400 px-1">
            {Math.round(zoom * 100)}%
          </span>
          <button
            onClick={() => setZoom((z) => Math.max(0.4, z - 0.2))}
            className="p-1 hover:text-white text-slate-300 rounded hover:bg-slate-700"
            title="Zoom Out"
          >
            <ZoomOut className="w-4 h-4" />
          </button>
          <button
            onClick={resetView}
            className="p-1 hover:text-white text-slate-300 rounded hover:bg-slate-700 ml-1 border-l border-slate-700 pl-1.5"
            title="Reset View"
          >
            <RotateCcw className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* SVG Canvas Area */}
      <div
        ref={containerRef}
        onMouseDown={handleMouseDown}
        onMouseMove={handleMouseMove}
        onMouseUp={handleMouseUp}
        className={`flex-1 relative cursor-grab active:cursor-grabbing select-none overflow-hidden ${
          isDragging ? 'cursor-grabbing' : ''
        }`}
      >
        <svg
          className="w-full h-full"
          viewBox="0 0 1200 800"
          style={{
            transform: `translate(${pan.x}px, ${pan.y}px) scale(${zoom})`,
            transformOrigin: '50% 50%',
            transition: isDragging ? 'none' : 'transform 0.1s ease-out',
          }}
        >
          {/* Subtle grid pattern */}
          <defs>
            <pattern id="graph-grid" width="40" height="40" patternUnits="userSpaceOnUse">
              <path d="M 40 0 L 0 0 0 40" fill="none" stroke="rgba(255,255,255,0.03)" strokeWidth="1" />
            </pattern>
          </defs>
          <rect width="100%" height="100%" fill="url(#graph-grid)" />

          {/* Links / Edges */}
          <g className="links" stroke="rgba(148, 163, 184, 0.2)" strokeWidth="1.2">
            {links.map((link, idx) => (
              <line
                key={`link-${idx}`}
                x1={link.sourceX}
                y1={link.sourceY}
                x2={link.targetX}
                y2={link.targetY}
                strokeDasharray="3 3"
              />
            ))}
          </g>

          {/* Nodes */}
          <g className="nodes">
            {nodes.map((node) => {
              const isMatch = graphSearch
                ? node.report.title.toLowerCase().includes(graphSearch.toLowerCase())
                : true;
              return (
                <g
                  key={node.id}
                  transform={`translate(${node.x}, ${node.y})`}
                  onClick={(e) => {
                    e.stopPropagation();
                    setSelectedNode(node.report);
                  }}
                  className="cursor-pointer group"
                  opacity={isMatch ? 1 : 0.2}
                >
                  {/* Glow circle */}
                  <circle
                    r={node.radius + 4}
                    fill={node.color}
                    opacity="0.15"
                    className="group-hover:opacity-40 transition-opacity"
                  />
                  {/* Main Node circle */}
                  <circle
                    r={node.radius}
                    fill={node.color}
                    stroke="#0f172a"
                    strokeWidth="1.5"
                    className="group-hover:scale-125 transition-transform"
                  />
                  {/* Label */}
                  <text
                    y={node.radius + 12}
                    textAnchor="middle"
                    fill="#94a3b8"
                    fontSize="9px"
                    fontFamily="monospace"
                    className="group-hover:fill-sky-300 group-hover:font-bold transition-colors pointer-events-none select-none"
                  >
                    {node.report.reportNumber ? `R#${node.report.reportNumber}` : node.id.slice(0, 10)}
                  </text>
                </g>
              );
            })}
          </g>
        </svg>

        {/* Legend */}
        <div className="absolute bottom-4 left-4 p-3 rounded-xl bg-slate-900/80 border border-slate-800 backdrop-blur-md shadow-xl hidden md:block max-w-xs text-xs font-mono">
          <div className="text-[10px] uppercase font-bold text-slate-400 mb-2 flex items-center gap-1.5">
            <Info className="w-3.5 h-3.5 text-sky-400" />
            Frontier Clusters
          </div>
          <div className="grid grid-cols-2 gap-1.5 text-[11px]">
            {Object.entries(CATEGORY_COLORS).slice(0, 8).map(([cat, col]) => (
              <div key={cat} className="flex items-center gap-1.5 truncate">
                <span className="w-2.5 h-2.5 rounded-full shrink-0" style={{ backgroundColor: col }} />
                <span className="text-slate-400 truncate">{cat.split('&')[0]}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Selected Node Preview Drawer / Modal */}
        {selectedNode && (
          <div className="absolute top-4 right-4 w-96 rounded-2xl bg-slate-900 border border-slate-700 shadow-2xl p-5 z-20 backdrop-blur-md animate-in slide-in-from-right duration-200">
            <div className="flex items-center justify-between mb-3 pb-2 border-b border-slate-800">
              <span className="px-2 py-0.5 rounded text-[11px] font-mono font-bold uppercase bg-sky-500/20 text-sky-400 border border-sky-500/30">
                {selectedNode.reportNumber ? `REPORT #${selectedNode.reportNumber}` : selectedNode.id}
              </span>
              <button
                onClick={() => setSelectedNode(null)}
                className="p-1 text-slate-400 hover:text-white"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <h3 className="text-sm font-bold text-slate-100 mb-2 leading-snug">
              {selectedNode.title}
            </h3>

            <p className="text-xs text-slate-400 line-clamp-4 leading-relaxed mb-4">
              {selectedNode.summary}
            </p>

            <div className="flex items-center justify-between text-xs font-mono text-slate-400 mb-4 bg-slate-950/60 p-2.5 rounded-lg border border-slate-800">
              <span>{selectedNode.category}</span>
              <span>{selectedNode.readingTimeMinutes} min read</span>
            </div>

            <button
              onClick={() => {
                selectReportById(selectedNode.id);
                setSelectedNode(null);
              }}
              className="w-full flex items-center justify-center gap-2 py-2 px-4 rounded-xl bg-gradient-to-r from-sky-500 to-indigo-600 text-white font-semibold text-xs shadow-md hover:from-sky-400 hover:to-indigo-500 transition-all"
            >
              <BookOpen className="w-4 h-4" />
              <span>Read Full Report</span>
            </button>
          </div>
        )}
      </div>
    </div>
  );
};
