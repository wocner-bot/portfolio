"""Encode raster assets as WebP; keep originals intact and small UI assets lossless.
Requires Pillow with WebP support. Run before rebuilding case/design pages.
"""
from pathlib import Path
from PIL import Image
import json

root = Path(__file__).resolve().parents[1]
assets = root / 'dist/assets'
report = []
for source in sorted(assets.iterdir()):
    if source.suffix.lower() not in {'.png', '.jpg', '.jpeg'}:
        continue
    target = source.with_suffix('.webp')
    with Image.open(source) as image:
        image.save(target, 'WEBP', lossless=source.suffix.lower() == '.png' and image.width <= 800, quality=92, method=6)
    if target.stat().st_size >= source.stat().st_size:
        target.unlink()
        continue
    report.append({'original': source.name, 'optimized': target.name, 'before': source.stat().st_size, 'after': target.stat().st_size})
# Update both templates and delivered files so future builds retain optimization.
files = list((root / 'dist').rglob('*')) + list((root / 'templates').rglob('*'))
files += [root / 'build-cases.py', root / 'device_markup.py']
for path in files:
    if not path.is_file() or path.suffix not in {'.html', '.css', '.js', '.py'}:
        continue
    old = path.read_text()
    new = old
    for item in report:
        new = new.replace(item['original'], item['optimized'])
    # Hero paths in the case generator use an interpolated slug.
    new = new.replace("hero-{c['slug']}-generated.jpg", "hero-{c['slug']}-generated.webp")
    if new != old:
        path.write_text(new)
(root / 'tools/image-optimization.json').write_text(json.dumps(report, indent=2) + '\n')
before = sum(x['before'] for x in report)
after = sum(x['after'] for x in report)
print(f'{len(report)} images: {before:,} -> {after:,} bytes; saved {100*(1-after/before):.1f}%')
