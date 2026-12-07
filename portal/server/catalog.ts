import fs from 'fs';
import path from 'path';
import { CatalogData, CorpusStats, ReportItem, SectionHeading } from './types.js';
import { validateId } from './security.js';

export class CatalogManager {
  private workspaceRoot: string;
  private catalogPath: string;
  private megaMap: Map<string, ReportItem> = new Map();
  private reportsMap: Map<string, ReportItem> = new Map();
  private digestsMap: Map<string, ReportItem> = new Map();
  private docsMap: Map<string, ReportItem> = new Map();

  private allMega: ReportItem[] = [];
  private allReports: ReportItem[] = [];
  private allDigests: ReportItem[] = [];
  private allDocs: ReportItem[] = [];
  private stats: CorpusStats = {
    totalMega: 0,
    totalReports: 0,
    totalDigests: 0,
    totalDocs: 0,
    totalWords: 0,
    categoryCounts: {},
    tagCounts: {},
  };
  private initialized = false;

  constructor(customWorkspaceRoot?: string) {
    this.workspaceRoot = customWorkspaceRoot || this.detectWorkspaceRoot();
    this.catalogPath = path.join(this.workspaceRoot, 'portal', 'public', 'data', 'reports_catalog.json');
  }

  private detectWorkspaceRoot(): string {
    const cwd = process.cwd();
    if (fs.existsSync(path.join(cwd, 'docs', 'reports'))) {
      return cwd;
    }
    const parent = path.dirname(cwd);
    if (fs.existsSync(path.join(parent, 'docs', 'reports'))) {
      return parent;
    }
    return cwd;
  }

  public getWorkspaceRoot(): string {
    return this.workspaceRoot;
  }

  /**
   * Initializes catalog by loading from reports_catalog.json or building dynamically from markdown
   */
  public async initialize(): Promise<void> {
    if (this.initialized) return;

    // Check if pre-compiled catalog JSON exists
    const publicCatalog = path.join(this.workspaceRoot, 'portal', 'public', 'data', 'reports_catalog.json');
    const dataCatalog = path.join(this.workspaceRoot, 'portal', 'data', 'reports_catalog.json');

    let loadedFromJson = false;
    for (const catPath of [publicCatalog, dataCatalog]) {
      if (fs.existsSync(catPath)) {
        try {
          const raw = fs.readFileSync(catPath, 'utf-8');
          const data = JSON.parse(raw);
          if (Array.isArray(data) && data.length > 0) {
            this.populateFromArray(data as ReportItem[]);
            loadedFromJson = true;
            break;
          } else if (data && Array.isArray(data.reports) && data.reports.length > 0) {
            this.populateFromCatalogData(data);
            loadedFromJson = true;
            break;
          }
        } catch (e) {
          console.warn(`[Catalog] Failed parsing ${catPath}, falling back to dynamic parser:`, e);
        }
      }
    }

    if (!loadedFromJson) {
      await this.buildFromSource();
    }

    this.initialized = true;
  }

  /**
   * Populate memory maps from JSON array
   */
  private populateFromArray(items: ReportItem[]): void {
    this.allMega = items.filter((d) => d.type === 'mega' || d.relativePath.startsWith('docs/mega_synthesis/'));
    this.allReports = items.filter((d) => !d.type || d.type === 'report' || d.relativePath.startsWith('docs/reports/'));
    this.allDigests = items.filter((d) => d.type === 'digest' || d.relativePath.startsWith('docs/nightly_digests/'));
    this.allDocs = items.filter((d) => d.type === 'doc' || (d.relativePath.startsWith('docs/') && !d.relativePath.startsWith('docs/reports/') && !d.relativePath.startsWith('docs/nightly_digests/') && !d.relativePath.startsWith('docs/mega_synthesis/')));

    this.reportsMap.clear();
    this.digestsMap.clear();
    this.docsMap.clear();
    this.megaMap.clear();

    for (const m of this.allMega) this.megaMap.set(m.id, m);
    for (const r of this.allReports) this.reportsMap.set(r.id, r);
    for (const d of this.allDigests) this.digestsMap.set(d.id, d);
    for (const doc of this.allDocs) this.docsMap.set(doc.id, doc);

    this.stats = this.computeStats();
  }

