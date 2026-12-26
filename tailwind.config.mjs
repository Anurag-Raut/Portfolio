import typography from '@tailwindcss/typography';

/** @type {import('tailwindcss').Config} */
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,ts,tsx}'],
  theme: {
    // Square corners everywhere, to match the Signalis-inspired look.
    borderRadius: { DEFAULT: '0', lg: '0', full: '0' },
    extend: {
      colors: {
        canvas: '#0b0b0d',
        text: '#e6e1d6',
        muted: '#a39d92',
        border: '#3a3432',
        signal: '#c8141a',
        accent: '#ff2e2e',
        surface: '#1a1919',
        'surface-hover': '#4a4442',
        'accent-secondary': '#0bade0',
      },
      fontFamily: {
        pixel: ['DotGothic16', 'JetBrains Mono', 'monospace'],
        display: ['Barlow Condensed', 'Arial Narrow', 'sans-serif'],
        sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'ui-monospace', 'SFMono-Regular', 'monospace'],
      },
      maxWidth: {
        content: '768px',
        wide: '1024px',
      },
    },
  },
  plugins: [typography],
};
