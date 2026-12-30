"""Transforme les maquettes (dist/site-bedard-offline) en thème WordPress prêt à installer.

Usage : sh maquettes/construire.sh, puis python3 -I wordpress/exporter.py
Sortie : dist/theme/bedard-performance/ et dist/bedard-performance.zip (photos de fabricants incluses : ne pas publier dans le dépôt).
Les pages de conseils deviennent des blocs WordPress normaux; les pages dessinées, un bloc HTML par section.
"""
import csv, hashlib, html as H, json, re, shutil, sys, zipfile
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString
from PIL import Image, ImageOps
SITE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SITE / 'maquettes'))
import prix, typo
SRC, WP, OUT = SITE / 'dist/site-bedard-offline', SITE / 'wordpress', SITE / 'dist/theme/bedard-performance'
DOM, IMG = 'https://cbedard.com', '/wp-content/themes/bedard-performance/img/'
FEUILLES = {'choisir': 'standard', 'thermopompes-murales': 'produits', 'reparation-thermopompe-climatiseur-joliette': 'services', 'climatiseur-mural-thermopompe': 'pilier',
            'commercial': 'commercial', 'contact-climatisation-joliette': 'contact', 'avis': 'avis', 'carrieres': 'carrieres', 'ferblanterie-joliette': 'ferblanterie',
            'index': 'accueil', 'refrigeration-commerciale-joliette': 'refrigeration', 'controle-de-batiment-joliette': 'controle'}
ARTICLES = {'/air-climatise-mural-a-quel-prix-sattendre/', '/remplacer-thermopompe-a-quel-prix/', '/quel-est-meilleur-humidificateur-pour-maison/',
            '/tout-savoir-sur-differents-types-systemes-chauffage/', '/choisir-meilleur-purificateur-dair/',
            '/quel-est-le-meilleur-systeme-de-ventilation-residentiel/', '/echangeur-dair-au-quebec-utilisation-et-entretien/'}
URLS = {f: u for u, f in re.findall(r'^    "(/[^"]*)": "([^"]+)"', (SITE / 'maquettes/build_offline.py').read_text(encoding='utf-8'), re.M)}
URLS['politique-de-confidentialite.html'] = '/politique-de-confidentialite/'
pages = {f.name: f.read_text(encoding='utf-8') for f in sorted(SRC.glob('*.html')) if f.name != 'plan-du-site.html'}
for n, h in pages.items():
    if c := re.search(r'rel="canonical" href="https://cbedard\.com([^"]+)"', h): URLS[n] = c[1]

# ---------- prix : le texte redevient un code court relié au menu « Prix Bédard » ----------
CLES = {'P_MUR': 'mur', 'P_MULTI_2': 'multi_2', 'P_CEN_2': 'cen_2', 'P_CEN_3': 'cen_3', 'P_COND': 'conditions', 'G_MO': 'garantie', 'P_MUR_LISTE': 'mur_liste',
        **{k: k.removeprefix('P_').lower() for k in prix.JETONS if re.fullmatch(r'P_MUR_\d+', k)}}
CODES = sorted(((v, c) for k, c in CLES.items() for v in {prix.JETONS[k], typo.typo(prix.JETONS[k])}), key=lambda x: -len(x[0]))
def codes_prix(t, q='"'):
    for v, c in CODES: t = t.replace(v, f'[bpt_prix cle={q}{c}{q}]')
    return t
def lien(m):
    page, ancre = m[1], m[2] or ''
    return f'href="{URLS[page]}{ancre}"'
def chemins(h):
    h = re.sub(r'href="([a-z0-9-]+\.html)(#[^"]*)?"', lien, h)
    return re.sub(r'(?<![\w/])img/(?=(?:photo|logo)-)', IMG, h)