  /**
   * Populate memory maps from pre-compiled catalog data object
   */
  private populateFromCatalogData(data: CatalogData): void {
    this.allMega = data.mega || [];
    this.allReports = data.reports || [];
    this.allDigests = data.digests || [];
    this.allDocs = data.docs || [];
    this.stats = data.stats || this.computeStats();

    this.reportsMap.clear();
    this.digestsMap.clear();
    this.docsMap.clear();
    this.megaMap.clear();

    for (const m of this.allMega) {
      this.megaMap.set(m.id, m);
    }
    for (const r of this.allReports) {
      this.reportsMap.set(r.id, r);
    }
    for (const d of this.allDigests) {
      this.digestsMap.set(d.id, d);
    }
    for (const doc of this.allDocs) {
      this.docsMap.set(doc.id, doc);
    }
  }

  /**
   * Dynamically parse docs/ directory to extract all 118+ reports, digests, core docs, and mega synthesis
   */
  public async buildFromSource(): Promise<void> {
    const docsDir = path.join(this.workspaceRoot, 'docs');
    const megaDir = path.join(docsDir, 'mega_synthesis');
    const reportsDir = path.join(docsDir, 'reports');
    const digestsDir = path.join(docsDir, 'nightly_digests');

    const mega: ReportItem[] = [];
    const reports: ReportItem[] = [];
    const digests: ReportItem[] = [];
    const docs: ReportItem[] = [];

    // 0. Ingest mega synthesis master monographs
    if (fs.existsSync(megaDir)) {
      const megaFiles = fs.readdirSync(megaDir).filter((f) => f.endsWith('.md') && !f.startsWith('_'));
      for (const file of megaFiles) {
        const fullPath = path.join(megaDir, file);
        const relPath = path.relative(this.workspaceRoot, fullPath);
        const item = this.parseMarkdownFile(fullPath, relPath, 'mega');
        if (item) mega.push(item);
      }
    }
    mega.sort((a, b) => a.id.localeCompare(b.id));

    // 1. Ingest reports
    if (fs.existsSync(reportsDir)) {
      const reportFiles = fs.readdirSync(reportsDir).filter((f) => f.endsWith('.md'));
      for (const file of reportFiles) {
        const fullPath = path.join(reportsDir, file);
        const relPath = path.relative(this.workspaceRoot, fullPath);
        const item = this.parseMarkdownFile(fullPath, relPath, 'report');
        if (item) reports.push(item);
      }
    }

    // Sort reports by reportNumber ascending (nulls last)
    reports.sort((a, b) => {
      if (a.reportNumber !== null && b.reportNumber !== null) return a.reportNumber - b.reportNumber;
      if (a.reportNumber !== null) return -1;
      if (b.reportNumber !== null) return 1;
      return a.title.localeCompare(b.title);
    });

    // 2. Ingest nightly digests
    if (fs.existsSync(digestsDir)) {
      const digestFiles = fs.readdirSync(digestsDir).filter((f) => f.endsWith('.md'));
      for (const file of digestFiles) {
        const fullPath = path.join(digestsDir, file);
        const relPath = path.relative(this.workspaceRoot, fullPath);
        const item = this.parseMarkdownFile(fullPath, relPath, 'digest');
        if (item) digests.push(item);
      }
    }

    // Sort digests by date descending
    digests.sort((a, b) => (b.date || b.id).localeCompare(a.date || a.id));

    // 3. Ingest core docs
    if (fs.existsSync(docsDir)) {
      const docFiles = fs.readdirSync(docsDir).filter((f) => f.endsWith('.md'));
      for (const file of docFiles) {
        const fullPath = path.join(docsDir, file);
        const relPath = path.relative(this.workspaceRoot, fullPath);
        const item = this.parseMarkdownFile(fullPath, relPath, 'doc');
        if (item) docs.push(item);
      }
    }

    docs.sort((a, b) => a.title.localeCompare(b.title));

    this.allMega = mega;
    this.allReports = reports;
    this.allDigests = digests;
    this.allDocs = docs;

    this.megaMap.clear();
    this.reportsMap.clear();
    this.digestsMap.clear();
    this.docsMap.clear();

    for (const m of mega) this.megaMap.set(m.id, m);
    for (const r of reports) this.reportsMap.set(r.id, r);
    for (const d of digests) this.digestsMap.set(d.id, d);
    for (const doc of docs) this.docsMap.set(doc.id, doc);

    this.stats = this.computeStats();

    // Persist to public/data/reports_catalog.json for instant UI access if not already present
    this.saveToDisk();
  }

