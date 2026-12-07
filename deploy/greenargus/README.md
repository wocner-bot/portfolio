# Greenargus portfolio hosting

Target: https://wocnerg.greenargus.org
Server: 188.245.12.60 (existing Greenargus Hetzner host)
Site type: static files served by the existing Caddy service; no additional app process.

## Paths

- Active root: `/var/www/wocnerg/current`
- Initial release: `/var/www/wocnerg/releases/20261207-gallery`
- Caddy config: `/etc/caddy/Caddyfile`
- Pre-change backup: `/etc/caddy/Caddyfile.before-wocnerg-20261207`

The original Greenargus, VPN and app routes were preserved. Caddy configuration
validation and reload succeeded. Both greenargus.org and app.greenargus.org returned
HTTP 200 after the change.

## DNS and HTTPS — live

Cloudflare zone: `greenargus.org`

- Type: A
- Name: wocnerg
- IPv4: 188.245.12.60
- Proxy: DNS only for initial certificate issuance
- TTL: Auto

On 2026-12-07 the Cloudflare A record was added and public DNS resolution verified.
Caddy issued the HTTPS certificate. Root navigation opens Gallery; all seven Gallery
case routes, the stylesheet and CV download returned HTTP 200 with TLS verification enabled.
The published homepage was also verified in the browser.

## Future updates

1. Run `python3 build-cases.py`, `npm run build:designs`, `npm run check:designs`.
2. Package only `dist` with `COPYFILE_DISABLE=1 tar --no-xattrs` on macOS.
3. Upload to a new release folder using SSH stdin (SFTP is not enabled here).
4. Extract and set directory permissions 755 / file permissions 644.
5. Switch `/var/www/wocnerg/current` to the verified release.
6. Validate Caddy before any configuration reload. Never replace unrelated routes.
7. Verify https://wocnerg.greenargus.org and the CV download.

Render is still suspended for billing; this server deployment is independent of it.

## Image optimization — 2026-12-08

Active release: `/var/www/wocnerg/releases/20261208-images`.
44 raster images now use WebP: 40,399,871 → 7,705,344 bytes (80.9% smaller).
Original files are retained for future editing. Dimensions and transparency are preserved;
small PNG interfaces use lossless encoding, other images use quality 92.
Run `tools/optimize-images.py` with Pillow/WebP support before rebuilding pages.
The per-image size report is `tools/image-optimization.json`.
