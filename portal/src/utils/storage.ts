import { UserPreferences, UserState, ThemeMode, FontFamily, ReadingWidth, ViewMode } from '../types';

const STORAGE_KEY_USER_STATE = 'future_os_user_state_v2';
const STORAGE_KEY_PREFERENCES = 'future_os_preferences_v2';

export const DEFAULT_PREFERENCES: UserPreferences = {
  theme: 'dark',
  fontFamily: 'inter',
  fontSize: 16,
  readingWidth: 'fullscreen',
  speechRate: 1.0,
  viewMode: 'tabs',
};

export const DEFAULT_USER_STATE: UserState = {
  bookmarks: [],
  readStatus: {},
  notes: {},
  readProgress: {},
  openTabs: [],
  activeTabId: null,
};

export function loadUserPreferences(): UserPreferences {
  if (typeof window === 'undefined') return DEFAULT_PREFERENCES;
  try {
    const raw = localStorage.getItem(STORAGE_KEY_PREFERENCES);
    if (!raw) return DEFAULT_PREFERENCES;
    const parsed = JSON.parse(raw);
    const validThemes: ThemeMode[] = ['dark', 'light', 'sepia'];
    return {
      theme: validThemes.includes(parsed.theme) ? parsed.theme : 'dark',
      fontFamily: (['inter', 'serif', 'mono'].includes(parsed.fontFamily)
        ? parsed.fontFamily
        : 'inter') as FontFamily,
      fontSize: typeof parsed.fontSize === 'number' ? parsed.fontSize : 16,
      readingWidth: (['normal', 'wide', 'fullscreen'].includes(parsed.readingWidth)
        ? parsed.readingWidth
        : 'fullscreen') as ReadingWidth,
      speechRate: typeof parsed.speechRate === 'number' ? parsed.speechRate : 1.0,
      viewMode: (['tabs', 'split', 'compare', 'catalog'].includes(parsed.viewMode)
        ? parsed.viewMode
        : 'tabs') as ViewMode,
    };
  } catch (e) {
    console.warn('Failed to load user preferences from localStorage:', e);
    return DEFAULT_PREFERENCES;
  }
}

export function saveUserPreferences(prefs: UserPreferences): void {
  if (typeof window === 'undefined') return;
  try {
    localStorage.setItem(STORAGE_KEY_PREFERENCES, JSON.stringify(prefs));
  } catch (e) {
    console.warn('Failed to save user preferences:', e);
  }
}

export function loadUserState(): UserState {
  if (typeof window === 'undefined') return DEFAULT_USER_STATE;
  try {
    const raw = localStorage.getItem(STORAGE_KEY_USER_STATE);
    if (!raw) return DEFAULT_USER_STATE;
    const parsed = JSON.parse(raw);
    return {
      bookmarks: Array.isArray(parsed.bookmarks) ? parsed.bookmarks : [],
      readStatus: parsed.readStatus && typeof parsed.readStatus === 'object' ? parsed.readStatus : {},
      notes: parsed.notes && typeof parsed.notes === 'object' ? parsed.notes : {},
      readProgress: parsed.readProgress && typeof parsed.readProgress === 'object' ? parsed.readProgress : {},
      lastReadReportId: parsed.lastReadReportId,
      openTabs: Array.isArray(parsed.openTabs) ? parsed.openTabs : [],
      activeTabId: typeof parsed.activeTabId === 'string' ? parsed.activeTabId : null,
    };
  } catch (e) {
    console.warn('Failed to load user state from localStorage:', e);
    return DEFAULT_USER_STATE;
  }
}

export function saveUserState(state: UserState): void {
  if (typeof window === 'undefined') return;
  try {
    localStorage.setItem(STORAGE_KEY_USER_STATE, JSON.stringify(state));
  } catch (e) {
    console.warn('Failed to save user state to localStorage:', e);
  }
}
