"""Directions artistiques de la page d'accueil : même contenu, même logo, habillage différent.
Lit accueil-v21.html (page assemblée) + da/da-*.css ; écrit dist/directions-artistiques/ et le zip.
Usage : python3 -I build_da.py"""
import base64, hashlib, os, re, shutil, urllib.request, zipfile
ROOT = '/home/user/SkIz/maquettes/'
OUT = '/home/user/SkIz/dist/directions-artistiques'
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'}
DIRS = [
    ('e-mi-jour', 'E', 'La D en clair', 'da-c-performance.css da-d-melange.css da-e-jour.css', None),
    ('d-melange', 'D', 'Le mélange', 'da-c-performance.css da-d-melange.css', None),
    ('a-air-clair', 'A', 'Air clair', 'da-a-clair.css', None),
    ('b-le-foyer', 'B', 'Le foyer', 'da-b-foyer.css', ('chauffage', "Une femme et son chat au chaud, près d'un appareil de chauffage")),
    ('c-pleine-puissance', 'C', 'Pleine puissance', 'da-c-performance.css', ('equipe', 'Un technicien et ses manomètres de réfrigération')),
]
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/img'); os.makedirs(OUT + '/fonts')

def save(kind, data, ext):
    fn = f'img/{kind}-{hashlib.sha1(data).hexdigest()[:10]}.{ext}'
    if not os.path.exists(f'{OUT}/{fn}'): open(f'{OUT}/{fn}', 'wb').write(data)
    return fn
def fonts(url):
    """Polices libres (OFL) copiées dans le dossier, sous-ensembles latin seulement."""
    css = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode()
    out = ''
    for sub, face in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face\s*\{.*?\})', css, re.S):
        if sub not in ('latin', 'latin-ext'): continue
        u = re.search(r'url\((https://[^)]+)\)', face).group(1)
        fn = 'fonts/' + hashlib.sha1(u.encode()).hexdigest()[:10] + '.woff2'
        if not os.path.exists(f'{OUT}/{fn}'): open(f'{OUT}/{fn}', 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read())
        out += face.replace(u, fn) + '\n'
    return out
MONA = fonts('https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&display=swap')
BRICO = fonts('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,300..800&display=swap')

page = open(ROOT + 'accueil-v21.html', encoding='utf-8').read()
page = re.sub(r'<link[^>]+fonts\.g[^>]+>\n?', '', page)
page = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', page, flags=re.S)
page = page.replace('<head>', '<head>\n<meta name="robots" content="noindex">', 1)
page = re.sub(r'data:image/(webp|jpeg);base64,([A-Za-z0-9+/=]+)', lambda m: save('photo', base64.b64decode(m.group(2)), 'webp' if m.group(1) == 'webp' else 'jpg'), page)
page = re.sub(r'data:image/svg\+xml;base64,([A-Za-z0-9+/=]+)', lambda m: save('logo', base64.b64decode(m.group(1)), 'svg'), page)

SW_CSS = '''
.da-sw{position:fixed;left:50%;bottom:1.1rem;transform:translateX(-50%);z-index:200;display:flex;gap:.25rem;padding:.35rem;border-radius:62rem;background:#fff;box-shadow:0 .6rem 2rem rgba(0,10,25,.35);font:600 .88rem "Mona Sans",system-ui,sans-serif;font-stretch:100%;text-transform:none;letter-spacing:0}
.da-sw a{padding:.55rem 1rem;border-radius:62rem;text-decoration:none;color:#003650;white-space:nowrap}
.da-sw a[aria-current]{background:#003650;color:#fff}
.da-sw a:focus-visible{outline:3px solid #28b0d8;outline-offset:2px}
@media (max-width:1100px){.da-sw{bottom:5rem}.da-sw span{display:none}.da-sw a{padding:.6rem 1.05rem}}
'''
# on garde la même hauteur de page en passant d'une direction à l'autre, pour comparer la même section
SW_JS = '''<script>
(function(){var S=['.hero','.chiffres','#univers','#services','.sombre','#avis','#guides','#carrieres','.etapes','#faq','.final'];
var m=/^#s(\\d+)$/.exec(location.hash);
if(m){var e=document.querySelector(S[+m[1]]);if(e){document.documentElement.style.scrollBehavior='auto';addEventListener('load',function(){scrollTo(0,+m[1]===0?0:e.getBoundingClientRect().top+scrollY-90)})}}
document.querySelectorAll('.da-sw a').forEach(function(a){a.addEventListener('click',function(){var k=0;S.forEach(function(s,i){var e=document.querySelector(s);if(e&&e.getBoundingClientRect().top<innerHeight*.45)k=i});a.href=a.href.split('#')[0]+'#s'+k})});
document.querySelectorAll('a[href="#"]').forEach(function(a){a.addEventListener('click',function(ev){ev.preventDefault()})});
})();
</script>
'''
for slug, let, nom, css, photo in DIRS:
    h = page
    if photo:
        src = save('photo', open(f'{ROOT}img/{photo[0]}.webp', 'rb').read(), 'webp')
        h, n = re.subn(r'(<div class="photo-hero"><img src=")[^"]+(" alt=")[^"]+(" width=")\d+(" height=")\d+(")', lambda m: m.group(1) + src + m.group(2) + photo[1] + m.group(3) + '1400' + m.group(4) + '934' + m.group(5), h)
        assert n == 1, n
    theme = MONA + (BRICO if let == 'B' else '') + ''.join(open(ROOT + 'da/' + f, encoding='utf-8').read() for f in css.split()) + SW_CSS
    h = h.replace('</head>', f'<style>\n{theme}</style>\n</head>', 1)
    h = re.sub(r'<title>[^<]*</title>', f'<title>Direction {let} : {nom} | Bédard</title>', h, count=1)
    sw = ''.join(f'<a href="{s}.html"{" aria-current=page" if s == slug else ""}>{l}<span> · {n}</span></a>' for s, l, n, _, _ in DIRS)
    h = h.replace('</body>', f'<nav class="da-sw" aria-label="Choisir une direction artistique">{sw}</nav>\n{SW_JS}</body>', 1)
    open(f'{OUT}/{slug}.html', 'w', encoding='utf-8').write(h)
used = ''.join(open(f'{OUT}/{d[0]}.html', encoding='utf-8').read() for d in DIRS)
for d in ('img', 'fonts'):
    for f in os.listdir(f'{OUT}/{d}'):
        if f'{d}/{f}' not in used: os.remove(f'{OUT}/{d}/{f}')
with zipfile.ZipFile(OUT + '.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for r, _, fs in os.walk(OUT):
        for f in fs: z.write(os.path.join(r, f), 'directions-artistiques/' + os.path.relpath(os.path.join(r, f), OUT))
print('zip', os.path.getsize(OUT + '.zip') // 1024, 'Ko |', len(os.listdir(OUT + '/img')), 'images |', len(os.listdir(OUT + '/fonts')), 'polices')
