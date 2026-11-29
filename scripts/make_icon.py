"""Draw the 1024 px plugin icon (needs Pillow; only used by maintainers, output is committed)."""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 1024
im = Image.new("RGB", (S, S), (15, 23, 42))
d = ImageDraw.Draw(im)
d.rounded_rectangle((96, 96, S - 96, S - 96), radius=180, fill=(37, 99, 235))
try:
    f = ImageFont.truetype("arialbd.ttf", 470)
except OSError:
    f = ImageFont.load_default()
d.text((S / 2, S / 2 - 20), "ih", font=f, fill=(255, 255, 255), anchor="mm")
d.arc((600, 610, 820, 830), 20, 200, fill=(250, 204, 21), width=34)
out = os.path.join(ROOT, "lite", ".claude-plugin", "icon.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
im.save(out)
print(out, im.size)