# ---------- formulaires ----------
def att(s): return H.unescape(re.sub(r'<[^>]+>', '', s)).replace('"', '”').replace('[', '(').replace(']', ')').strip()
def formulaire(m):
    f = m[0]; classe = re.search(r'class="([^"]+)"', f)[1]
    for marque, cle in (('id="soum"', 'soumission'), ('id="c-cv"', 'carrieres'), ('id="k-msg"', 'contact')):
        if marque in f: return f'[bpt_formulaire cle="{cle}" classe="{classe}"' + (' id="soum"' if cle == 'soumission' else '') + ']'
    if 'data-depart' in f:
        a = {'titre': re.search(r'<h2>(.*?)</h2>', f)[1], 'question': re.search(r'<label for="depart-projet">(.*?)</label>', f)[1], 'classe': classe, 'note': (re.search(r'<p class="note">(.*?)<a', f, re.S) or ['', ''])[1],
             'choix': '|'.join(att(n) + '=' + H.unescape(v).split('|')[0] for v, n in re.findall(r'<option value="([^"]*)">(.*?)</option>', f))}
        return '[bpt_depart ' + ' '.join(f'{k}="{att(v)}"' for k, v in a.items()) + ']'
    champs = re.findall(r'<label for="[^"]+">(.*?)</label>', f); options = re.findall(r'<option[^>]*>(.*?)</option>', f)
    texte = re.search(r'<p(?: class="sous")?>(.*?)</p>', f, re.S)[1]; note = re.search(r'<p class="note">(.*?)<a', f, re.S)
    a = {'titre': re.search(r'<h2>(.*?)</h2>', f)[1], 'texte': texte, 'classe': classe, 'nom': champs[0], 'note': note[1] if note else ''}
    if options: a.update(question=champs[2], choix='|'.join(att(o) for o in options))
    return '[bpt_rappel ' + ' '.join(f'{k}="{att(v)}"' for k, v in a.items()) + ']'

# ---------- blocs ----------
def bloc_html(h): return f'<!-- wp:html -->\n{h.strip()}\n<!-- /wp:html -->'
def interieur(e): return ''.join(str(x) if not isinstance(x, NavigableString) else H.escape(str(x), quote=False) for x in e.contents).strip()
def simple(e): return not e.find(['p', 'ul', 'ol', 'div', 'table', 'svg'])
def blocs(parent):
    out = []
    for e in parent.children:
        if isinstance(e, NavigableString):
            if e.strip(): out.append(f'<!-- wp:paragraph -->\n<p>{H.escape(str(e).strip(), quote=False)}</p>\n<!-- /wp:paragraph -->')
            continue
        classes = [c for c in e.get('class', []) if c not in ('reveal', 'd1', 'd2', 'd3')]; ident = f' id="{e["id"]}"' if e.get('id') else ''
        if e.name == 'p' and not classes and simple(e): out.append(f'<!-- wp:paragraph -->\n<p>{interieur(e)}</p>\n<!-- /wp:paragraph -->')
        elif e.name in ('h2', 'h3') and not classes:
            niv = '' if e.name == 'h2' else ' {"level":3}'
            out.append(f'<!-- wp:heading{niv} -->\n<{e.name} class="wp-block-heading"{ident}>{interieur(e)}</{e.name}>\n<!-- /wp:heading -->')
        elif e.name == 'ul' and classes in ([], ['liste-check']) and all(simple(li) for li in e.find_all('li')):
            js, cl = (' {"className":"liste-check"}', ' liste-check') if classes else ('', '')
            out.append(f'<!-- wp:list{js} -->\n<ul class="wp-block-list{cl}">' + ''.join(f'<!-- wp:list-item -->\n<li>{interieur(li)}</li>\n<!-- /wp:list-item -->' for li in e.find_all('li')) + '</ul>\n<!-- /wp:list -->')
        elif e.name == 'table' and not e.find(attrs={'colspan': True}):
            rang = lambda tr: '<tr>' + ''.join(f'<{c.name}>{interieur(c)}</{c.name}>' for c in tr.find_all(['th', 'td'])) + '</tr>'
            th, tb = e.find('thead'), e.find('tbody') or e
            tete = f'<thead>{"".join(map(rang, th.find_all("tr")))}</thead>' if th else ''
            corps = [tr for tr in tb.find_all('tr') if not (th and tr.find_parent('thead'))]
            out.append(f'<!-- wp:table {{"hasFixedLayout":false}} -->\n<figure class="wp-block-table"><table>{tete}<tbody>{"".join(map(rang, corps))}</tbody></table></figure>\n<!-- /wp:table -->')
        elif e.name == 'details':
            s = e.find('summary'); titre = interieur(s); s.extract(); ouvert = e.has_attr('open')
            out.append(f'<!-- wp:details{" " + json.dumps({"showContent": True}) if ouvert else ""} -->\n<details class="wp-block-details"{" open" if ouvert else ""}><summary>{titre}</summary>' + '\n\n'.join(blocs(e)) + '</details>\n<!-- /wp:details -->')
        elif e.name == 'div' and classes == ['faq-art']:
            out.append(f'<!-- wp:group {{"className":"faq-art"}} -->\n<div class="wp-block-group faq-art"{ident}>' + '\n\n'.join(blocs(e)) + '</div>\n<!-- /wp:group -->')
        elif e.name == 'div' and classes == ['bp-grid']: out.append('<!-- wp:shortcode -->\n[bpt_prix cle="grille"]\n<!-- /wp:shortcode -->')
        else: out.append(bloc_html(str(e)))
    return out
