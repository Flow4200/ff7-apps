# Icônes « maskable » pour Android : fond jusqu'aux bords (pas de blanc),
# cadre rond qui remplit la forme découpée par le téléphone, dessin au milieu.
import re, subprocess, tempfile
from pathlib import Path
from PIL import Image
root = Path(__file__).resolve().parent.parent
BG = ('<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0000d0"/>'
      '<stop offset="1" stop-color="#000028"/></linearGradient><clipPath id="c"><circle cx="256" cy="256" r="196"/></clipPath></defs>'
      '<rect width="512" height="512" fill="url(#bg)"/>')
RING = ('<circle cx="256" cy="256" r="200" fill="none" stroke="#eceef2" stroke-width="18"/>'
        '<circle cx="256" cy="256" r="186" fill="none" stroke="#66688c" stroke-width="9"/>')
def inner(name):
    # le dessin de l'icône d'origine, sans son cadre carré (les deux premiers <rect>)
    s = (root / f"icons/{name}.svg").read_text()
    s = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]
    s = re.sub(r"<metadata.*?</metadata>", "", s, flags=re.S)
    head, sep, body = s.partition("</defs>")
    body = re.sub(r"<rect[^>]*?(/>|></rect>)", "", body, count=2)
    return head + sep + f'<g transform="translate(256 256) scale(.72) translate(-256 -256)">{body}</g>'
def render(name, svg, art=None):
    with tempfile.TemporaryDirectory() as t:
        f, png = Path(t) / "i.svg", Path(t) / "i.png"
        f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">{svg}</svg>')
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--hide-scrollbars", "--window-size=512,600",
                        f"--screenshot={png}", f.as_uri()], capture_output=True, check=True, timeout=60)
        im = Image.open(png).convert("RGB").crop((0, 0, 512, 512))
    for s in (512, 192):
        im.resize((s, s), Image.LANCZOS).save(root / f"icons/{name}-masque-{s}.png")
for n in ("agenda", "bloc-notes"):
    render(n, BG + inner(n) + RING)
# FF7 Apps : la scène en pixels de l'icône carrée, sans son cadre, découpée en rond
scene = root / "icons/ff7-apps-scene.png"
render("ff7-apps", BG + f'<image href="{scene.as_uri()}" x="58" y="58" width="396" height="396" clip-path="url(#c)" style="image-rendering:pixelated"/>' + RING)
