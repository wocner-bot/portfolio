# Gallery portfolio

Gallery (UIkit) is the only active site, at `/design/gallery/` and its seven case routes.
The design switcher is removed. Public entry URLs redirect to Gallery. Old Original,
Studio, Editorial and Bold routes are compatibility redirects preserving the page,
query string and anchor. Previous designs remain recoverable from Git history.

## Build

```sh
npm ci --ignore-scripts
python3 build-cases.py
npm run build:designs
npm run check:designs
```

Content sources remain `dist/index.html`, `build-cases.py` and `templates/`.
Gallery styling is in `dist/designs/gallery.css`, with shared rules in
`dist/designs/common.css` and `dist/positioning.css`.
Generated pages in `dist/design/gallery/` should not be edited by hand.
The Greenargus server serves `dist` at wocnerg.greenargus.org; initial DNS setup is pending. See `deploy/greenargus/README.md`. Render remains suspended for billing.