def prose(h): return '\n\n'.join(blocs(BeautifulSoup(h, 'html.parser')))
def sections(corps, nom):
    corps = re.sub(r'<!--.*?-->', '', corps, flags=re.S); out = []
    for bout in re.split(r'\n(?=<(?:section|div)\b)', '\n' + corps.strip()):
        if not bout.strip(): continue
        for t in ('div', 'section', 'article', 'aside'):
            assert len(re.findall(rf'<{t}\b', bout)) == bout.count(f'</{t}>'), (nom, t, bout[:120])
        a = re.search(r'(.*?<article class="prose">)(.*?)(</article>.*)', bout, re.S)
        out += [bloc_html(a[1]), prose(a[2]), bloc_html(a[3])] if a else [bloc_html(bout)]
    return '\n\n'.join(out)

# ---------- données structurées : Yoast produit WebPage, fil d'Ariane, Article et entreprise ----------
def donnees(h, nom):
    noeuds = []
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        d = json.loads(b); noeuds += d.get('@graph', [d])
    garde = []
    for n in noeuds:
        t = n['@type'] if isinstance(n['@type'], list) else [n['@type']]
        if t == ['CollectionPage'] and isinstance(n.get('mainEntity'), dict): n, t = n['mainEntity'], ['ItemList']
        if set(t) & {'HVACBusiness', 'FAQPage', 'BreadcrumbList', 'WebPage', 'ContactPage', 'CollectionPage', 'Article'}: continue
        n.pop('@context', None); garde.append(n)
    s = json.dumps(garde, ensure_ascii=False)
    s = re.sub(r'\{"@type": \["HVACBusiness", ?"LocalBusiness"\][^{}]*(?:\{[^{}]*\}[^{}]*)*\}', '{"@id": "%%ACCUEIL%%/#organization"}', s)
    return s.replace(DOM + '/#entreprise', '%%ACCUEIL%%/#organization').replace(DOM, '%%ACCUEIL%%')

if OUT.exists(): shutil.rmtree(OUT)
shutil.copytree(WP / 'theme', OUT); shutil.copytree(SRC / 'fonts', OUT / 'fonts'); shutil.copytree(SRC / 'img', OUT / 'img')
styles = lambda h: re.findall(r'<style>(.*?)</style>', re.sub(r'<!--.*?-->', '', h, flags=re.S), re.S)
propre = lambda c: re.sub(r'\n\s*', '\n', re.sub(r'/\*.*?\*/|@font-face\{font-family:"ballinger"[^}]*\}', '', c, flags=re.S)).replace('url(img/', 'url(../img/').strip() + '\n'
noms = {hashlib.md5(styles(pages[k + '.html'])[0].encode()).hexdigest(): v for k, v in FEUILLES.items()}
(OUT / 'css').mkdir(exist_ok=True)
for k, v in FEUILLES.items():
    st = styles(pages[k + '.html']); (OUT / f'css/{v}.css').write_text(propre(st[0] + (st[1] if v == 'standard' else '')), encoding='utf-8')
menu_css = next(s for s in styles(pages['index.html']) if '#bn-nav{' in s); (OUT / 'css/menu.css').write_text(propre(menu_css), encoding='utf-8')
js = re.findall(r'<script>(.*?)</script>', pages['index.html'], re.S); assert len(js) == 2
(OUT / 'js/site.js').write_text('\n'.join(x.strip() for x in js) + '\n' + (WP / 'theme/js/site.js').read_text(encoding='utf-8'), encoding='utf-8')
for clair, fin in (('beige', 'on-dark'), ('marine', 'on-light')):
    shutil.copy(SRC / re.search(rf'class="{fin}" src="([^"]+)"', pages['index.html'])[1], OUT / f'img/logo-{clair}.svg')
