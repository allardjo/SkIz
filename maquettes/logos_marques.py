"""Logos des marques installées, en une seule couleur (bleu marine). Sources : sites officiels des fabricants.
Sortie : maquettes/img/produits/marques/ (jamais dans le dépôt public, comme les photos des fabricants).
Usage : python3 -I maquettes/logos_marques.py"""
import io, re, subprocess
from pathlib import Path
from PIL import Image
OUT = Path(__file__).resolve().parent / 'img/produits/marques'
M, RVB = '#003650', (0, 54, 80)
def lire(u): return subprocess.run(['curl', '-sSLf', '-m', '25', u], check=True, capture_output=True).stdout
OUT.mkdir(parents=True, exist_ok=True)

# Mitsubishi Electric : sans le slogan
t = lire('https://www.mitsubishielectric.com/global/common/img/sharehouse/me_logo.svg').decode()
t = re.sub(r'fill:rgb\([^)]*\)', 'fill:' + M, t)
t, n = re.subn(r'width="165px" height="70px" viewBox="0 0 166 70"', 'width="166" height="49" viewBox="0 0 166 49"', t); assert n == 1
(OUT / 'mitsubishi-electric.svg').write_text(t)

# Daikin : la version blanche officielle, recolorée
t = lire('https://d1rpi6kt0akbt7.cloudfront.net/images/default-source/base-template/daikin-logo-white660641bb-ef65-4d8f-af14-002361302a2f.svg').decode('utf-8-sig')
assert 'fill="white"' in t
(OUT / 'daikin.svg').write_text(re.sub(r'^<\?xml.*?\?>\s*', '', t).replace('fill="white"', f'fill="{M}"'))

# Carrier : l'ovale plein, avec le nom découpé dedans
t = lire('https://images.carriercms.com/image/upload/v1591909545/carrier/residential-hvac/logos/carrier-logo.svg').decode()
g = re.search(r'</style>(.*)</svg>', t, re.S).group(1).replace('class="st0"', 'fill="#fff"').replace('class="st1"', 'fill="#000"')
assert 'class=' not in g
(OUT / 'carrier.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="288" height="116" viewBox="42 41.7 288 116"><mask id="c" maskUnits="userSpaceOnUse" x="42" y="41" width="288" height="118">{g}</mask><rect x="42" y="41" width="288" height="118" fill="{M}" mask="url(#c)"/></svg>')

def uni(nom, url, bas=None):
    im = Image.open(io.BytesIO(lire(url))).convert('RGBA'); a = im.getchannel('A')
    if bas: a = a.crop((0, 0, a.width, bas))
    a = a.crop(a.getbbox()); r = Image.new('RGBA', a.size, RVB + (0,)); r.putalpha(a); r.save(OUT / nom, lossless=True); print(nom, r.size)
uni('stelpro.webp', 'https://www.stelpro.com/wp-content/uploads/2023/01/stelpro-nav-logo.png')
uni('aldes.webp', 'https://assets.aldes.es/assets/images/_aliases/logo_2025/1/7/4/9/1079471-1-eng-GB/4dccd3fd248e-aldes-brand-block_fr_logo_004.png.webp', bas=45)

# Géothermie : dossier à part (la bande de l'accueil compte ses logos)
OUT = OUT.parent / 'marques-geo'; OUT.mkdir(exist_ok=True)
t = lire('https://www.waterfurnace.com/').decode('utf-8', 'replace')
t, = [x for x in re.findall(r'<svg.*?</svg>', t, re.S) if 'viewBox="139.32 260.09 509.78 63.01"' in x]
t = re.sub(r'<defs>.*?</defs>', '', t, flags=re.S).replace(' class="wfsvg0"', '').replace('viewBox=', f'width="510" height="63" fill="{M}" viewBox=')
assert 'class=' not in t
(OUT / 'waterfurnace.svg').write_text(re.sub(r'>\s+<', '><', t))
uni('hydron-module.webp', 'https://enertechusa.com/wp-content/uploads/logos/hydron-module-logo-white.png')
