import { createApp } from './app.js';
import { catalog } from './catalog.js';

const PORT = process.env.PORT ? parseInt(process.env.PORT, 10) : 3000;

async function startServer(): Promise<void> {
  console.log('🚀 Initializing Future OS Reader Server...');

  // Initialize and index corpus
  await catalog.initialize();
  const stats = catalog.getStats();

  console.log(`📚 Corpus indexed successfully:`);
  console.log(`   - Mega Synthesis: ${stats.totalMega}`);
  console.log(`   - Reports: ${stats.totalReports}`);
  console.log(`   - Nightly Digests: ${stats.totalDigests}`);
  console.log(`   - Strategic Docs: ${stats.totalDocs}`);
  console.log(`   - Total Words: ${stats.totalWords.toLocaleString()}`);

  const app = createApp();

  const server = app.listen(PORT, '0.0.0.0', () => {
    console.log(`\n✨ Future OS Reader Server listening on http://localhost:${PORT}`);
    console.log(`   - API Health: http://localhost:${PORT}/api/health`);
    console.log(`   - Reports API: http://localhost:${PORT}/api/reports`);
    console.log(`   - Search API: http://localhost:${PORT}/api/search?q=ultron`);
    console.log(`   - Stats API: http://localhost:${PORT}/api/stats\n`);
  });

  const shutdown = (signal: string) => {
    console.log(`\n🛑 Received ${signal}, shutting down gracefully...`);
    server.close(() => {
      console.log('Server stopped.');
      process.exit(0);
    });
  };

  process.on('SIGTERM', () => shutdown('SIGTERM'));
  process.on('SIGINT', () => shutdown('SIGINT'));
}

// Start if executed directly
if (process.env.NODE_ENV !== 'test') {
  startServer().catch((err) => {
    console.error('Fatal error starting server:', err);
    process.exit(1);
  });
}

export { createApp, startServer };