  /**
   * Computes aggregate corpus statistics
   */
  private computeStats(): CorpusStats {
    let totalWords = 0;
    const categoryCounts: Record<string, number> = {};
    const tagCounts: Record<string, number> = {};

    const allItems = [...this.allMega, ...this.allReports, ...this.allDigests, ...this.allDocs];

    for (const item of allItems) {
      totalWords += item.wordCount;
      categoryCounts[item.category] = (categoryCounts[item.category] || 0) + 1;
      for (const tag of item.tags) {
        tagCounts[tag] = (tagCounts[tag] || 0) + 1;
      }
    }

    return {
      totalMega: this.allMega.length,
      totalReports: this.allReports.length,
      totalDigests: this.allDigests.length,
      totalDocs: this.allDocs.length,
      totalWords,
      categoryCounts,
      tagCounts,
    };
  }

  /**
   * Persists catalog to disk
   */
  public saveToDisk(): void {
    try {
      const publicDir = path.dirname(this.catalogPath);
      if (!fs.existsSync(publicDir)) {
        fs.mkdirSync(publicDir, { recursive: true });
      }
      const catalogData: CatalogData = {
        generatedAt: new Date().toISOString(),
        stats: this.stats,
        // Exclude huge raw content in catalog index file to keep it compact
        mega: this.allMega.map((m) => ({ ...m, content: undefined })),
        reports: this.allReports.map((r) => ({ ...r, content: undefined })),
        digests: this.allDigests.map((d) => ({ ...d, content: undefined })),
        docs: this.allDocs.map((doc) => ({ ...doc, content: undefined })),
      };
      fs.writeFileSync(this.catalogPath, JSON.stringify(catalogData, null, 2), 'utf-8');
    } catch (err) {
      console.warn('[Catalog] Could not write catalog to disk:', err);
    }
  }

