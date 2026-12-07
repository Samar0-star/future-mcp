import {
  loadUserPreferences,
  saveUserPreferences,
  loadUserState,
  saveUserState,
  DEFAULT_PREFERENCES,
  DEFAULT_USER_STATE,
} from '../utils/storage';
import { UserPreferences, UserState } from '../types';

describe('Storage Utility Tests', () => {
  beforeEach(() => {
    localStorage.clear();
    jest.clearAllMocks();
  });

  test('loadUserPreferences returns defaults when empty', () => {
    const prefs = loadUserPreferences();
    expect(prefs).toEqual(DEFAULT_PREFERENCES);
  });

  test('saveUserPreferences and loadUserPreferences persist data', () => {
    const customPrefs: UserPreferences = {
      theme: 'sepia',
      fontFamily: 'mono',
      fontSize: 18,
      readingWidth: 'wide',
      speechRate: 1.2,
      viewMode: 'split',
    };
    saveUserPreferences(customPrefs);
    const loaded = loadUserPreferences();
    expect(loaded).toEqual(customPrefs);
  });

  test('loadUserState returns defaults when empty', () => {
    const state = loadUserState();
    expect(state).toEqual(DEFAULT_USER_STATE);
  });

  test('saveUserState and loadUserState persist bookmarks and status', () => {
    const customState: UserState = {
      bookmarks: ['REPORT_105', 'REPORT_1'],
      readStatus: { REPORT_105: 'completed' },
      notes: { REPORT_105: 'Adversarial Scholar-Prosecutor dialectic' },
      readProgress: { REPORT_105: 100 },
      lastReadReportId: 'REPORT_105',
      openTabs: [
        {
          id: 'REPORT_105',
          title: 'Ultron 2.0',
          reportNumber: 105,
        },
      ],
      activeTabId: 'REPORT_105',
    };
    saveUserState(customState);
    const loaded = loadUserState();
    expect(loaded.bookmarks).toContain('REPORT_105');
    expect(loaded.readStatus['REPORT_105']).toBe('completed');
    expect(loaded.notes['REPORT_105']).toBe('Adversarial Scholar-Prosecutor dialectic');
    expect(loaded.readProgress['REPORT_105']).toBe(100);
    expect(loaded.openTabs.length).toBe(1);
    expect(loaded.activeTabId).toBe('REPORT_105');
  });
});
