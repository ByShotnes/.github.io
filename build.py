from hashlib import sha256
import json
from datetime import datetime
from pathlib import Path
from shutil import copy
from tempfile import TemporaryDirectory
from html import escape
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()
stage = TemporaryDirectory(dir='.')
out = Path(stage.name)
(out / 'photos').mkdir(parents=True)
for asset in ('style.css', 'script.js'):
    copy(asset, out)

fallback_dates = json.loads(Path('photo-dates.json').read_text(encoding='utf-8'))


def capture_order(path):
    with Image.open(path) as source:
        exif = source.getexif().get_ifd(34665)
        value = exif.get(36867) or exif.get(36868)
    try:
        date = datetime.strptime(str(value).strip(' \0'), '%Y:%m:%d %H:%M:%S')
    except ValueError:
        fallback = fallback_dates.get(path.as_posix())
        date = datetime.fromisoformat(fallback) if fallback else datetime.min
    return date, str(path).casefold(), str(path)


paths = []
for path in Path('images').rglob('*'):
    if not path.is_file() or path.suffix.lower() not in {
        '.jpg', '.jpeg', '.jfif', '.png', '.webp', '.avif', '.heic', '.heif', '.gif', '.tif', '.tiff', '.bmp'
    }:
        continue
    paths.append(path)

cards = []
for n, path in enumerate(sorted(paths, key=capture_order, reverse=True), 1):
    print(escape(str(path)))
    key = sha256(path.read_bytes()).hexdigest()[:20]
    with Image.open(path) as source:
        photo = ImageOps.exif_transpose(source).convert('RGB')
        # Keep the RGB color profile without copying EXIF or GPS metadata.
        profile = source.info.get('icc_profile') if source.mode in ('RGB', 'RGBA') else None
        photo.info.clear()
        photo.thumbnail((2400, 2400), Image.Resampling.LANCZOS)
        photo.save(out / f'photos/{key}.webp', quality=88, icc_profile=profile)
        photo.thumbnail((900, 1200), Image.Resampling.LANCZOS)
        photo.save(out / f'photos/{key}-small.webp', quality=82, icc_profile=profile)
        cards.append(f'<a href="photos/{key}.webp"><img src="photos/{key}-small.webp" '
                     f'width="{photo.width}" height="{photo.height}" loading="lazy" '
                     f'alt="SHOTnes, fotografi {n}"></a>')

template = Path('index.html').read_text(encoding='utf-8')
for asset in ('style.css', 'script.js'):
    version = sha256((out / asset).read_bytes()).hexdigest()[:12]
    template = template.replace(f'"{asset}"', f'"{asset}?v={version}"')
gallery = '\n'.join(cards) or '<p>Ingen bilder ennå.</p>'
(out / 'index.html').write_text(template.replace('<!-- gallery -->', gallery), encoding='utf-8')
# Keep the current preview available until the entire build succeeds.
site = Path('_site')
(site / 'photos').mkdir(parents=True, exist_ok=True)
photos = list((out / 'photos').glob('*.webp'))
expected = {p.name for p in photos}
for file in photos:
    file.replace(site / 'photos' / file.name)
for asset in ('style.css', 'script.js', 'index.html'):
    (out / asset).replace(site / asset)
for old in (site / 'photos').glob('*.webp'):
    if old.name not in expected:
        old.unlink()
stage.cleanup()
print(f'{len(cards)} bilder')
