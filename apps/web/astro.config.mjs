import { defineConfig } from 'astro/config';

// Links are made relative after the build (scripts/relativize.mjs), so the same build
// works on GitHub Pages under /10th-sslc-edu/, at a custom domain, or as a file preview.
export default defineConfig({
  site: process.env.ACE_SITE || 'https://saksaud7.github.io',
  trailingSlash: 'always',
  build: { format: 'directory', assets: 'assets' },
  devToolbar: { enabled: false },
});
