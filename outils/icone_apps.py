# Icône « FF7 Apps » : dessin original en pixels (météore au-dessus d'une ville).
import base64, io, random, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
random.seed(7)
root = Path(__file__).resolve().parent.parent
art = Image.new("RGB", (64, 64))
d = ImageDraw.Draw(art)
for y in range(64):                                   # ciel nocturne, lueur verte en bas
    t = y / 63
    d.line([(0, y), (63, y)], fill=(int(8 + 6*t), int(8 + 80*t*t), int(48 + 20*t)))
for _ in range(38):
    d.point((random.randrange(64), random.randrange(34)), fill=(200, 220, 255))
for i, c in enumerate([(110, 20, 30), (190, 50, 20), (240, 120, 20)]):   # traînée
    d.polygon([(63, 2+i*4), (63, 12-i), (40, 28-i*2), (32+i*2, 16+i)], fill=c)
for r, c in [(14, (120, 20, 20)), (12, (200, 60, 20)), (9, (240, 120, 30)), (5, (255, 200, 80))]:
    d.ellipse([28-r, 23-r, 28+r, 23+r], fill=c)
for x, y in [(23, 20), (31, 27), (25, 29), (33, 19)]:
    d.rectangle([x, y, x+2, y+1], fill=(130, 35, 20))
x = 0                                                  # silhouette de la ville
while x < 64:
    w, h = random.randint(3, 6), random.randint(7, 15)
    d.rectangle([x, 64-h, x+w-1, 63], fill=(4, 10, 22))
    for wy in range(66-h, 62, 3):
        if random.random() < .5: d.point((x+1, wy), fill=(120, 255, 190))
    x += w
d.polygon([(27, 63), (30, 40), (33, 36), (36, 40), (39, 63)], fill=(2, 6, 14))   # tour centrale
for wy in range(43, 62, 4): d.line([(32, wy), (34, wy)], fill=(120, 255, 190))
big = art.resize((512, 512), Image.NEAREST)
# grand « FF7 APPS » avec la police Reactor7 (celle des applications)
js = (root / "sources/ff7-assets.js").read_text()
woff = base64.b64decode(re.search(r'data:font/woff;base64,([A-Za-z0-9+/=]+)', js).group(1))
t = ImageDraw.Draw(big)
for text, width, y in (("FF7", 350, 300), ("APPS", 250, 420)):
    font = ImageFont.truetype(io.BytesIO(woff), 100)
    font = ImageFont.truetype(io.BytesIO(woff), int(100 * width / font.getlength(text)))
    t.text((256, y), text, font=font, anchor="mm", fill=(255, 255, 255), stroke_width=12, stroke_fill=(0, 0, 70))
big.save(root / "icons/ff7-apps-scene.png")
S = 512
icon = Image.new("RGBA", (S, S), (0, 0, 0, 0))
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle([14, 14, 498, 498], 84, fill=255)
icon.paste(big, (0, 0), mask)
f = ImageDraw.Draw(icon)
f.rounded_rectangle([2, 2, 510, 510], 96, outline=(236, 238, 242), width=24)     # cadre FF7
f.rounded_rectangle([26, 26, 486, 486], 72, outline=(102, 104, 140), width=10)
for s in (512, 192):
    icon.resize((s, s), Image.LANCZOS).save(root / f"icons/ff7-apps-{s}.png")
