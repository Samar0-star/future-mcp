/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        obsidian: {
          950: '#06080c',
          900: '#0a0d14',
          850: '#0f141f',
          800: '#141b2a',
          700: '#1e293b',
          600: '#334155',
        },
        cyber: {
          bg: '#030a06',
          panel: '#07160d',
          neon: '#00ff88',
          cyan: '#00e5ff',
          pink: '#ff0055',
          yellow: '#ffe600',
          border: 'rgba(0, 255, 136, 0.25)',
        },
        sepia: {
          bg: '#fbf7ee',
          surface: '#f4ede0',
          card: '#eee5d3',
          border: '#decbb0',
          text: '#3b2f20',
          muted: '#7a6851',
          accent: '#b45309',
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
        serif: ['Merriweather', 'Georgia', 'serif'],
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
      },
    },
  },
  plugins: [],
}
