import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Base configurable pour GitHub Pages (ex: VITE_BASE_PATH=/D4-ML/) ou './' par défaut
const base = process.env.VITE_BASE_PATH || './';

export default defineConfig({
  base,
  plugins: [react()],
  build: {
    outDir: 'dist',
    sourcemap: false,
    target: 'es2022',
  },
  server: {
    host: true,
    port: 5173,
  },
});
