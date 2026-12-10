"""One-off image pipeline for the production site (needs Pillow).

Reads dist/photos/*, writes resized WebP files to dist/img/ plus
dist/img/manifest.json ({name: {width: [w...], ratio: h/w}}), and the logo
variants. Run again only when photos change:  python optimize_images.py
"""
from pathlib import Path
import json

from PIL import Image, ImageOps

root = Path(__file__).parent
src = root / "dist" / "photos"
out = root / "dist" / "img"
out.mkdir(exist_ok=True)

# Gallery originals are 640px wide; the five feature photos are 1200px.
WIDTHS = {"gallery": (400, 640), "feature": (800, 1200)}
manifest = {}

for path in sorted(src.iterdir()):
    if path.suffix.lower() != ".jpg":
        continue
    kind = "gallery" if path.stem.startswith("gallery-") else "feature"
    name = path.stem.replace("gallery-", "g") if kind == "gallery" else f"f{path.stem}"
    image = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    widths = []
    for width in WIDTHS[kind]:
        width = min(width, image.width)
        if width in widths:
            continue
        height = round(image.height * width / image.width)
        image.resize((width, height), Image.LANCZOS).save(out / f"{name}-{width}.webp", "WEBP", quality=78, method=6)
        widths.append(width)
    manifest[name] = {"widths": widths, "ratio": round(image.height / image.width, 4)}

# Logo: the tree mark alone (header) and the full lock-up in cream (footer).
logo = Image.open(src / "0.png").convert("RGBA")
mark = logo.crop(logo.getbbox()).crop((0, 0, logo.getbbox()[2] - logo.getbbox()[0], 600 - logo.getbbox()[1]))
mark = mark.crop(mark.getbbox())
mark.thumbnail((160, 160), Image.LANCZOS)
mark.save(out / "logo-mark.png", optimize=True)

def recolour(image, rgb):
    solid = Image.new("RGBA", image.size, rgb + (255,))
    solid.putalpha(image.getchannel("A"))
    return solid

full = logo.crop(logo.getbbox())
full.thumbnail((240, 320), Image.LANCZOS)
recolour(full, (247, 243, 232)).save(out / "logo-cream.png", optimize=True)
recolour(mark, (247, 243, 232)).save(out / "logo-mark-cream.png", optimize=True)
full.save(out / "logo.png", optimize=True)

(out / "manifest.json").write_text(json.dumps(manifest, indent=0))
print(len(manifest), "photos ->", out)