(OUT / 'inc/refonte.php').write_text((WP / 'bedard-refonte.php').read_text(encoding='utf-8').replace("plugins_url('provenance.js', __FILE__)", "get_theme_file_uri('js/provenance.js')"), encoding='utf-8')
shutil.copy(WP / 'provenance.js', OUT / 'js/provenance.js'); shutil.copy(WP / 'bedard-avis-google.php', OUT / 'inc/avis-google.php')
ligne = lambda l: [{'format': f, 'min': a, 'max': b} for f, a, b in l]
(OUT / 'inc/prix.json').write_text(json.dumps({'murales': ligne(prix.MURALES), 'multizones': ligne(prix.MULTIZONES), 'centrales': ligne(prix.CENTRALES),
    'conditions': prix.CONDITIONS, 'garantie': prix.GARANTIE_MO}, ensure_ascii=False, indent=1), encoding='utf-8')
(OUT / 'inc/redirections.json').write_text(json.dumps({r['source']: r['target'] for r in csv.DictReader(open(WP / 'redirections.csv', encoding='utf-8'))}, indent=1), encoding='utf-8')

# ---------- pages ----------
sortie, restes = [], []
for nom, h in pages.items():
    tete = h[:h.index('</head>')]
    if 'content="noindex"' in tete: continue
    corps = h[h.index('<main'):h.index('</main>')]; corps = corps[corps.index('>') + 1:]
    feuille = noms[hashlib.md5(styles(h)[0].encode()).hexdigest()]
    corps = re.sub(r'<form\b.*?</form>', formulaire, corps, flags=re.S)
    corps = re.sub(r'<script>.*?</script>', '', corps, flags=re.S)   # repris dans theme/js/site.js
    corps = chemins(codes_prix(corps)); texte = lambda r: H.unescape(re.sub(r'<[^>]+>', '', re.search(r, corps, re.S)[1])).strip()
    article = 'hero-stub' in corps and '<article class="prose">' in corps
    p = {'chemin': URLS[nom], 'type': 'post' if URLS[nom] in ARTICLES else 'page', 'gabarit': feuille, 'libre': not article,
         'seo_titre': H.unescape(re.search(r'<title>(.*?)</title>', tete)[1]), 'seo_desc': H.unescape(re.search(r'name="description" content="([^"]*)"', tete)[1]), 'jsonld': donnees(h, nom)}
    if article:
        p.update(titre=texte(r'<h1[^>]*>(.*?)</h1>'), extrait=texte(r'<p class="lead[^>]*>(.*?)</p>'), pastille=texte(r'<div class="pastille[^>]*>(.*?)</div>'),
                 contenu=prose(re.search(r'<article class="prose">(.*?)</article>', corps, re.S)[1]))
    else:
        if nom == 'blogue.html': corps = re.sub(r'<div class="lies">.*?</div>(?=</div></section>)', '[bpt_articles]', corps, flags=re.S); assert '[bpt_articles]' in corps
        fil = re.search(r'<nav class="fil".*?<b>(.*?)</b>', corps, re.S)
        p.update(titre=H.unescape(fil[1]) if fil else 'Accueil', extrait='', pastille='', contenu=sections(corps, nom))
    if court := {'services.html': 'Services', 'chauffage.html': 'Chauffage', 'climatisation.html': 'Climatisation', 'qualite-de-l-air.html': 'Qualité de l’air'}.get(nom): p['court'] = court
    hero = next((re.search(r'--img-([a-z]+):url\((img/[^)]+)\)', s) for s in styles(h)[1:] if s.startswith('@media(max-width:640px){:root{--img-')), None)
    if hero:
        plein = re.search(rf'--img-{hero[1]}:url\((img/[^)]+)\)', styles(h)[0])[1]; p['hero'] = {'var': hero[1], 'photo': plein, 'mobile': hero[2]}
    restes += [f'{nom} : {x}' for x in re.findall(r'.{0,40}\d[\d\u00a0 ]*[\u00a0 ]\$.{0,15}', re.sub(r'<[^>]+>', ' ', p['contenu']) + p['seo_desc'] + p['jsonld'])]
    sortie.append(p)
sortie.sort(key=lambda p: (p['chemin'].count('/'), p['chemin']))

