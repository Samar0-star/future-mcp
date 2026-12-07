import request from 'supertest';
import os from 'os';
import path from 'path';
import { createApp } from '../app';
import { catalog } from '../catalog';
import { UserDataManager } from '../userData';
import { Application } from 'express';

describe('Future OS Reader - Server API Test Suite', () => {
  let app: Application;
  let testUserData: UserDataManager;

  beforeAll(async () => {
    // Initialize catalog before running tests
    await catalog.initialize();
    const testFile = path.join(os.tmpdir(), `test_user_state_${Date.now()}_${Math.random()}.json`);
    testUserData = new UserDataManager(testFile);
    app = createApp(testUserData);
  });

  describe('Health & Security Headers', () => {
    it('GET /api/health should return status 200 and valid corpus metrics', async () => {
      const res = await request(app).get('/api/health');
      expect(res.status).toBe(200);
      expect(res.body).toHaveProperty('status', 'ok');
      expect(res.body).toHaveProperty('uptime');
      expect(res.body).toHaveProperty('corpus');
      expect(res.body.corpus.totalReports).toBeGreaterThan(0);
      expect(res.body.corpus).toHaveProperty('totalMega');
      expect(res.body.corpus.totalMega).toBe(5);
    });

    it('Should include OWASP standard security headers', async () => {
      const res = await request(app).get('/api/health');
      expect(res.headers['x-content-type-options']).toBe('nosniff');
      expect(res.headers['x-frame-options']).toBe('SAMEORIGIN');
      expect(res.headers['x-xss-protection']).toBe('1; mode=block');
      expect(res.headers['content-security-policy']).toBeDefined();
    });
  });

  describe('GET /api/reports', () => {
    it('should return 200 with list of indexed reports', async () => {
      const res = await request(app).get('/api/reports');
      expect(res.status).toBe(200);
      expect(res.body).toHaveProperty('count');
      expect(res.body).toHaveProperty('reports');
      expect(Array.isArray(res.body.reports)).toBe(true);
      expect(res.body.count).toBeGreaterThan(50);

      const firstReport = res.body.reports[0];
      expect(firstReport).toHaveProperty('id');
      expect(firstReport).toHaveProperty('title');
      expect(firstReport).toHaveProperty('category');
      expect(firstReport).toHaveProperty('tags');
      expect(firstReport).toHaveProperty('wordCount');
      expect(firstReport).toHaveProperty('readingTimeMinutes');
      expect(firstReport).toHaveProperty('summary');
      expect(firstReport).toHaveProperty('sections');
      // Listing should omit huge content field for speed
      expect(firstReport.content).toBeUndefined();
    });

    it('should support filtering reports by category', async () => {
      const resAll = await request(app).get('/api/reports');
      const sampleCategory = resAll.body.reports[0].category;

      const resFiltered = await request(app).get(`/api/reports?category=${encodeURIComponent(sampleCategory)}`);
      expect(resFiltered.status).toBe(200);
      expect(resFiltered.body.reports.length).toBeGreaterThan(0);
      for (const r of resFiltered.body.reports) {
        expect(r.category.toLowerCase()).toBe(sampleCategory.toLowerCase());
      }
    });
  });

  describe('GET /api/reports/:id', () => {
    it('should return 200 and full report content for a valid report ID', async () => {
      const resList = await request(app).get('/api/reports');
      const targetId = resList.body.reports[0].id;

      const res = await request(app).get(`/api/reports/${targetId}`);
      expect(res.status).toBe(200);
      expect(res.body.id).toBe(targetId);
      expect(res.body).toHaveProperty('content');
      expect(typeof res.body.content).toBe('string');
      expect(res.body.content.length).toBeGreaterThan(100);
      expect(Array.isArray(res.body.sections)).toBe(true);
    });

    it('should support fetching report by short ID (REPORT_105) or number (105)', async () => {
      const resShort = await request(app).get('/api/reports/REPORT_105');
      expect(resShort.status).toBe(200);
      expect(resShort.body.reportNumber).toBe(105);
      expect(resShort.body).toHaveProperty('content');

      const resNum = await request(app).get('/api/reports/105');
      expect(resNum.status).toBe(200);
      expect(resNum.body.reportNumber).toBe(105);
      expect(resNum.body).toHaveProperty('content');
    });

    it('should return 404 for a non-existent report ID', async () => {
      const res = await request(app).get('/api/reports/REPORT_DOES_NOT_EXIST_99999');
      expect(res.status).toBe(404);
      expect(res.body).toHaveProperty('error');
    });

    it('OWASP: should reject path traversal attempts with 400 Bad Request', async () => {
      const traversalAttempts = [
        '../../etc/passwd',
        '..%2F..%2Fetc%2Fpasswd',
        '..\\windows\\system32',
        'validId/../../secret',
        'id\0nullbyte',
        'id;rm -rf /',
      ];

      for (const attack of traversalAttempts) {
        const res = await request(app).get(`/api/reports/${encodeURIComponent(attack)}`);
        expect([400, 404]).toContain(res.status);
      }
    });
  });

  describe('GET /api/mega', () => {
    it('should return 200 and list all 5 mega synthesis master monographs', async () => {
      const res = await request(app).get('/api/mega');
      expect(res.status).toBe(200);
      expect(res.body).toHaveProperty('count', 5);
      expect(res.body).toHaveProperty('mega');
      expect(Array.isArray(res.body.mega)).toBe(true);
      expect(res.body.mega.length).toBe(5);

      const first = res.body.mega[0];
      expect(first).toHaveProperty('id');
      expect(first).toHaveProperty('title');
      expect(first.category).toBe('Mega Knowledge Synthesis');
      expect(first.content).toBeUndefined(); // Listing omits full content
    });

    it('should return individual mega monograph with full content and sections', async () => {
      const res = await request(app).get('/api/mega/01_COMPUTE_ENERGY_AND_PHYSICAL_INFRASTRUCTURE');
      expect(res.status).toBe(200);
      expect(res.body.id).toBe('01_COMPUTE_ENERGY_AND_PHYSICAL_INFRASTRUCTURE');
      expect(res.body).toHaveProperty('content');
      expect(res.body.content.length).toBeGreaterThan(1000);
      expect(Array.isArray(res.body.sections)).toBe(true);
      expect(res.body.sections.length).toBeGreaterThan(0);
    });

    it('should resolve mega documents through /api/reports/:id as fallback', async () => {
      const res = await request(app).get('/api/reports/05_CROSS_DOMAIN_MASTER_SYNTHESIS_AND_PROBABILITY_ATLAS');
      expect(res.status).toBe(200);
      expect(res.body.id).toBe('05_CROSS_DOMAIN_MASTER_SYNTHESIS_AND_PROBABILITY_ATLAS');
      expect(res.body).toHaveProperty('content');
    });
  });

  describe('GET /api/digests', () => {
    it('should return 200 and list all nightly digests', async () => {
      const res = await request(app).get('/api/digests');
      expect(res.status).toBe(200);
      expect(res.body).toHaveProperty('count');
      expect(res.body).toHaveProperty('digests');
      expect(Array.isArray(res.body.digests)).toBe(true);
      expect(res.body.count).toBeGreaterThanOrEqual(15);
    });

    it('should return individual digest content by ID', async () => {
      const listRes = await request(app).get('/api/digests');
      const digestId = listRes.body.digests[0].id;

      const res = await request(app).get(`/api/digests/${digestId}`);
      expect(res.status).toBe(200);
      expect(res.body.id).toBe(digestId);
      expect(res.body).toHaveProperty('content');
      expect(res.body.content.length).toBeGreaterThan(50);
    });
  });

  describe('GET /api/docs', () => {
    it('should return 200 and list core strategy docs', async () => {
      const res = await request(app).get('/api/docs');
      expect(res.status).toBe(200);
      expect(res.body).toHaveProperty('count');
      expect(res.body).toHaveProperty('docs');
      expect(res.body.count).toBeGreaterThan(0);
    });

    it('should return individual doc content by ID', async () => {
      const listRes = await request(app).get('/api/docs');
      const docId = listRes.body.docs[0].id;

      const res = await request(app).get(`/api/docs/${docId}`);
      expect(res.status).toBe(200);
      expect(res.body.id).toBe(docId);
      expect(res.body).toHaveProperty('content');
    });
  });

  describe('GET /api/search', () => {
    it('should return 200 with empty list when query is empty', async () => {
      const res = await request(app).get('/api/search?q=');
      expect(res.status).toBe(200);
      expect(res.body.results).toEqual([]);
      expect(res.body.count).toBe(0);
    });

    it('should return matching search results with scores and snippets', async () => {
      const res = await request(app).get('/api/search?q=Ultron');
      expect(res.status).toBe(200);
      expect(res.body.count).toBeGreaterThan(0);
      const topResult = res.body.results[0];
      expect(topResult).toHaveProperty('id');
      expect(topResult).toHaveProperty('title');
      expect(topResult).toHaveProperty('score');
      expect(topResult.score).toBeGreaterThan(0);
      expect(topResult).toHaveProperty('snippet');
    });

    it('should return 0 results gracefully for an unmatched query', async () => {
      const res = await request(app).get('/api/search?q=xyznonexistentterm998877');
      expect(res.status).toBe(200);
      expect(res.body.count).toBe(0);
      expect(res.body.results).toEqual([]);
    });
  });

  describe('GET /api/stats', () => {
    it('should return aggregate corpus statistics', async () => {
      const res = await request(app).get('/api/stats');
      expect(res.status).toBe(200);
      expect(res.body).toHaveProperty('totalReports');
      expect(res.body).toHaveProperty('totalDigests');
      expect(res.body).toHaveProperty('totalDocs');
      expect(res.body).toHaveProperty('totalWords');
      expect(res.body).toHaveProperty('categoryCounts');
      expect(res.body).toHaveProperty('tagCounts');
      expect(res.body.totalReports).toBeGreaterThan(50);
      expect(res.body.totalWords).toBeGreaterThan(50000);
    });
  });

  describe('GET & POST /api/user-data', () => {
    it('GET /api/user-data should return valid user state', async () => {
      const res = await request(app).get('/api/user-data');
      expect(res.status).toBe(200);
      expect(res.body).toHaveProperty('bookmarks');
      expect(res.body).toHaveProperty('notes');
      expect(res.body).toHaveProperty('readingHistory');
      expect(Array.isArray(res.body.bookmarks)).toBe(true);
      expect(typeof res.body.notes).toBe('object');
      expect(Array.isArray(res.body.readingHistory)).toBe(true);
    });

    it('POST /api/user-data should validate and save user state', async () => {
      const payload = {
        bookmarks: ['REPORT_105_Ultron_2_Production_Architecture_Specification_Late2026'],
        notes: {
          REPORT_105_Ultron_2_Production_Architecture_Specification_Late2026: 'Key insight: Scholar-Prosecutor dialectic engine.',
        },
        readingHistory: [
          {
            reportId: 'REPORT_105_Ultron_2_Production_Architecture_Specification_Late2026',
            progress: 0.75,
            lastRead: new Date().toISOString(),
          },
        ],
        preferences: {
          theme: 'obsidian',
          fontSize: 18,
        },
      };

      const postRes = await request(app).post('/api/user-data').send(payload);
      expect(postRes.status).toBe(200);
      expect(postRes.body.status).toBe('saved');
      expect(postRes.body.state.bookmarks).toContain('REPORT_105_Ultron_2_Production_Architecture_Specification_Late2026');

      // Verify persistence with GET
      const getRes = await request(app).get('/api/user-data');
      expect(getRes.status).toBe(200);
      expect(getRes.body.bookmarks).toContain('REPORT_105_Ultron_2_Production_Architecture_Specification_Late2026');
      expect(getRes.body.notes['REPORT_105_Ultron_2_Production_Architecture_Specification_Late2026']).toBe(
        'Key insight: Scholar-Prosecutor dialectic engine.'
      );
    });

    it('POST /api/user-data should reject invalid payload schema', async () => {
      const invalidPayload = {
        bookmarks: 'not-an-array',
      };
      const res = await request(app).post('/api/user-data').send(invalidPayload);
      expect(res.status).toBe(400);
      expect(res.body).toHaveProperty('error');
    });

    it('OWASP: POST /api/user-data should reject prototype pollution attacks', async () => {
      const maliciousPayload = JSON.parse('{"__proto__": {"polluted": true}, "bookmarks": []}');
      const res = await request(app).post('/api/user-data').send(maliciousPayload);
      expect(res.status).toBe(400);
      expect(res.body.error).toContain('prototype pollution');
    });
  });

  describe('Unknown Routes', () => {
    it('should return 404 for unknown API routes', async () => {
      const res = await request(app).get('/api/unknown-endpoint-xyz');
      expect(res.status).toBe(404);
      expect(res.body).toHaveProperty('error');
    });
  });
});
