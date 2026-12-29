"""Photos des contrôles Prolon pour la page Contrôle de bâtiment. Source : site officiel du fabricant.
Sortie : maquettes/img/produits/prolon/ (jamais dans le dépôt public, comme les autres photos de fabricants).
Usage : python3 -I maquettes/photos_prolon.py"""
import io, subprocess
from pathlib import Path
from PIL import Image
OUT = Path(__file__).resolve().parent / 'img/produits/prolon'
B = 'https://cms.proloncontrols.com/craft-assets/general/Product-Images/'
PHOTOS = {
    'sonde': ('Temp-Sensors/Wall-Sensor-S500/_large/92330/PL-S500-C-white.webp', 520),
    'regulateur': ('Controllers/Rooftop-Unit/_large/17581/M2000-2WEB-70.webp', 640),
    'reseau': ('Controllers/Network-Controller/_large/17499/NC2000-2WEB-3.webp', 640),
    'application': ('Software/_large/18626/Mobile-apps-1.webp', 1000),
}
OUT.mkdir(parents=True, exist_ok=True)
for nom, (u, l) in PHOTOS.items():
    im = Image.open(io.BytesIO(subprocess.run(['curl', '-sSLf', '-m', '25', B + u], check=True, capture_output=True).stdout))
    im = im.convert('RGB' if nom == 'application' else 'RGBA')
    if im.mode == 'RGBA': im = im.crop(im.getchannel('A').getbbox())
    im.thumbnail((l, 9999)); im.save(OUT / f'{nom}.webp', quality=84, method=6); print(nom, im.size)
