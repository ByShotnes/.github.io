from pathlib import Path
from shutil import copy, rmtree
from html import escape
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()
out = Path('_site')
if out.exists():
    rmtree(out)
(out / 'photos').mkdir(parents=True)
for asset in ('style.css', 'script.js'):
    copy(asset, out)

cards = []
for path in sorted(Path('images').rglob('*'), key=lambda p: str(p).casefold()):
    if not path.is_file() or path.suffix.lower() not in {
        '.jpg', '.jpeg', '.jfif', '.png', '.webp', '.avif', '.heic', '.heif', '.gif', '.tif', '.tiff', '.bmp'
    }:
        continue
    n = len(cards) + 1
    print(escape(str(path)))
    with Image.open(path) as source:
        photo = ImageOps.exif_transpose(source).convert('RGB')
        # Keep the RGB color profile without copying EXIF or GPS metadata.
        profile = source.info.get('icc_profile') if source.mode in ('RGB', 'RGBA') else None
        photo.info.clear()
        photo.thumbnail((2400, 2400), Image.Resampling.LANCZOS)
        photo.save(out / f'photos/{n}.webp', quality=88, icc_profile=profile)
        photo.thumbnail((900, 1200), Image.Resampling.LANCZOS)
        photo.save(out / f'photos/{n}-small.webp', quality=82, icc_profile=profile)
        cards.append(f'<a href="photos/{n}.webp"><img src="photos/{n}-small.webp" '
                     f'width="{photo.width}" height="{photo.height}" loading="lazy" '
                     f'alt="SHOTNES, fotografi {n}"></a>')

template = Path('index.html').read_text(encoding='utf-8')
gallery = '\n'.join(cards) or '<p>Ingen bilder ennå.</p>'
(out / 'index.html').write_text(template.replace('<!-- gallery -->', gallery), encoding='utf-8')
print(f'{len(cards)} bilder')
