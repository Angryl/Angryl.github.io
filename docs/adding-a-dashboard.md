# Adding a dashboard

Every dashboard is its own repository. GitHub serves it at `https://dashboard.kalpaantar.com/<repository-name>/` once Pages is on, because this hub owns the domain.

## 1. Prepare the dashboard repository

| Item | Requirement |
|---|---|
| Name | Lowercase, hyphenated; it becomes the URL path, for example `service-backlog-dashboard` |
| Visibility | Private (needs GitHub Pro or higher for Pages) |
| Page | Self-contained HTML; **relative links only**, because it is served under `/<repository-name>/` |
| Robots | `<meta name="robots" content="noindex, nofollow">` in every page |
| Data | Aggregated counts only; no names, usernames, emails or client names |
| Secrets | GitHub Actions secrets only; never in files |
| Docs | `README.md`, `CLAUDE.md`, `docs/` and CI guard-rails, as in `license-flip-dashboard` |

## 2. Turn on Pages for that repository

1. Settings → Pages → Source: **GitHub Actions** (or a branch, for a static page).
2. Leave **Custom domain empty**.
3. Publish once and open `https://dashboard.kalpaantar.com/<repository-name>/`.

## 3. Add the card to this hub

Copy the License Flip card in `index.html` and change the link, title, description, tags and badge:

```html
<a class="card" href="/<repository-name>/">
  <div class="row">
    <h2>Dashboard title</h2>
    <span class="badge live">Live</span>
  </div>
  <p>One sentence on what it shows and who it is for.</p>
  <div class="meta">
    <span class="tag">Source system</span>
    <span class="tag">Refresh frequency</span>
  </div>
  <span class="open">Open dashboard →</span>
</a>
```

Use `badge soon` and a `<div class="card soon">` (no link) for a dashboard that is not yet live.

## 4. Update the records

- Add a row to the table at the top of `README.md`.
- Add an entry to `CHANGELOG.md`.
- Open a pull request; CI checks the link format and `noindex`.

## Retiring a dashboard

1. Unpublish Pages in the dashboard repository.
2. Remove its card here, or change its badge to "Retired" and remove the link.
3. Update `README.md` and `CHANGELOG.md`.
