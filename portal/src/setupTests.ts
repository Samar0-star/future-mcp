import '@testing-library/jest-dom';
import { TextEncoder, TextDecoder } from 'util';

// Polyfill TextEncoder and TextDecoder
if (typeof global.TextEncoder === 'undefined') {
  global.TextEncoder = TextEncoder;
  // @ts-expect-error Mocking global TextDecoder
  global.TextDecoder = TextDecoder;
}

// Polyfill window.speechSynthesis & SpeechSynthesisUtterance for tests
if (typeof window !== 'undefined') {
  class MockSpeechSynthesisUtterance {
    text: string;
    rate = 1.0;
    voice = null;
    onstart: (() => void) | null = null;
    onend: (() => void) | null = null;
    onerror: (() => void) | null = null;

    constructor(text = '') {
      this.text = text;
    }
  }

  // @ts-expect-error Mocking global SpeechSynthesisUtterance
  global.SpeechSynthesisUtterance = MockSpeechSynthesisUtterance;
  // @ts-expect-error Mocking window SpeechSynthesisUtterance
  window.SpeechSynthesisUtterance = MockSpeechSynthesisUtterance;

  Object.defineProperty(window, 'speechSynthesis', {
    value: {
      speak: jest.fn(),
      cancel: jest.fn(),
      pause: jest.fn(),
      resume: jest.fn(),
      getVoices: jest.fn().mockReturnValue([]),
      speaking: false,
      paused: false,
      pending: false,
      onvoiceschanged: null,
    },
    writable: true,
  });

  // Polyfill matchMedia
  Object.defineProperty(window, 'matchMedia', {
    writable: true,
    value: jest.fn().mockImplementation((query: string) => ({
      matches: false,
      media: query,
      onchange: null,
      addListener: jest.fn(),
      removeListener: jest.fn(),
      addEventListener: jest.fn(),
      removeEventListener: jest.fn(),
      dispatchEvent: jest.fn(),
    })),
  });

  // Polyfill scrollTo
  window.scrollTo = jest.fn();

  // Polyfill fetch
  if (!global.fetch) {
    (global as unknown as { fetch: typeof fetch }).fetch = jest.fn().mockImplementation(() =>
      Promise.resolve({
        ok: true,
        json: () => Promise.resolve({ reports: [], digests: [], coreDocs: [] }),
      })
    ) as unknown as typeof fetch;
  }
}
