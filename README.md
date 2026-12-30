# midhun.tech

Static multi-page website: HTML, CSS and vanilla JavaScript (ES modules), for Firebase Hosting.
No framework, no npm packages, no build needed to deploy: `public/` is complete.

## Layout

    public/            the deployable site
      assets/css|js    styles and scripts
      assets/data      JSON content (tools, articles, projects, ventures, profile, resources)
    src/pages          page bodies (first line holds title, description and URL)
    src/articles       article bodies
    src/site.json      site URL, name, Search Console verification token
    scripts/build.py   regenerates the HTML (shared header, footer and SEO tags live here)
    tests/             unit tests for the calculation logic
    firebase.json      hosting, caching and security headers

## Preview locally

    python3 -m http.server 8080 --directory public

Open http://localhost:8080. Opening the files directly will not work (paths are root-relative).
For a preview with Firebase headers: `firebase emulators:start --only hosting`.

## Editing content

Run `python3 scripts/build.py` (Python 3.9+) after changing anything in `src/`, the data JSON,
or the header/footer in `scripts/build.py`. Do not hand-edit generated HTML; it gets overwritten.

* **Profile:** `assets/data/profile.json`. Photos are `assets/images/midhun-home.jpg`
  and `midhun-about.jpg` (880×1040).
* **Article:** add an entry to `articles.json` and a body at `src/articles/<slug>.html` using `<h2>` headings.
  Set `"demo": false` for real posts: that removes the demo notice and `noindex`, adds BlogPosting
  data and lists the page in the sitemap. Keep `"featured": true` on one article.
  Delete demo entries (and their `public/blog/<slug>/` folders) once you have real ones.
* **Project:** `projects.json`. Empty `liveUrl`/`githubUrl` show as "not available".
  Each project has `status`; use "Sample" only for demonstrations.
* **Venture:** `ventures.json`, with status Concept, In Development or Available.
* **New tool:** (1) add an entry to `tools.json` (`status: "available"`, `url`, `icon`);
  (2) add a page in `src/pages/tools/<name>/index.html` (copy an existing one);
  (3) add pure logic to `calculators.js` and a UI function in `tools.js` named after `data-tool`;
  (4) add a new icon path to `ICONS` in `build.py` if needed; (5) build and test.
* **Affiliate product:** add to `affiliates` in `resources.json`:
  `{"name":"","description":"","label":"","image":"/assets/images/...","url":"https://..."}`.

## Configuration

| Setting | Where | State |
|---|---|---|
| Firebase project | `.firebaserc` | `midhun-tech` |
| Contact email, social links | `assets/js/config.js` | set |
| Google Analytics 4 | `config.js` → `analytics.ga4Id` | set, loads after consent |
| Newsletter endpoint | `config.js` → `newsletter.endpoint` (and CSP `connect-src`) | not set |
| AdSense | `config.js` → `ads` | off |
| Search Console token | `src/site.json` | not set |

The Firebase JavaScript SDK is not used: the measurement ID is enough for Analytics on a static site.

## Enabling ads later

Set `ads` in `config.js`, then widen the Content-Security-Policy in `firebase.json` following Google's
current AdSense guidance, update the Privacy Policy, add `public/ads.txt`, and check whether you need a
Google-certified consent platform for EEA, UK or Swiss visitors (the built-in banner is not one).

## Deploy

Manual: `npm install -g firebase-tools`, `firebase login`, `firebase deploy --only hosting`.

Automatic: `.github/workflows/deploy.yml` builds, tests and deploys on every push to `main`. It needs the
repository secret `FIREBASE_SERVICE_ACCOUNT_MIDHUN_TECH`, created by `firebase init hosting:github`.
Answer **No** to the build-script and deploy-on-merge questions, and do not overwrite existing files.

Custom domain: Firebase console → Hosting → Add custom domain → `midhun.tech`, then add the DNS records shown.

## Tests

    node --test tests/*.test.mjs

## Third-party dependencies

| Item | Licence | Notes |
|---|---|---|
| Inter (self-hosted Latin subset) | SIL OFL 1.1 | `assets/fonts/INTER-LICENSE.txt` |
| Space Grotesk (Google Fonts) | SIL OFL 1.1 | Falls back to Inter. To self-host, add the file, an `@font-face`, and remove the Google links and CSP entries |
| QR encoder by Kazuhiko Arase | MIT | `assets/js/vendor/qrcode.js`; loaded only when generating a code |

## Later phases

* **Firestore blog / CMS:** keep the article fields in `articles.json` as the schema. Prefer generating
  static pages from Firestore at publish time over rendering in the browser, to keep SEO.
* **Accounts, payments:** add Firebase Auth and Cloud Functions as separate modules; never put secrets
  in `public/`. Verify payments and entitlements on the server.

Privacy Policy and Terms are starting templates; have them reviewed before launch.
