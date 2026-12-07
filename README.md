# Kalpaantar dashboards hub

[![CI](https://github.com/Angryl/angryl.github.io/actions/workflows/ci.yml/badge.svg)](https://github.com/Angryl/angryl.github.io/actions/workflows/ci.yml)

The landing page at **<https://dashboard.kalpaantar.com>** that lists every published dashboard. This repository is the GitHub **user site** for `Angryl`, so it owns the custom domain; every other repository with GitHub Pages turned on is served under the same domain at its repository name.

| Dashboard | Repository | Address | Status |
|---|---|---|---|
| License Flip | `license-flip-dashboard` (private) | <https://dashboard.kalpaantar.com/license-flip-dashboard/> | Live |

## How the domain works

```mermaid
flowchart LR
    U[Browser] -->|dashboard.kalpaantar.com| DNS[GoDaddy DNS<br/>CNAME dashboard → angryl.github.io]
    DNS --> GP[GitHub Pages]
    GP -->|/| HUB[angryl.github.io<br/>this repository]
    GP -->|/license-flip-dashboard/| LF[license-flip-dashboard]
    GP -->|/next-dashboard/| NEXT[next dashboard repository]
```

- One DNS record serves every dashboard.
- Dashboard repositories turn Pages on but leave **Custom domain empty**.
- `robots.txt` here applies to the whole domain, so no dashboard is indexed by search engines.

## Requirements

| Item | Requirement |
|---|---|
| GitHub account | `Angryl`, on GitHub Pro or higher if any dashboard repository is private |
| Domain | `kalpaantar.com`, registered at GoDaddy |
| DNS | CNAME record: host `dashboard`, value `angryl.github.io` |
| Domain verification | `kalpaantar.com` verified under GitHub profile → Settings → Pages |

## Configuration

| Setting | Value |
|---|---|
| Repository name | `angryl.github.io` (must match the account name for a user site) |
| Settings → Pages → Source | Deploy from a branch: `main`, folder `/ (root)` |
| Settings → Pages → Custom domain | `dashboard.kalpaantar.com` |
| Settings → Pages → Enforce HTTPS | On, once the certificate is issued |
| Settings → Branches → `main` | Require a pull request and passing `CI` |

## Setup

1. Create the repository `angryl.github.io` and push these files to `main`.
2. Settings → Pages → Source: deploy from branch `main`, `/ (root)`.
3. In GoDaddy DNS for kalpaantar.com, add a **CNAME** record: host `dashboard`, value `angryl.github.io`, TTL 1 hour.
4. Settings → Pages → Custom domain: `dashboard.kalpaantar.com`. Wait for the DNS check to pass, then tick **Enforce HTTPS**.
5. GitHub profile → Settings → Pages → **Add a domain**: `kalpaantar.com`. Add the TXT record GitHub shows in GoDaddy, then click **Verify**. This stops anyone else from using a kalpaantar.com subdomain on GitHub Pages.

DNS changes usually take minutes, sometimes up to 24 hours. Certificate issuance can take up to an hour after DNS resolves.

## Adding a dashboard

See [docs/adding-a-dashboard.md](docs/adding-a-dashboard.md). In short: publish the new repository with GitHub Pages and no custom domain, then add one card to `index.html`.

## Repository layout

```text
.
├── .github/
│   ├── workflows/ci.yml        # Checks domain, links, noindex, personal data
│   ├── CODEOWNERS
│   ├── dependabot.yml
│   └── pull_request_template.md
├── docs/
│   └── adding-a-dashboard.md
├── scripts/
│   └── validate.py             # Guard-rails used by CI
├── .editorconfig
├── .nojekyll                   # Serve files as-is, no Jekyll build
├── 404.html                    # Shown for unknown paths on the domain
├── assets/                     # Logo, favicon.svg, apple-touch-icon.png
├── CHANGELOG.md
├── CNAME                       # dashboard.kalpaantar.com
├── LICENSE
├── README.md
├── favicon.ico
├── index.html                  # The hub page
└── robots.txt                  # Blocks crawlers for the whole domain
```

## Rules

- Card links are **relative** (`/license-flip-dashboard/`), never full URLs to other hosts.
- No client names, personal data or secrets on any page. Every page on this domain is public to anyone with the link.
- Every page keeps `<meta name="robots" content="noindex, nofollow">`.

## License

Proprietary. All rights reserved. See [LICENSE](LICENSE).
