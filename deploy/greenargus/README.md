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

## DNS needed before public access

Cloudflare zone: `greenargus.org`

- Type: A
- Name: wocnerg
- IPv4: 188.245.12.60
- Proxy: DNS only for initial certificate issuance
- TTL: Auto

As of this deployment the hostname returns NXDOMAIN. Cloudflare login is required
to add the record. Caddy is configured for automatic HTTPS and retries certificate
issuance. After DNS is visible, verify TLS and all Gallery routes publicly.

## Future updates

1. Run `python3 build-cases.py`, `npm run build:designs`, `npm run check:designs`.
2. Package only `dist` with `COPYFILE_DISABLE=1 tar --no-xattrs` on macOS.
3. Upload to a new release folder using SSH stdin (SFTP is not enabled here).
4. Extract and set directory permissions 755 / file permissions 644.
5. Switch `/var/www/wocnerg/current` to the verified release.
6. Validate Caddy before any configuration reload. Never replace unrelated routes.
7. Verify https://wocnerg.greenargus.org and the CV download.

Render is still suspended for billing; this server deployment is independent of it.