  /**
   * Parses single markdown file into rich ReportItem structure
   */
  private parseMarkdownFile(fullPath: string, relativePath: string, type: 'report' | 'digest' | 'doc' | 'mega'): ReportItem | null {
    try {
      const content = fs.readFileSync(fullPath, 'utf-8');
      const filename = path.basename(fullPath);
      const id = filename.replace(/\.md$/, '');

      // Extract reportNumber if REPORT_X
      let reportNumber: number | null = null;
      const matchNum = id.match(/REPORT_(\d+)/i) || id.match(/REPORT-(\d+)/i);
      if (matchNum) {
        reportNumber = parseInt(matchNum[1], 10);
      }

      // Extract H1 title
      let title = id.replace(/_/g, ' ');
      const h1Match = content.match(/^#\s+(.+)$/m);
      if (h1Match) {
        title = h1Match[1].trim();
      }

      // Extract metadata lines
      const documentId = this.extractMeta(content, 'Document ID');
      const classification = this.extractMeta(content, 'Classification');
      const date = this.extractMeta(content, 'Date of Record') || this.extractMeta(content, 'Date');
      const author = this.extractMeta(content, 'Author');
      const platform = this.extractMeta(content, 'Target Platform') || this.extractMeta(content, 'Platform');

      // Extract sections / TOC
      const sections: SectionHeading[] = [];
      const headingRegex = /^(#{1,3})\s+(.+)$/gm;
      let matchHeading: RegExpExecArray | null;
      while ((matchHeading = headingRegex.exec(content)) !== null) {
        const level = matchHeading[1].length;
        const headingTitle = matchHeading[2].trim().replace(/\*\*/g, '');
        const sectionId = headingTitle
          .toLowerCase()
          .replace(/[^a-z0-9]+/g, '-')
          .replace(/(^-|-$)/g, '');
        sections.push({
          id: sectionId,
          title: headingTitle,
          level,
        });
      }

      // Calculate word count & reading time
      const words = content.split(/\s+/).filter(Boolean);
      const wordCount = words.length;
      const readingTimeMinutes = Math.max(1, Math.ceil(wordCount / 200));

      // Category extraction
      let category = this.categorizeDocument(id, title, content, type);

      // Summary extraction
      const summary = this.extractSummary(content);

      // Tags extraction
      const tags = this.extractTags(title, content, category);

      // Related reports cross-references
      const relatedReportIds = this.extractRelatedReportIds(content, id);

      return {
        id,
        reportNumber,
        title,
        documentId: documentId || undefined,
        classification: classification || undefined,
        date: date || undefined,
        author: author || undefined,
        platform: platform || undefined,
        category,
        tags,
        wordCount,
        readingTimeMinutes,
        summary,
        sections,
        relatedReportIds,
        relativePath,
        content,
        type,
      };
    } catch (err) {
      console.error(`[Catalog] Error parsing file ${fullPath}:`, err);
      return null;
    }
  }

  private extractMeta(content: string, field: string): string | null {
    const regex = new RegExp(`\\*\\*${field}:\\*\\*\\s*(.+)`, 'i');
    const m = content.match(regex);
    return m ? m[1].trim() : null;
  }

  private extractSummary(content: string): string {
    // 1. Look for Executive Summary section
    const execSection = content.match(/##\s+Executive Summary[^\n]*\n+([\s\S]*?)(?=\n##|\n---|$)/i);
    if (execSection && execSection[1].trim().length > 30) {
      const clean = execSection[1]
        .replace(/[*_#`]/g, '')
        .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
        .split('\n')
        .map((s) => s.trim())
        .filter((s) => s.length > 20)
        .slice(0, 3)
        .join(' ');
      return clean.slice(0, 400);
    }

    // 2. Fallback to first non-heading, non-meta paragraphs
    const lines = content.split('\n');
    const bodyLines: string[] = [];
    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith('#') || trimmed.startsWith('**') || trimmed.startsWith('---') || trimmed.startsWith('```')) {
        continue;
      }
      bodyLines.push(trimmed.replace(/[*_`]/g, ''));
      if (bodyLines.length >= 3) break;
    }

    const fallback = bodyLines.join(' ');
    return fallback.length > 0 ? fallback.slice(0, 350) + (fallback.length > 350 ? '...' : '') : 'Strategic technical intelligence report.';
  }

  private categorizeDocument(id: string, title: string, content: string, type: 'report' | 'digest' | 'doc' | 'mega'): string {
    if (type === 'mega') return 'Mega Knowledge Synthesis';
    if (type === 'digest') return 'Nightly Frontier Radar';
    if (type === 'doc') return 'Core System Strategy';

    const text = (id + ' ' + title + ' ' + content.slice(0, 2000)).toLowerCase();

    if (text.includes('energy') || text.includes('smr') || text.includes('fusion') || text.includes('geothermal') || text.includes('grid') || text.includes('megawatt') || text.includes('gigawatt')) {
      return 'Terrestrial Energy & Power';
    }
    if (text.includes('space') || text.includes('orbital') || text.includes('dyson') || text.includes('asteroid') || text.includes('suborbital') || text.includes('propulsion') || text.includes('mars')) {
      return 'Space & Orbital Megastructures';
    }
    if (text.includes('bci') || text.includes('neural') || text.includes('longevity') || text.includes('brain') || text.includes('glial') || text.includes('neuro')) {
      return 'BCI & Longevity';
    }
    if (text.includes('semiconductor') || text.includes('foundry') || text.includes('lithography') || text.includes('transistor') || text.includes('neuromorphic') || text.includes('analog compute') || text.includes('physics')) {
      return 'Semiconductors & Physics';
    }
    if (text.includes('quantum') || text.includes('qubit') || text.includes('crypto') || text.includes('zk-') || text.includes('zkvm') || text.includes('zero knowledge') || text.includes('qec')) {
      return 'Quantum & Post-Quantum Crypto';
    }
    if (text.includes('robotic') || text.includes('humanoid') || text.includes('kinetic') || text.includes('actuator') || text.includes('swarms') || text.includes('drone')) {
      return 'Robotics & Kinetic Systems';
    }
    if (text.includes('synthetic biology') || text.includes('synbio') || text.includes('cellular agriculture') || text.includes('food') || text.includes('epigenetic') || text.includes('drug discovery')) {
      return 'Synthetic Biology & Food';
    }
    if (text.includes('economics') || text.includes('governance') || text.includes('regulation') || text.includes('sovereign') || text.includes('capital') || text.includes('financial rails') || text.includes('uhi')) {
      return 'Post-AGI Economics & Governance';
    }

    return 'Frontier AI & Autonomous Systems';
  }

  private extractTags(title: string, content: string, category: string): string[] {
    const candidateKeywords = [
      'Ultron', 'KùzuDB', 'Lean 4', 'MCGS', 'Autonomous Systems', 'Sovereign',
      'Apple Silicon', 'local workstation', 'Energy Wall', 'SMR', 'Fusion', 'HTS Magnets',
      'Supercritical EGS', 'Dyson Swarm', 'Mass Drivers', 'Quantum Error Correction',
      'Logical Qubits', 'Neuromorphic', 'Analog Compute', 'BCI', 'Neural Mesh',
      'ZK-CPoW', 'Proof of Humanity', 'Mechanosynthesis', 'Synthetic Cells',
      'Hypersonic', 'Subsea Datacenters', 'Humanoids', 'Foundry Economics',
      'Post-AGI', 'Thermodynamic Currency', 'AI Safety', 'Test-Time Compute',
      'Dialectic Engine', 'Scholar-Prosecutor'
    ];

    const found = new Set<string>();
    found.add(category);

    const fullSample = (title + ' ' + content.slice(0, 3000)).toLowerCase();

    for (const kw of candidateKeywords) {
      if (fullSample.includes(kw.toLowerCase())) {
        found.add(kw);
      }
    }

    return Array.from(found).slice(0, 8);
  }

  private extractRelatedReportIds(content: string, currentId: string): string[] {
    const matches = content.match(/\bREPORT[-_ ]?(\d+)\b/gi) || [];
    const related = new Set<string>();
    for (const m of matches) {
      const numMatch = m.match(/\d+/);
      if (numMatch) {
        const targetId = `REPORT_${numMatch[0]}`;
        if (targetId !== currentId) {
          related.add(targetId);
        }
      }
    }
    return Array.from(related).slice(0, 10);
  }

  // --- Public Accessors ---

  public getAllReports(filter?: { category?: string; tag?: string }): Omit<ReportItem, 'content'>[] {
    let result = this.allReports;
    if (filter?.category) {
      result = result.filter((r) => r.category.toLowerCase() === filter.category!.toLowerCase());
    }
    if (filter?.tag) {
      result = result.filter((r) => r.tags.some((t) => t.toLowerCase() === filter.tag!.toLowerCase()));
    }
    // Omit massive raw content for lean listing response
    return result.map(({ content, ...meta }) => meta);
  }

  public getReportById(id: string): ReportItem | null {
    if (!validateId(id)) return null;

    // Direct match
    if (this.reportsMap.has(id)) {
      const report = this.reportsMap.get(id)!;
      return this.ensureContent(report);
    }

    // Try finding by number or normalized id
    const cleanId = id.toUpperCase().replace('-', '_');
    if (this.reportsMap.has(cleanId)) {
      return this.ensureContent(this.reportsMap.get(cleanId)!);
    }

    // Check if query is REPORT_X or REPORT-X or just X
    const matchNum = id.match(/^(?:REPORT[-_])?(\d+)$/i);
    if (matchNum) {
      const targetNum = parseInt(matchNum[1], 10);
      for (const r of this.allReports) {
        if (r.reportNumber === targetNum) {
          return this.ensureContent(r);
        }
      }
    }

    // Prefix match: e.g. REPORT_105 or REPORT_1
    const prefix = cleanId.endsWith('_') ? cleanId : `${cleanId}_`;
    for (const r of this.allReports) {
      if (r.id.toUpperCase().startsWith(prefix)) {
        return this.ensureContent(r);
      }
    }

    for (const r of this.allReports) {
      if (r.id.toLowerCase() === id.toLowerCase() || (r.reportNumber !== null && String(r.reportNumber) === id)) {
        return this.ensureContent(r);
      }
    }

    // Also fallback to mega reports
    const megaMatch = this.getMegaById(id);
    if (megaMatch) return megaMatch;

    return null;
  }

  public getAllMega(): Omit<ReportItem, 'content'>[] {
    return this.allMega.map(({ content, ...meta }) => meta);
  }

  public getMegaById(id: string): ReportItem | null {
    if (!validateId(id)) return null;
    if (this.megaMap.has(id)) {
      return this.ensureContent(this.megaMap.get(id)!);
    }
    const cleanId = id.toUpperCase().replace('-', '_');
    if (this.megaMap.has(cleanId)) {
      return this.ensureContent(this.megaMap.get(cleanId)!);
    }
    for (const m of this.allMega) {
      if (m.id.toLowerCase() === id.toLowerCase() || m.id.toUpperCase().startsWith(cleanId)) {
        return this.ensureContent(m);
      }
    }
    return null;
  }

  public getAllDigests(): Omit<ReportItem, 'content'>[] {
    return this.allDigests.map(({ content, ...meta }) => meta);
  }

  public getDigestById(id: string): ReportItem | null {
    if (!validateId(id)) return null;
    if (this.digestsMap.has(id)) {
      return this.ensureContent(this.digestsMap.get(id)!);
    }
    for (const d of this.allDigests) {
      if (d.id.toLowerCase() === id.toLowerCase()) {
        return this.ensureContent(d);
      }
    }
    return null;
  }

  public getAllDocs(): Omit<ReportItem, 'content'>[] {
    return this.allDocs.map(({ content, ...meta }) => meta);
  }

  public getDocById(id: string): ReportItem | null {
    if (!validateId(id)) return null;
    if (this.docsMap.has(id)) {
      return this.ensureContent(this.docsMap.get(id)!);
    }
    for (const doc of this.allDocs) {
      if (doc.id.toLowerCase() === id.toLowerCase()) {
        return this.ensureContent(doc);
      }
    }
    return null;
  }

  public getStats(): CorpusStats {
    return this.stats;
  }

  public getRawItems(): { mega: ReportItem[]; reports: ReportItem[]; digests: ReportItem[]; docs: ReportItem[] } {
    return {
      mega: this.allMega,
      reports: this.allReports,
      digests: this.allDigests,
      docs: this.allDocs,
    };
  }

  private ensureContent(item: ReportItem): ReportItem {
    if (item.content) return item;
    const fullPath = path.join(this.workspaceRoot, item.relativePath);
    if (fs.existsSync(fullPath)) {
      const content = fs.readFileSync(fullPath, 'utf-8');
      item.content = content;
    }
    return item;
  }
}

// Export singleton instance
export const catalog = new CatalogManager();
