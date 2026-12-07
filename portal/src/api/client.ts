import { ReportItem } from '../types';

export interface CatalogResponse {
  mega: ReportItem[];
  reports: ReportItem[];
  digests: ReportItem[];
  coreDocs: ReportItem[];
  stats?: {
    totalMega?: number;
    totalReports: number;
    totalWords: number;
    categories: Record<string, number>;
  };
}

export async function fetchAllCatalog(): Promise<CatalogResponse> {
  // First attempt backend /api/reports, /api/mega, /api/digests, /api/docs
  try {
    const res = await fetch('/api/reports');
    if (res.ok) {
      const data = await res.json();
      const reports = Array.isArray(data) ? data : data.reports || [];

      // Fetch mega, digests and docs in parallel
      const [megaRes, digestsRes, docsRes] = await Promise.allSettled([
        fetch('/api/mega').then((r) => (r.ok ? r.json() : [])),
        fetch('/api/digests').then((r) => (r.ok ? r.json() : [])),
        fetch('/api/docs').then((r) => (r.ok ? r.json() : [])),
      ]);

      const megaRaw = megaRes.status === 'fulfilled' ? megaRes.value : [];
      const digestsRaw = digestsRes.status === 'fulfilled' ? digestsRes.value : [];
      const docsRaw = docsRes.status === 'fulfilled' ? docsRes.value : [];

      const mega = Array.isArray(megaRaw) ? megaRaw : megaRaw.mega || [];
      const digests = Array.isArray(digestsRaw) ? digestsRaw : digestsRaw.digests || [];
      const coreDocs = Array.isArray(docsRaw) ? docsRaw : docsRaw.docs || [];

      return {
        mega,
        reports,
        digests,
        coreDocs,
      };
    }
  } catch (err) {
    console.warn('API /api/reports not reachable, falling back to static json:', err);
  }

  // Fallback to static /data/reports_catalog.json
  try {
    const res = await fetch('/data/reports_catalog.json');
    if (res.ok) {
      const data = await res.json();
      if (Array.isArray(data)) {
        return {
          mega: data.filter((d: ReportItem) => d.type === 'mega'),
          reports: data.filter((d: ReportItem) => !d.type || d.type === 'report'),
          digests: data.filter((d: ReportItem) => d.type === 'digest'),
          coreDocs: data.filter((d: ReportItem) => d.type === 'core_doc'),
        };
      }
      return {
        mega: data.mega || [],
        reports: data.reports || [],
        digests: data.digests || [],
        coreDocs: data.docs || data.coreDocs || [],
      };
    }
  } catch (err) {
    console.warn('Static /data/reports_catalog.json fallback failed:', err);
  }

  // Return empty fallback
  return {
    mega: [],
    reports: [],
    digests: [],
    coreDocs: [],
  };
}

export async function fetchReportById(id: string): Promise<ReportItem | null> {
  // Try mega first if it starts with number prefix 01_..05_ or is mega file
  if (/^0\d_/.test(id)) {
    try {
      const res = await fetch(`/api/mega/${encodeURIComponent(id)}`);
      if (res.ok) {
        return await res.json();
      }
    } catch {
      // continue
    }
  }

  // Try reports
  try {
    const res = await fetch(`/api/reports/${encodeURIComponent(id)}`);
    if (res.ok) {
      return await res.json();
    }
  } catch {
    // continue
  }

  // Try mega
  try {
    const res = await fetch(`/api/mega/${encodeURIComponent(id)}`);
    if (res.ok) {
      return await res.json();
    }
  } catch {
    // continue
  }

  // Try digests
  try {
    const res = await fetch(`/api/digests/${encodeURIComponent(id)}`);
    if (res.ok) {
      return await res.json();
    }
  } catch {
    // continue
  }

  // Try docs
  try {
    const res = await fetch(`/api/docs/${encodeURIComponent(id)}`);
    if (res.ok) {
      return await res.json();
    }
  } catch {
    // continue
  }

  return null;
}

export async function saveUserDataToBackend(userData: unknown): Promise<void> {
  try {
    await fetch('/api/user-data', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(userData),
    });
  } catch (err) {
    console.warn('Could not sync user-data to server:', err);
  }
}

export async function loadUserDataFromBackend(): Promise<unknown | null> {
  try {
    const res = await fetch('/api/user-data');
    if (res.ok) {
      return await res.json();
    }
  } catch (err) {
    console.warn('Could not load user-data from server:', err);
  }
  return null;
}
