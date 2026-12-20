# glaubinet

Read [shared infrastructure rules](../infrastructure/AGENTS.md) and the
[project infrastructure and architecture note](../infrastructure/glaubinet.md)
before infrastructure work. Those sibling links are for local checkout navigation.

## Ownership and files

This public repository owns the glaubi.net Project Hub directory. Edit `index.html`
for cards, categories and copy, `site-assets/hub.css` for styling, and
`site-assets/hub.js` for behavior. Use `site-assets/favicon.svg` for its icon
and `robots.txt` for crawler policy. Linked applications and Cloudflare routing
have separate owners. A directory edit does not deploy or remove an application's route.

The page loads its assets with relative URLs. There is no package manager or
application backend. On `master` pushes and manual dispatch,
`.github/workflows/static.yml` uploads only the directory staged by
`check_assets.py`. Extend the public file list there when adding site resources.
The repository itself is public. Keep credentials, private operational records
and infrastructure evidence outside this checkout.

## Editing and validation

- Preserve existing card markup, category placement and unrelated destinations.
  Update displayed counters when destinations/categories change; count aliases
  according to the current page's convention.
- Check changed URLs and duplicate destinations, and run `git diff --check`.
  For layout changes, inspect desktop and phone rendering. A local preview can
  use `python3 check_assets.py --stage /path/to/new-directory` and serve that
  directory with `python3 -m http.server 8000 --bind 127.0.0.1 --directory /path/to/new-directory`.
- Finish the card reveal within one second regardless of card count. With
  reduced motion enabled, show all cards immediately and disable animation,
  including the status pulse and hover movement.
- Keep fonts and the hub favicon under `site-assets/` with relative URLs; the
  domain-root favicon and `/assets/*` belong to the dashboard. Run
  `python3 check_assets.py` before publication. `robots.txt` is a crawler preference, not access control.
- Keep scripts and styles in local files. The HTML policy also applies at the
  Pages origin. Keep it aligned with the hub proxy's response policy, which
  additionally prevents framing. Test both hosts for CSP violations.
- Route changes require fresh DNS, route and deployed Worker inspection. Preserve
  other application mounts and the shared catch-all; its source is not here.

## Publication and recovery

Commit/push only when requested. Inspect the worktree, stage intended paths only,
commit on the requested/current branch, integrate remote changes with pull/rebase
and push without force. Wait for the Pages workflow for the pushed SHA; verify
local/tracking/remote revision agreement and compare changed content at both
`https://robertzaufall.github.io/glaubinet/` and `https://glaubi.net/`.
Check that `AGENTS.md`, `LOCAL-ASSETS.md`, `check_assets.py` and
`site-assets/fonts/sources.json` return 404 on both hosts.

Recover content with a reviewed revert/new commit and Pages deployment when
authorized. If origin and public responses differ, inspect routing/cache behavior
before changing services. Keep infrastructure observations and verification dates
current in the sibling project note; retain application procedures here.
