import fs from 'fs';
import path from 'path';
import { UserState, UserReadingHistoryItem } from './types.js';
import { validateId, sanitizeString, hasPrototypePollution } from './security.js';

export class UserDataManager {
  private filePath: string;
  private defaultState: UserState = {
    bookmarks: [],
    notes: {},
    readingHistory: [],
    preferences: {
      theme: 'obsidian',
      fontSize: 16,
      readingWidth: 'normal',
      fontFamily: 'inter',
    },
    lastUpdated: new Date().toISOString(),
  };

  constructor(customFilePath?: string) {
    if (customFilePath) {
      this.filePath = customFilePath;
    } else {
      const cwd = process.cwd();
      const workspaceRoot = fs.existsSync(path.join(cwd, 'portal')) ? path.join(cwd, 'portal') : cwd;
      this.filePath = path.join(workspaceRoot, 'data', 'user_state.json');
    }
    this.ensureDataDirectory();
  }

  private ensureDataDirectory(): void {
    const dir = path.dirname(this.filePath);
    if (!fs.existsSync(dir)) {
      fs.mkdirSync(dir, { recursive: true });
    }
  }

  public getFilePath(): string {
    return this.filePath;
  }

  /**
   * Loads user state from disk, or returns defaultState
   */
  public load(): UserState {
    this.ensureDataDirectory();
    if (!fs.existsSync(this.filePath)) {
      return { ...this.defaultState };
    }

    try {
      const raw = fs.readFileSync(this.filePath, 'utf-8');
      const parsed = JSON.parse(raw);
      if (hasPrototypePollution(parsed)) {
        console.warn('[UserData] Prototype pollution detected in user state file, using default');
        return { ...this.defaultState };
      }
      return {
        bookmarks: Array.isArray(parsed.bookmarks) ? parsed.bookmarks.filter(validateId) : [],
        notes: typeof parsed.notes === 'object' && parsed.notes !== null ? parsed.notes : {},
        readingHistory: Array.isArray(parsed.readingHistory) ? parsed.readingHistory : [],
        readStatus: typeof parsed.readStatus === 'object' && parsed.readStatus !== null ? parsed.readStatus : {},
        readProgress: typeof parsed.readProgress === 'object' && parsed.readProgress !== null ? parsed.readProgress : {},
        lastReadReportId: typeof parsed.lastReadReportId === 'string' && validateId(parsed.lastReadReportId) ? parsed.lastReadReportId : undefined,
        preferences: parsed.preferences || this.defaultState.preferences,
        lastUpdated: parsed.lastUpdated || new Date().toISOString(),
      };
    } catch (err) {
      console.warn('[UserData] Failed loading user state, returning default:', err);
      return { ...this.defaultState };
    }
  }

  /**
   * Validates and atomically saves user state to disk
   */
  public save(input: unknown): { success: boolean; error?: string; state?: UserState } {
    if (!input || typeof input !== 'object' || Array.isArray(input)) {
      return { success: false, error: 'Invalid payload: expected JSON object' };
    }

    if (hasPrototypePollution(input)) {
      return { success: false, error: 'Malicious payload rejected: prototype pollution detected' };
    }

    const payload = input as Record<string, unknown>;

    // Validate bookmarks
    const bookmarks: string[] = [];
    if ('bookmarks' in payload) {
      if (!Array.isArray(payload.bookmarks)) {
        return { success: false, error: 'Field "bookmarks" must be an array of report IDs' };
      }
      for (const b of payload.bookmarks) {
        if (typeof b === 'string' && validateId(b)) {
          bookmarks.push(b);
        }
      }
    }

    // Validate notes
    const notes: Record<string, string> = {};
    if ('notes' in payload) {
      if (typeof payload.notes !== 'object' || payload.notes === null || Array.isArray(payload.notes)) {
        return { success: false, error: 'Field "notes" must be an object map' };
      }
      for (const [key, val] of Object.entries(payload.notes as Record<string, unknown>)) {
        if (validateId(key) && typeof val === 'string') {
          notes[key] = sanitizeString(val, 50000);
        }
      }
    }

    // Validate reading history
    const readingHistory: UserReadingHistoryItem[] = [];
    if ('readingHistory' in payload) {
      if (!Array.isArray(payload.readingHistory)) {
        return { success: false, error: 'Field "readingHistory" must be an array' };
      }
      for (const item of payload.readingHistory) {
        if (item && typeof item === 'object') {
          const rec = item as Record<string, unknown>;
          if (typeof rec.reportId === 'string' && validateId(rec.reportId)) {
            const rawProgress = typeof rec.progress === 'number' ? rec.progress : 0;
            const progress = Math.max(0, Math.min(1, rawProgress));
            readingHistory.push({
              reportId: rec.reportId,
              lastRead: typeof rec.lastRead === 'string' ? rec.lastRead : new Date().toISOString(),
              progress,
              completed: Boolean(rec.completed || progress >= 0.95),
            });
          }
        }
      }
    }

    // Validate readStatus
    const readStatus: Record<string, string> = {};
    if ('readStatus' in payload && typeof payload.readStatus === 'object' && payload.readStatus !== null) {
      for (const [key, val] of Object.entries(payload.readStatus as Record<string, unknown>)) {
        if (validateId(key) && typeof val === 'string') {
          readStatus[key] = sanitizeString(val, 50);
        }
      }
    }

    // Validate readProgress
    const readProgress: Record<string, number> = {};
    if ('readProgress' in payload && typeof payload.readProgress === 'object' && payload.readProgress !== null) {
      for (const [key, val] of Object.entries(payload.readProgress as Record<string, unknown>)) {
        if (validateId(key) && typeof val === 'number') {
          readProgress[key] = Math.max(0, Math.min(100, val));
        }
      }
    }

    // Validate lastReadReportId
    let lastReadReportId: string | undefined = undefined;
    if (typeof payload.lastReadReportId === 'string' && validateId(payload.lastReadReportId)) {
      lastReadReportId = payload.lastReadReportId;
    }

    // Validate preferences
    const preferences: Record<string, unknown> = {};
    if (payload.preferences && typeof payload.preferences === 'object') {
      const rawPref = payload.preferences as Record<string, unknown>;
      if (typeof rawPref.theme === 'string') preferences.theme = sanitizeString(rawPref.theme, 50);
      if (typeof rawPref.fontSize === 'number') preferences.fontSize = Math.max(10, Math.min(32, rawPref.fontSize));
      if (typeof rawPref.readingWidth === 'string') preferences.readingWidth = sanitizeString(rawPref.readingWidth, 50);
      if (typeof rawPref.fontFamily === 'string') preferences.fontFamily = sanitizeString(rawPref.fontFamily, 50);
    }

    const state: UserState = {
      bookmarks,
      notes,
      readingHistory,
      readStatus,
      readProgress,
      lastReadReportId,
      preferences: Object.keys(preferences).length > 0 ? preferences : this.defaultState.preferences,
      lastUpdated: new Date().toISOString(),
    };

    // Atomic write to prevent file corruption
    try {
      this.ensureDataDirectory();
      const tmpPath = `${this.filePath}.tmp.${Date.now()}`;
      fs.writeFileSync(tmpPath, JSON.stringify(state, null, 2), 'utf-8');
      fs.renameSync(tmpPath, this.filePath);
      return { success: true, state };
    } catch (err) {
      console.error('[UserData] Failed writing user state to disk:', err);
      return { success: false, error: 'Internal storage error writing user state' };
    }
  }
}

export const userData = new UserDataManager();
