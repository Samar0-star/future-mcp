import express, { Request, Response, NextFunction } from 'express';
import cors from 'cors';
import path from 'path';
import fs from 'fs';
import { catalog } from './catalog.js';
import { SearchEngine } from './search.js';
import { userData, UserDataManager } from './userData.js';
import { securityHeadersMiddleware, validateId } from './security.js';

export function createApp(customUserData?: UserDataManager): express.Application {
  const app = express();
  const searchEngine = new SearchEngine(catalog);
  const activeUserData = customUserData || userData;

  // Security headers & basic middleware
  app.use(securityHeadersMiddleware);
  app.use(
    cors({
      origin: '*',
      methods: ['GET', 'POST', 'OPTIONS'],
      allowedHeaders: ['Content-Type', 'Authorization'],
    })
  );
  app.use(express.json({ limit: '2mb' }));

  // --- API Endpoints ---

  /**
   * Health Check
   */
  app.get('/api/health', (_req: Request, res: Response) => {
    const stats = catalog.getStats();
    res.json({
      status: 'ok',
      uptime: process.uptime(),
      timestamp: new Date().toISOString(),
      corpus: {
        totalMega: stats.totalMega,
        totalReports: stats.totalReports,
        totalDigests: stats.totalDigests,
        totalDocs: stats.totalDocs,
        totalWords: stats.totalWords,
      },
    });
  });

  /**
   * GET /api/reports: List all reports with metadata, categories, tags, reading times.
   * Optional query filters: ?category=...&tag=...
   */
  app.get('/api/reports', (req: Request, res: Response) => {
    const category = typeof req.query.category === 'string' ? req.query.category : undefined;
    const tag = typeof req.query.tag === 'string' ? req.query.tag : undefined;
    const reports = catalog.getAllReports({ category, tag });
    res.json({
      count: reports.length,
      reports,
    });
  });

  /**
   * GET /api/reports/:id: Individual report with full markdown content, metadata, sections.
   * Enforces path traversal and injection prevention.
   */
  app.get('/api/reports/:id', (req: Request, res: Response) => {
    const id = req.params.id;
    if (!validateId(id)) {
      return res.status(400).json({ error: 'Invalid report ID format: illegal characters detected' });
    }

    const report = catalog.getReportById(id);
    if (!report) {
      return res.status(404).json({ error: `Report '${id}' not found` });
    }

    res.json(report);
  });

  /**
   * GET /api/digests: List all nightly digests
   */
  app.get('/api/digests', (_req: Request, res: Response) => {
    const digests = catalog.getAllDigests();
    res.json({
      count: digests.length,
      digests,
    });
  });

  /**
   * GET /api/digests/:id: Individual digest full markdown
   */
  app.get('/api/digests/:id', (req: Request, res: Response) => {
    const id = req.params.id;
    if (!validateId(id)) {
      return res.status(400).json({ error: 'Invalid digest ID format: illegal characters detected' });
    }

    const digest = catalog.getDigestById(id);
    if (!digest) {
      return res.status(404).json({ error: `Nightly digest '${id}' not found` });
    }

    res.json(digest);
  });

  /**
   * GET /api/mega: List mega knowledge synthesis master monographs
   */
  app.get('/api/mega', (_req: Request, res: Response) => {
    const mega = catalog.getAllMega();
    res.json({
      count: mega.length,
      mega,
    });
  });

  /**
   * GET /api/mega/:id: Individual mega knowledge synthesis document full markdown
   */
  app.get('/api/mega/:id', (req: Request, res: Response) => {
    const id = req.params.id;
    if (!validateId(id)) {
      return res.status(400).json({ error: 'Invalid document ID format: illegal characters detected' });
    }

    const doc = catalog.getMegaById(id);
    if (!doc) {
      return res.status(404).json({ error: `Mega synthesis document '${id}' not found` });
    }

    res.json(doc);
  });

  /**
   * GET /api/docs: List core strategy documents
   */
  app.get('/api/docs', (_req: Request, res: Response) => {
    const docs = catalog.getAllDocs();
    res.json({
      count: docs.length,
      docs,
    });
  });

  /**
   * GET /api/docs/:id: Individual core document full markdown
   */
  app.get('/api/docs/:id', (req: Request, res: Response) => {
    const id = req.params.id;
    if (!validateId(id)) {
      return res.status(400).json({ error: 'Invalid document ID format: illegal characters detected' });
    }

    const doc = catalog.getDocById(id);
    if (!doc) {
      return res.status(404).json({ error: `Core document '${id}' not found` });
    }

    res.json(doc);
  });

  /**
   * GET /api/search?q=query: Fast search across all reports, digests, and docs.
   */
  app.get('/api/search', (req: Request, res: Response) => {
    const query = typeof req.query.q === 'string' ? req.query.q : '';
    const category = typeof req.query.category === 'string' ? req.query.category : undefined;
    const type = typeof req.query.type === 'string' && ['report', 'digest', 'doc', 'mega'].includes(req.query.type)
      ? (req.query.type as 'report' | 'digest' | 'doc' | 'mega')
      : undefined;

    if (!query.trim()) {
      return res.json({ query: '', count: 0, results: [] });
    }

    const results = searchEngine.search(query, { category, type });
    res.json({
      query,
      count: results.length,
      results,
    });
  });

  /**
   * GET /api/stats: Aggregate corpus statistics
   */
  app.get('/api/stats', (_req: Request, res: Response) => {
    const stats = catalog.getStats();
    res.json(stats);
  });

  /**
   * GET /api/user-data: Load bookmarks, notes, reading history
   */
  app.get('/api/user-data', (_req: Request, res: Response) => {
    const state = activeUserData.load();
    res.json(state);
  });

  /**
   * POST /api/user-data: Persist bookmarks, notes, reading history
   */
  app.post('/api/user-data', (req: Request, res: Response) => {
    const result = activeUserData.save(req.body);
    if (!result.success) {
      return res.status(400).json({ error: result.error });
    }
    res.json({
      status: 'saved',
      state: result.state,
    });
  });

  // --- Static Files & Vite Build Serving ---

  const workspaceRoot = catalog.getWorkspaceRoot();
  const distDir = path.join(workspaceRoot, 'portal', 'dist');
  const publicDir = path.join(workspaceRoot, 'portal', 'public');

  // Serve static assets from public
  if (fs.existsSync(publicDir)) {
    app.use(express.static(publicDir));
  }

  // Serve diagrams and mega synthesis images
  const megaImagesDir = path.join(workspaceRoot, 'docs', 'mega_synthesis', 'images');
  if (fs.existsSync(megaImagesDir)) {
    app.use('/images', express.static(megaImagesDir));
    app.use('/docs/mega_synthesis/images', express.static(megaImagesDir));
    app.use('./docs/mega_synthesis/images', express.static(megaImagesDir));
  }

  const reportsImagesDir = path.join(workspaceRoot, 'docs', 'reports', 'images');
  if (fs.existsSync(reportsImagesDir)) {
    app.use('/reports/images', express.static(reportsImagesDir));
    app.use('/docs/reports/images', express.static(reportsImagesDir));
    app.use('./docs/reports/images', express.static(reportsImagesDir));
  }

  // Serve Vite production build from dist
  if (fs.existsSync(distDir)) {
    app.use(express.static(distDir));

    // SPA fallback: any GET request not starting with /api returns index.html
    app.get('*', (req: Request, res: Response, next: NextFunction) => {
      if (req.path.startsWith('/api')) {
        return next();
      }
      res.sendFile(path.join(distDir, 'index.html'));
    });
  }

  // 404 handler for API routes
  app.use('/api/*', (_req: Request, res: Response) => {
    res.status(404).json({ error: 'API endpoint not found' });
  });

  // Global Error Handler (OWASP leak prevention)
  app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
    console.error('[Server Error]', err);
    res.status(500).json({
      error: 'Internal Server Error',
      message: process.env.NODE_ENV === 'production' ? 'An unexpected error occurred' : err.message,
    });
  });

  return app;
}
