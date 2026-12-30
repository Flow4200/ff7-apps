# Ajoute à chaque page ce qu'il faut pour l'installer comme application (PWA).
# Usage : python3 outils/pwa.py agenda.html bloc-notes.html
import json, sys, re
from pathlib import Path
root = Path(__file__).resolve().parent.parent
NAMES = {"agenda": "Agenda FF7", "bloc-notes": "Bloc-notes FF7"}
for arg in sys.argv[1:]:
    page = root / arg
    k = page.stem
    (root / f"{k}.webmanifest").write_text(json.dumps({
        "id": f"./{k}.html", "name": NAMES[k], "short_name": NAMES[k], "lang": "fr",
        "start_url": f"./{k}.html", "scope": f"./{k}.html", "display": "standalone",
        "background_color": "#000000", "theme_color": "#000050",
        "icons": [{"src": f"icons/{k}-{s}.png", "sizes": f"{s}x{s}", "type": "image/png"} for s in (192, 512)]
                 + [{"src": f"icons/{k}-masque-{s}.png", "sizes": f"{s}x{s}", "type": "image/png", "purpose": "maskable"} for s in (192, 512)],
    }, ensure_ascii=False, indent=1) + "\n")
    html = page.read_text()
    if 'rel="manifest"' in html:
        continue
    html = re.sub(r'<link rel="(shortcut )?icon"[^>]*>', "", html, count=1) if html.find('rel="icon"') < html.find("</head>") else html
    head = (f'<link rel="manifest" href="{k}.webmanifest"><link rel="icon" href="icons/{k}.svg">'
            f'<link rel="apple-touch-icon" href="icons/{k}-192.png"><meta name="theme-color" content="#000050">'
            '<script>if("serviceWorker"in navigator&&location.protocol.startsWith("http"))navigator.serviceWorker.register("sw.js")</script>')
    page.write_text(html.replace("</head>", head + "</head>", 1))