# ---------- images de partage (1200 x 630, JPEG : lu partout) ----------
def partage(photo, nom): ImageOps.fit(Image.open(OUT / photo).convert('RGB'), (1200, 630), centering=(.5, .35)).save(OUT / 'img' / nom, quality=80, optimize=True, progressive=True)
heros = {p['hero']['photo'] for p in sortie if 'hero' in p}
for f in heros: partage(f, f'partage-{Path(f).stem}.jpg')
partage(re.search(r'<img src="(img/photo-[^"]+)"[^>]*fetchpriority="high"', pages['index.html'])[1], 'partage.jpg')
shutil.copy(WP / 'logo-schema.png', OUT / 'img/logo-schema.png')

# ---------- brouillon à faire valider : jamais publié par l'importateur ----------
politique = (WP / 'brouillons/politique-de-confidentialite.html').read_text(encoding='utf-8')
sortie.append({'chemin': '/politique-de-confidentialite/', 'type': 'page', 'gabarit': 'standard', 'libre': False, 'statut': 'draft', 'titre': 'Politique de confidentialité',
               'extrait': 'Quels renseignements nous recueillons, pourquoi, et quels sont vos droits.', 'pastille': 'Vie privée', 'contenu': prose(politique), 'jsonld': '[]',
               'seo_titre': 'Politique de confidentialité | Bédard', 'seo_desc': 'Renseignements personnels recueillis par Bédard Performance thermique, raisons de la collecte, conservation, droits d’accès et de rectification.'})

# ---------- page d'arrivée des formulaires : Tag Manager y compte les demandes ----------
sortie.append({'chemin': '/merci/', 'type': 'page', 'gabarit': 'standard', 'libre': False, 'noindex': True, 'titre': 'Merci, c’est bien reçu!',
               'extrait': 'Votre message est rendu chez nous.', 'pastille': 'Message envoyé', 'contenu': prose((WP / 'brouillons/merci.html').read_text(encoding='utf-8')), 'jsonld': '[]',
               'seo_titre': 'Merci | Bédard', 'seo_desc': 'Votre message a été envoyé à Bédard Performance thermique.'})

# ---------- menus ----------
soup = BeautifulSoup(pages['index.html'], 'html.parser'); url = lambda a: chemins(f'href="{a["href"]}"')[6:-1]
principal = []
for e in soup.select_one('#bn-nav').children:
    if isinstance(e, NavigableString) or 'bn-mobile' in e.get('class', []): continue
    if e.name == 'a': principal.append({'titre': e.get_text(strip=True), 'url': url(e)}); continue
    r = {'titre': e.summary.get_text(strip=True), 'url': '#', 'enfants': []}
    for c in e.select_one('.bn-panel').find_all(recursive=False):
        if 'bn-tout' in c.get('class', []): r['enfants'].append({'titre': c.get_text(strip=True), 'url': url(c)})
        elif c.name == 'a': r['enfants'].append({'titre': c.b.get_text(strip=True), 'url': url(c), 'texte': c.span.get_text(strip=True), 'photo': c.img['src']})
        else: r['enfants'].append({'titre': c.strong.get_text(strip=True), 'url': '#', 'enfants': [{'titre': a.get_text(strip=True), 'url': url(a)} for a in c.find_all('a')]})
    principal.append(r)
pied = soup.select('footer.pied .grille > div'); liens_pied = lambda d: [{'titre': a.get_text(strip=True), 'url': url(a)} for a in d.select('li a')]
menus = {'principal': principal, 'services': liens_pied(pied[1]), 'ressources': liens_pied(pied[2])}
(OUT / 'contenu.json').write_text(json.dumps({'pages': sortie, 'menus': menus}, ensure_ascii=False), encoding='utf-8')
zipf = SITE / 'dist/bedard-performance.zip'
with zipfile.ZipFile(zipf, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(OUT.rglob('*')):
        if f.is_file(): z.write(f, Path('bedard-performance') / f.relative_to(OUT))
blocs_html = sum(p['contenu'].count('<!-- wp:html') for p in sortie); natifs = sum(len(re.findall(r'<!-- wp:(?!html)', p['contenu'])) for p in sortie)
print(f'{len(sortie)} pages ({sum(not p["libre"] for p in sortie)} en blocs), {natifs} blocs normaux, {blocs_html} blocs HTML, {zipf.stat().st_size / 1e6:.1f} Mo')
if restes: print('Montants écrits en dur :', *restes, sep='\n  ')
