/// <reference types="vitest" />
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

// The build lands inside the Python package, so Flask serves the page and the
// API from one process. In development, `npm run dev` proxies /api to Flask.
//
// BASE_PATH is the path the page is served under, e.g. /search-eval/ behind the
// SciX ingress. It is fixed at build time; the image sets it.
export default defineConfig({
  base: process.env.BASE_PATH ?? '/',
  plugins: [react()],
  build: { outDir: '../search_eval/frontend_dist', emptyOutDir: true },
  server: {
    port: 5173,
    proxy: { '/api': 'http://localhost:8181' },
  },
  test: {
    environment: 'jsdom',
    globals: true,
    setupFiles: ['./src/test-setup.ts'],
  },
});
