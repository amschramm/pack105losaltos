# Pack 105 website

Before changing visual design or artwork, read [docs/DESIGN_GUIDE.md](docs/DESIGN_GUIDE.md). It records the user-approved palette, illustration direction, asset inventory and composition requirements.

Preserve the approved Saturday-morning adventure style and Oak blue/yellow palette. Do not replace activity artwork with primitive SVG placeholders. The Pinewood Derby car must move toward a finish line ahead of it.

This is a buildless static site: content and routes in dist/app.js; CSS in dist/style.css; artwork in dist/assets/. Validate JavaScript with `node --check dist/app.js`, verify asset references, and inspect desktop and narrow layouts after visual changes. GitHub Pages deploys dist/ via .github/workflows/pages.yml. Run python3 scripts/check_site.py as well. Do not add private activity-sheet links or family photos without explicit authorization.
