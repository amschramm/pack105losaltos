# Pack 105 Los Altos

Static Cub Scout Pack 105 website, with Oak blue and yellow styling and Saturday-morning adventure artwork. Content and routes are in `dist/app.js`, styling in `dist/style.css`, and artwork in `dist/assets/`. Read `AGENTS.md` and `docs/DESIGN_GUIDE.md` before editing.

## GitHub Pages

No domain purchase is needed. The expected default address is https://amschramm.github.io/pack105losaltos/ .

1. Push this source to the repository’s `main` branch.
2. In Settings → Pages → Build and deployment, select **GitHub Actions** as Source.
3. Open Actions → Validate and deploy GitHub Pages. Run the workflow manually if the initial push ran before Pages was enabled.
4. Use the successful deployment’s URL to verify the site.

Pushes to `main` validate JavaScript and assets before deploying only `dist/`. Pull requests validate without deploying, even though the workflow name includes “deploy.” Manual runs deploy only when `main` is selected; runs on other branches only validate. No Cloudflare credentials, custom domain, or additional deployment secrets are needed. The repository’s plan and visibility must support Pages. A custom domain can be added in Pages settings later.

## Local preview and checks

```sh
node --check dist/app.js
python3 scripts/check_site.py
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000 . All site assets use relative paths, so the GitHub Pages repository subpath works.

## Remaining content before public launch

The user confirmed calendar and uniform-guide access, membership fees, the joining process, and the calendar and leader directory. Jiyoung has been removed at the user’s request. Draft notices have been removed, but keep the noindex,nofollow setting until the user explicitly approves search-engine indexing. The pack is choosing a webmaster and shared contact email; contact buttons explain the current arrangement and point prospective families to Scouting America’s directory.

Never add private activity-sheet or information-sheet links, family sign-up data, or personal contact emails. Kristi’s approved illustrated portrait is included; other family portraits and original photographs are not.
