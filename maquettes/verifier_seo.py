"""Contrôle SEO du site de test et tableau de correspondance des URL.

Lit dist/site-bedard-offline (après construire.sh) et data/redirections-et-arborescence.csv. Écrit :
- data/table-urls.csv : toutes les anciennes et nouvelles URL, avec l'état du contenu;
- wordpress/redirections.csv : les 301 au format d'importation de l'extension Redirection.
Sort en erreur si une règle SEO est brisée. Usage : python3 -I verifier_seo.py
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path
SITE = Path(__file__).resolve().parents[1]
DIST = SITE / 'dist/site-bedard-offline'
DOM = 'https://cbedard.com'
erreurs = []
def err(ok, msg):
    if not ok: erreurs.append(msg)

pages, stubs, liens = {}, {}, Counter()
SITE_URLS = dict(re.findall(r'^    "(/[^"]*)": "([^"]+)"', (SITE / 'maquettes/build_offline.py').read_text(encoding='utf-8'), re.M))
STUB_URL = {f: u for u, f in SITE_URLS.items()}
STUB_URL.update({'purificateurs-d-air.html': '/produits/qualite-de-lair/purificateurs-dair/', 'climatiseurs-centraux.html': '/produits/climatisation-lanaudiere/climatiseur-central/',
                 'conditions-utilisation.html': '/conditions-dutilisation/', 'politique-de-confidentialite.html': '/politique-de-confidentialite/'})
for f in sorted(DIST.glob('*.html')):
    h = f.read_text(encoding='utf-8'); head = h[:h.index('</head>')]
    if f.name != 'plan-du-site.html':
        for cible in set(re.findall(r'href="([a-z0-9-]+\.html)', h)): liens[cible] += cible != f.name
    can = re.search(r'rel="canonical" href="([^"]+)"', head)
    if 'content="noindex"' in head:
        err(not can, f'{f.name} : noindex et canonique ensemble')
        if f.name in STUB_URL: stubs[STUB_URL[f.name]] = f.name
        continue
    if not can: err(False, f'{f.name} : aucune URL canonique'); continue
    url = can[1].removeprefix(DOM)
    err(can[1].startswith(DOM + '/') and url.endswith('/'), f'{f.name} : canonique invalide {can[1]}')
    err(url not in pages, f'{f.name} : même canonique que {pages.get(url, ["?"])[0]}')
    err(SITE_URLS.get(url, f.name) == f.name, f'{f.name} : le menu envoie {url} vers {SITE_URLS.get(url)}')
    types = []
    for bloc in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try: json.loads(bloc)
        except ValueError as e: err(False, f'{f.name} : JSON-LD illisible ({e})')
        types += re.findall(r'"@type":\s*\[?"(\w+)"', bloc)
    err('"HVACBusiness"' in h, f'{f.name} : HVACBusiness absent')
    err(url == '/' or types.count('BreadcrumbList') == 1, f'{f.name} : BreadcrumbList absent ou en double')
    titre = re.search(r'<title>(.*?)</title>', head)[1]
    desc = (re.search(r'name="description" content="([^"]*)"', head) or ['', ''])[1]
    err(20 <= len(titre) <= 60, f'{f.name} : titre de {len(titre)} caractères')
    err(70 <= len(desc) <= 160, f'{f.name} : description de {len(desc)} caractères')
    h1 = re.findall(r'<h1\b.*?</h1>', h, re.S); err(len(h1) == 1, f'{f.name} : {len(h1)} H1')
    pages[url] = (f.name, titre, desc, re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h1[0])).strip())
for i, quoi in ((1, 'titre'), (2, 'description'), (3, 'H1')):
    for v, n in Counter(p[i] for p in pages.values()).items(): err(n == 1, f'{quoi} en double : {v}')
for url, p in pages.items(): err(url == '/' or liens[p[0]] >= 3, f'{p[0]} : seulement {liens[p[0]]} page(s) y mènent')

anciennes = list(csv.DictReader(open(SITE / 'data/redirections-et-arborescence.csv', encoding='utf-8-sig')))
gardees = {r['url_actuelle'] for r in anciennes if r['decision'].startswith('Garder')}
table, redir = [], []
for r in anciennes:
    u, cible = r['url_actuelle'], r['url_cible']
    if '301' in r['decision']:
        err(cible in gardees, f'{u} : redirigée vers {cible}, qui n\'est pas une page gardée'); redir.append((u, cible)); etat = 'Aucun contenu à garder'
    elif u in pages: etat = 'Nouvelle version maquettée'
    elif r['type'].startswith(('Technique', 'Boutique', 'Fiche')): etat = 'Page de la boutique ou technique : garder telle quelle'
    elif u in stubs: etat = 'ÉBAUCHE : ne pas publier, garder le contenu actuel jusqu\'à la nouvelle version'
    else: etat = 'PAS DE MAQUETTE : garder le contenu actuel jusqu\'à la nouvelle version'
    p = pages.get(u, ('', '', '', ''))
    code = '301' if '301' in r['decision'] else '200'
    if u == '/404-2/': code = 'À retirer de l\'index (redirige déjà vers l\'accueil)'
    table.append([u, cible or '/', code, r['type'], r['clics_16_mois'], r['impressions_16_mois'], r['liens_externes'], etat, p[1], p[2], p[3], r['raison']])
connues = {r['url_actuelle'] for r in anciennes}
for u in sorted((set(pages) | {s for s in stubs}) - connues):
    p = pages.get(u, ('', '', '', ''))
    table.append(['', u, 'Nouvelle page', 'Nouvelle', '', '', '', 'Nouvelle version maquettée' if u in pages else 'ÉBAUCHE : ne pas publier', p[1], p[2], p[3], 'Aucune ancienne adresse à rediriger'])
with open(SITE / 'data/table-urls.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow('ancienne_url,nouvelle_url,reponse_attendue,type,clics_16_mois,impressions_16_mois,liens_externes,etat_du_contenu,titre_seo,meta_description,h1,note'.split(',')); w.writerows(table)
with open(SITE / 'wordpress/redirections.csv', 'w', encoding='utf-8', newline='') as f:
    csv.writer(f).writerows([('source', 'target', 'regex', 'code')] + [(a, b, 0, 301) for a, b in redir])
print(f'{len(pages)} pages indexables, {len(anciennes)} anciennes URL, {len(redir)} redirections')
for e, n in Counter(t[7] for t in table).items(): print(f'  {n:3} {e}')
print('Erreurs :', len(erreurs)); [print('  -', e) for e in erreurs]
sys.exit(bool(erreurs))
