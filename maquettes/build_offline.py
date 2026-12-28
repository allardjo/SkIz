"""Construit le site de test hors ligne (dossier + zip) à partir des maquettes.

- relie toutes les pages entre elles (les liens « # » des maquettes deviennent de vrais liens);
- crée les pages manquantes (hubs simples et pages « à venir »);
- extrait les images en fichiers, télécharge la police Mona Sans (licence OFL) pour l'affichage hors ligne;
- ajoute un plan du site, un README et fabrique le zip.
Définir BEDARD_SYSTEM_FONT=1 pour garder la police Web sans la télécharger.
Usage : python3 -I build_offline.py [dossier_de_sortie]
"""
import base64, hashlib, json, os, re, shutil, sys, unicodedata, urllib.request, zipfile
from pathlib import Path
from PIL import Image
SITE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SITE / 'maquettes'))
import navigation, parcours
from typo import typo, add_css

ROOT = (str(SITE / 'maquettes/') + '/')
OUT = sys.argv[1] if len(sys.argv) > 1 else (str(SITE / 'dist/site-bedard-offline'))
ZIP = OUT + '.zip'

# ---------- pages existantes ----------
SRC = {
 'index.html': ('accueil-v21.html', 'Accueil'),
 'thermopompe-installation.html': ('service-installation-thermopompe.html', 'Installation de thermopompe'),
 'climatiseur-mural-thermopompe.html': ('pilier-climatiseur-mural-thermopompe.html', 'Climatiseur mural et thermopompe (page pilier)'),
 'prix-climatiseur-mural.html': ('article-prix-climatiseur-mural.html', 'Article : prix d\'un climatiseur mural'),
 'reparation-thermopompe-climatiseur-joliette.html': ('reparation-thermopompe-climatiseur-joliette.html', 'Réparation et dépannage'),
 'entretien-nettoyage-thermopompe-climatiseur-joliette.html': ('entretien-nettoyage-thermopompe-climatiseur-joliette.html', 'Entretien et nettoyage'),
 'chauffage-auxiliaire-joliette.html': ('chauffage-auxiliaire-joliette.html', "Chauffage d'appoint"),
 'commercial.html': ('commercial.html', 'Commercial (hub)'),
 'ventilation-commerciale-joliette.html': ('ventilation-commerciale-joliette.html', 'Ventilation commerciale'),
 'refrigeration-commerciale-joliette.html': ('refrigeration-commerciale-joliette.html', 'Réfrigération commerciale'),
 'ferblanterie-joliette.html': ('ferblanterie-joliette.html', 'Ferblanterie'),
 'controle-de-batiment-joliette.html': ('controle-de-batiment-joliette.html', 'Contrôle de bâtiment'),
 'carrieres.html': ('carrieres.html', 'Carrières'),
 'avis.html': ('avis.html', 'Avis clients'),
 'thermopompes-murales.html': ('produits-thermopompes-murales.html', 'Produit : thermopompes murales'),
 'thermopompes-multizones.html': ('produits-thermopompes-multizones.html', 'Produit : thermopompes multizones'),
 'climatiseur-mural-seul.html': ('produits-climatiseur-mural.html', 'Produit : climatiseur mural (refroidissement seul)'),
 'thermopompes-centrales.html': ('produits-thermopompes-centrales.html', 'Produit : thermopompes centrales'),
 'echangeurs-d-air.html': ('produits-echangeurs-air.html', "Produit : échangeurs d'air Aldes"),
 'contact-climatisation-joliette.html': ('contact-climatisation-joliette.html', 'Contact'),
 'soumission.html': ('soumission.html', 'Soumission'),
}
# ---------- pages générées ----------
HUBS = {
 'residentiel.html': ('Résidentiel', "Votre maison, tout confort, toute l'année.", 'Chauffage, climatisation, qualité de l\'air et services pour votre maison.',
   [('thermopompes-murales.html', 'Thermopompe murale', 'Chauffe et climatise sans conduits.'),
    ('thermopompes-multizones.html', 'Thermopompe multizone', 'Plusieurs pièces avec une seule unité extérieure.'),
    ('climatiseur-mural-seul.html', 'Climatiseur mural', 'Refroidissement seulement.'),
    ('thermopompes-centrales.html', 'Thermopompe centrale', 'Pour une maison avec conduits.'),
    ('climatiseurs-centraux.html', 'Climatiseur central', 'Refroidissement seulement, par les conduits.'),
    ('geothermie.html', 'Géothermie', "Chauffer et climatiser avec l'énergie du sol."),
    ('fournaises-electriques.html', 'Fournaises électriques', 'Votre système principal de chauffage : vente, remplacement et installation.'),
    ('chauffage-auxiliaire-joliette.html', "Chauffage d'appoint", 'Le relais de votre thermopompe quand il fait très froid.'),
    ('planchers-radiants.html', 'Planchers radiants', 'Une chaleur douce et uniforme.'),
    ('echangeurs-d-air.html', "Échangeur d'air", "Un air neuf et sain, sans perdre la chaleur : VRC et VRE."),
    ('purificateurs-d-air.html', "Purificateur d'air", "Réduire les particules et les odeurs dans l'air de la maison."),
    ('humidificateurs.html', 'Humidificateur et déshumidificateur', 'Le bon taux d’humidité, hiver comme été.')]),
 'blogue.html': ('Blogue', 'Conseils et guides de nos experts.', 'Articles informatifs et guides de prix pour comprendre, comparer et bien choisir.',
   [('prix-climatiseur-mural.html', "Climatiseur mural : à quel prix s'attendre?", 'Article phare, mis à jour en 2026.'),
    ('guide-remplacer-thermopompe.html', 'Remplacer sa thermopompe : à quel prix?', 'Nos fourchettes de prix par capacité.'),
    ('guide-humidificateur.html', 'Quel est le meilleur humidificateur?', 'Portatif, à évaporation ou à vapeur : comment choisir.'),
    ('choisir.html', 'Thermopompe murale, multizone ou centrale?', 'Le bon système selon votre maison.'),
    ('climatiseur-mural-thermopompe.html', 'Climatiseur mural et thermopompe', 'Comparer les deux et choisir.'),
    ('types-chauffage.html', 'Les types de systèmes de chauffage', 'Comment chacun fonctionne, avec ses forces et ses limites.'),
    ('guide-purificateur.html', 'Choisir le meilleur purificateur d’air', 'Filtre HEPA, CADR, bruit et entretien.'),
    ('guide-ventilation.html', 'Quel est le meilleur système de ventilation?', 'VRC, VRE ou ventilateurs : selon votre maison.'),
    ('guide-echangeur-air.html', 'Bien utiliser son échangeur d’air', 'Réglages d’hiver et d’été, et entretien.')]),
}
STUBS = {
 'boutique.html': ('Boutique de filtres', 'Boutique WooCommerce existante (filtres, produits). Pas encore maquettée.'),
 'politique-de-confidentialite.html': ('Politique de confidentialité', 'À rédiger (Loi 25) : responsable de la protection des renseignements personnels, finalités, conservation.'),
}

# ---------- gabarit commun ----------
base = open(ROOT + 'source-accueil-v21.template.html', encoding='utf-8').read()
s0 = base.index('\n<style>') + 8
CSS = re.sub(r'url\(\{\{IMG_[A-Z]+\}\}\)', 'none', base[s0: base.index('</style>')])
HEADER = base[base.index('<header class="site"'): base.index('</header>') + 9]
TAIL = base[base.index('<footer class="pied">'):]
EXTRA = open(ROOT + 'src/service-extra.css', encoding='utf-8').read() + open(ROOT + 'src/contact-extra.css', encoding='utf-8').read()
B = (str(SITE / 'assets/brand/svg/') + '/')
def svg(n): return 'data:image/svg+xml;base64,' + base64.b64encode(open(B + n, 'rb').read()).decode()
def jpg(n): return 'data:image/webp;base64,' + base64.b64encode(open(ROOT + 'img/' + n + '.webp', 'rb').read()).decode()
IMGS = {'thermo': 'thermopompe', 'hero': 'hero', 'equipe': 'equipe', 'residentiel': 'residentiel', 'commercial': 'commercial', 'entretien': 'entretien', 'chauffage': 'chauffage', 'guide': 'guide-thermopompe'}
ARROW = '<svg class="ico fl" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHECK = '<svg class="ico" viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"/></svg>'

def shell(title, desc, body):
    head = f'''<!doctype html>
<html lang="fr-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Bédard</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Mona+Sans:ital,wdth,wght@0,75..125,200..900&display=swap" rel="stylesheet">
<style>{CSS}
{EXTRA}
.hero-stub .bg{{display:none}}
.groupe-titre{{margin:2.6rem 0 1.1rem;font-size:1.05rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--bleu)}}
.groupe-titre:first-of-type{{margin-top:0}}
</style>
</head>
<body>

'''
    html = head + HEADER + '\n\n' + body + '\n' + TAIL
    used = sorted(set(re.findall(r'var\(--img-([a-z]+)\)', html)))
    html = html.replace(':root{', ':root{' + ''.join(f'--img-{k}:url({jpg(IMGS[k])});' for k in used if k in IMGS), 1)
    star = '<svg viewBox="0 0 24 24"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/></svg>'
    html = (html.replace('{{SYMBOLE_BEIGE}}', svg('symbole-beige.svg')).replace('{{LOGO_HORIZ_BEIGE}}', svg('logo-enonce-horizontal-beige.svg'))
                .replace('{{LOGO_HORIZ_MARINE}}', svg('logo-enonce-horizontal-marine.svg')).replace('{{LOGO_ENONCE_BEIGE}}', svg('logo-enonce-horizontal-beige.svg')).replace('{{ETOILES}}', star * 5))
    return typo(add_css(html))

ICO = '<svg class="ico" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def cards(items):
    return '<div class="lies">' + ''.join(f'<a class="lie reveal d{i%4}" href="{h}"><b>{t}</b><span>{d}</span><i>{ICO}</i></a>' for i, (h, t, d) in enumerate(items)) + '</div>'
def hero(h1, lead, badge, fil):
    return f'''<main>
<div class="hero hero-service hero-court hero-stub">
  <div class="bg"></div>
  <div class="wrap"><div>
    <nav class="fil" aria-label="Fil d'Ariane"><a href="#">Accueil</a><span>›</span><b>{fil}</b></nav>
    <div class="pastille reveal"><b>{CHECK}</b>{badge}</div>
    <h1 class="reveal d1">{h1}</h1>
    <p class="lead reveal d2">{lead}</p>
  </div></div>
</div>
'''
FINAL = f'''<div class="final"><div class="wrap">
  <h2 class="reveal">Un projet? Parlons-en.</h2>
  <p class="reveal d1">Un spécialiste Bédard vous rappelle sous 24 heures ouvrables.</p>
  <div class="cta reveal d2"><a class="btn btn-b" href="#">Demander une soumission {ARROW}</a></div>
  <a class="grosphone reveal d3" href="tel:+14507539426">450-753-9426</a>
</div></div>
</main>
'''
HUB_GROUPES = {'residentiel.html': [('Climatiser et chauffer', 6), ('Chauffage', 3), ("Qualité de l'air", 3)]}
def grouped(name, items):
    if name not in HUB_GROUPES: return cards(items)
    out, i = '', 0
    for titre, n in HUB_GROUPES[name]:
        out += f'<h3 class="groupe-titre reveal">{titre}</h3>' + cards(items[i:i + n]); i += n
    return out
HUB_SEO = {   # adresse, titre SEO, description, H1, pastille, sous-titre
 'residentiel.html': ('/residentiel/', 'Chauffage et climatisation résidentielle', 'Thermopompe, chauffage, géothermie ou échangeur d’air : trouvez la solution pour votre maison à Joliette et dans Lanaudière.', 'Chauffage et climatisation pour votre maison', 'Résidentiel', 'Que voulez-vous améliorer?'),
 'blogue.html': ('/blogue/', 'Blogue : conseils en chauffage et climatisation', 'Prix, comparaisons et conseils d’entretien : les guides de Bédard pour choisir votre thermopompe, votre chauffage ou votre humidificateur.', 'Conseils en chauffage et climatisation', 'Blogue', 'Nos articles et guides'),
}
PAGES = {}   # nom -> html
for name, (h1, lead, intro, items) in HUBS.items():
    url, titre, desc, h1_page, badge, h2 = HUB_SEO[name]
    body = hero(h1_page, lead, badge, h1) + f'<section><div class="wrap"><div class="tete"><div><span class="eyebrow">{h1}</span><h2 class="reveal">{h2}</h2></div><p class="reveal d1">{intro}</p></div>{grouped(name, items)}</div></section>\n' + FINAL
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Accueil', 'item': 'https://cbedard.com/'}, {'@type': 'ListItem', 'position': 2, 'name': h1}]}
    PAGES[name] = shell(titre, desc, body).replace('<meta name="robots" content="noindex">', f'<link rel="canonical" href="https://cbedard.com{url}">\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>', 1)
RELATED = [('thermopompe-installation.html', 'Installation de thermopompe', 'Une page déjà maquettée.'), ('climatiseur-mural-thermopompe.html', 'Climatiseur mural et thermopompe', 'La page pilier.'), ('commercial.html', 'Services commerciaux', 'Ventilation, réfrigération, ferblanterie.'), ('plan-du-site.html', 'Plan du site', 'Toutes les pages de la maquette.')]
for name, (h1, note) in STUBS.items():
    body = hero(h1, 'Cette page sera maquettée dans une prochaine étape, sur le même modèle que les autres.', 'Page à venir', h1) + f'<section><div class="wrap"><div class="programmes reveal"><span class="eyebrow">Maquette à venir</span><h2>{h1}</h2><p>{note}</p></div></div></section>\n<section class="fond-beige"><div class="wrap"><div class="tete"><div><span class="eyebrow">En attendant</span><h2 class="reveal">Voir les pages déjà maquettées</h2></div></div>{cards(RELATED)}</div></section>\n' + FINAL
    PAGES[name] = shell(h1, note, body)

# ---------- lecture des pages existantes ----------
for name, (src, _) in SRC.items():
    PAGES[name] = open(ROOT + src, encoding='utf-8').read()

PAGES.update(parcours.generer(shell, hero, FINAL))
# ---------- plan du site ----------
groups = [
 ('Conseils, prix et entreprise', [(k+'.html', v[2]) for k,v in parcours.PAGES.items()]), 
 ('Pages entièrement maquettées', [(n, SRC[n][1]) for n in SRC]),
 ('Pages hub (simples, générées)', [(n, HUBS[n][0]) for n in HUBS]),
 ('Pages « à venir » (gabarit vide)', [(n, STUBS[n][0]) for n in STUBS]),
]
plan = ''.join(f'<h3 style="margin:2.2rem 0 1rem">{g}</h3>' + cards([(n, t, n) for n, t in items]) for g, items in groups)
PAGES['plan-du-site.html'] = shell('Plan du site', 'Toutes les pages de la maquette hors ligne.',
    hero('Plan du site', "Toutes les pages de la maquette, pour tester la navigation hors ligne.", 'Outil de test', 'Plan du site') + f'<section><div class="wrap">{plan}</div></section>\n' + FINAL)

# ---------- réécriture des liens ----------
def norm(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = unicodedata.normalize('NFD', t)
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', t.replace('’', "'")).strip().lower()
CONTACT = 'contact-climatisation-joliette.html'
SITE_URLS = {
    "/produits/chauffage/thermopompes-multizones/": "thermopompes-multizones.html",
    "/residentiel/": "residentiel.html",
    "/commercial/": "commercial.html",
    "/produits/chauffage/": "chauffage.html",
    "/produits/qualite-de-lair/": "qualite-de-l-air.html",
    "/produits/geothermie/": "geothermie.html",
    "/produits/planchers-radiants/": "planchers-radiants.html",
    "/produits/climatisation-lanaudiere/": "climatisation.html",
    "/produits/climatisation-lanaudiere/climatiseur-central/": "climatiseurs-centraux.html",
    "/produits/qualite-de-lair/purificateurs-dair/": "purificateurs-d-air.html",
    "/produits/qualite-de-lair/humidificateurs-deshumidificateurs/": "humidificateurs.html",
    "/tout-savoir-sur-differents-types-systemes-chauffage/": "types-chauffage.html",
    "/choisir-meilleur-purificateur-dair/": "guide-purificateur.html",
    "/quel-est-le-meilleur-systeme-de-ventilation-residentiel/": "guide-ventilation.html",
    "/echangeur-dair-au-quebec-utilisation-et-entretien/": "guide-echangeur-air.html",
    "/conditions-dutilisation/": "conditions-utilisation.html",
    "/avis/": "avis.html",
    "/carrieres/": "carrieres.html",
    "/contact-climatisation-joliette/": "contact-climatisation-joliette.html",
    "/air-climatise-mural-a-quel-prix-sattendre/": "prix-climatiseur-mural.html",
    "/quel-est-meilleur-humidificateur-pour-maison/": "guide-humidificateur.html",
    "/services/installation-thermopompe-joliette/": "thermopompe-installation.html",
    "/blogue/": "blogue.html",
    "/boutique-web/": "boutique.html",
    "/climatiseur-mural-air-climatise-thermopompe-joliette/": "climatiseur-mural-thermopompe.html",
    "/soumission/": "soumission.html",
    "/residentiel/chauffage-auxiliaire-joliette/": "chauffage-auxiliaire-joliette.html",

    "/financement/": "financement.html",
    "/demande-service/": "demande-service.html",
    "/entretien-preventif-commercial/": "contrats.html",
    "/entreprise/": "bedard.html",
    "/thermopompe-murale-ou-centrale/": "choisir.html",
    "/produits/chauffage/fournaises-electriques/": "fournaises-electriques.html",
    "/produits/climatisation-lanaudiere/climatiseur-mural/": "climatiseur-mural-seul.html",
    "/": "index.html",
    "/services/": "services.html",
    "/produits/chauffage/thermopompes-murales/": "thermopompes-murales.html",
    "/produits/chauffage/thermopompes-centrales/": "thermopompes-centrales.html",
    "/remplacer-thermopompe-a-quel-prix/": "guide-remplacer-thermopompe.html",
    "/services/reparation-thermopompe-climatiseur-joliette/": "reparation-thermopompe-climatiseur-joliette.html",
    "/services/entretien-nettoyage-thermopompe-climatiseur-joliette/": "entretien-nettoyage-thermopompe-climatiseur-joliette.html"
}

RULES = [
 (r'^$', 'index.html'), (r'^accueil', 'index.html'),
 (r'voir tout le residentiel', 'residentiel.html'), (r'voir tout le commercial', 'commercial.html'), (r'voir tous les services', 'services.html'),
 (r'^urgence', 'reparation-thermopompe-climatiseur-joliette.html'),
 (r'politique de confidentialite', 'politique-de-confidentialite.html'),
 (r'^(avis|lire tous les avis|lire les avis)', 'avis.html'), (r'boutique', 'boutique.html'), (r'^blogue', 'blogue.html'),
 (r'^ferblantier\(ere\)', 'carrieres.html#ferblantier'), (r'voir le poste de ferblantier', 'carrieres.html#ferblantier'),
 (r'^frigoriste', 'carrieres.html#frigoriste'), (r'^magasinier', 'carrieres.html#magasinier'),
 (r'^dessinateur|voir les postes|^carrieres', 'carrieres.html'),
 (r'liste complete des secteurs', CONTACT),
 (r'^contact', CONTACT), (r'^guides', 'blogue.html'),
 (r'remplacer (sa|une) thermopompe|guide : remplacer', 'guide-remplacer-thermopompe.html'),
 (r'humidificateur', 'guide-humidificateur.html'),
 (r"a quel prix s'attendre|lire le guide : climatiseur mural", 'prix-climatiseur-mural.html'),
 (r'climatiseur mural et thermopompe', 'climatiseur-mural-thermopompe.html'),
 (r'^climatiseurs? muraux?|^climatiseur mural|voir les climatiseurs muraux', 'climatiseur-mural-thermopompe.html'),
 (r'climatiseurs centraux|voir les climatiseurs centraux', 'climatiseurs-centraux.html'),
 (r'^(commercial|services commerciaux)', 'commercial.html'),
 (r'^01 refrigeration|refrigeration commerciale', 'refrigeration-commerciale-joliette.html'),
 (r'^02 ventilation|ventilation commerciale', 'ventilation-commerciale-joliette.html'),
 (r'^03 ferblanterie|^ferblanterie', 'ferblanterie-joliette.html'),
 (r'^thermopompes et climatisation', 'thermopompe-installation.html'),
 (r'thermopompes? multizones?|systemes? multizones?', 'thermopompes-multizones.html'),
 (r'climatiseurs? muraux? seuls?|refroidissement seulement|climatiseur mural a refroidissement', 'climatiseur-mural-seul.html'),
 (r'^filtres aldes|filtres de remplacement', 'boutique.html'),
 (r"^echangeurs? d'air|voir les echangeurs", 'echangeurs-d-air.html'),
 (r"^purificateurs? d'air", 'purificateurs-d-air.html'),
 (r"prix d'?(un|une) (climatiseur|thermopompe)|a quel prix|guide des prix", 'prix-climatiseur-mural.html'),
 (r'systeme de ventilation residentiel', 'guide-ventilation.html'),
 (r"chauffage d'appoint", 'chauffage-auxiliaire-joliette.html'),
 (r'^thermopompe murale|^thermopompes murales', 'climatiseur-mural-thermopompe.html'),
 (r'^thermopompe centrale|^thermopompes centrales', 'thermopompes-centrales.html'),
 (r"installation d'?(e|une) thermopompe|le plus demande|^thermopompe(?!s)", 'thermopompe-installation.html'),
 (r'thermopompes? centrales?|voir les thermopompes centrales', 'thermopompes-centrales.html'),
 (r'thermopompes? murales?|voir les thermopompes murales', 'thermopompes-murales.html'),
 (r'^chauffage', 'chauffage-auxiliaire-joliette.html'),
 (r'fournaises? electriques?', 'fournaises-electriques.html'),
 (r'geothermie', 'geothermie.html'),
 (r'planchers? radiants?|chauffage radiant', 'planchers-radiants.html'),
 (r"qualite de l'air|ventilation et qualite|echangeurs? d'air|^ventilation$", 'qualite-de-l-air.html'),
 (r'^services', 'services.html'),
 (r'^residentiel', 'residentiel.html'),
 (r'entretien et nettoyage', 'entretien-nettoyage-thermopompe-climatiseur-joliette.html'),
 (r'reparation et depannage', 'reparation-thermopompe-climatiseur-joliette.html'),
 (r'^installation', 'thermopompe-installation.html'), (r'^reparation', 'reparation-thermopompe-climatiseur-joliette.html'), (r'^entretien', 'entretien-nettoyage-thermopompe-climatiseur-joliette.html'),
 (r'soumission|evaluation|parler a un specialiste|discuter de votre|demander', 'soumission.html'),
]
HASH_FALLBACK = {'#soumission': 'soumission.html', '#services': 'services.html', '#guides': 'blogue.html', '#avis': 'avis.html', '#carrieres': 'carrieres.html'}
unmapped = []
def rewrite(name, html):
    i = html.index('<body')
    head, body = html[:i], html[i:]
    ids = set(re.findall(r'\bid="([^"]+)"', body))
    def sub(m):
        attrs1, href, attrs2, inner = m.group(1), m.group(2), m.group(3), m.group(4)
        if href.startswith(('tel:', 'mailto:', 'http')) or 'data-envoyer' in attrs1 + attrs2 or 'data-poste' in attrs1 + attrs2 and href == '#postuler':
            return m.group(0)
        if href in SITE_URLS:
            return f'<a{attrs1}href="{SITE_URLS[href]}"{attrs2}>{inner}</a>'
        text = norm(inner)
        if href.startswith('#') and len(href) > 1 and href[1:] in ids:
            return m.group(0)
        if href == '#' or href.startswith('#'):
            target = None
            if href == '#univers':
                target = 'commercial.html' if text.startswith('commercial') else 'residentiel.html'
            elif href in HASH_FALLBACK:
                target = HASH_FALLBACK[href]
            else:
                for pat, tgt in RULES:
                    if re.search(pat, text): target = tgt; break
            if target is None:
                unmapped.append((name, href, text[:50])); return m.group(0)
            if target == name: target = '#'
            return f'<a{attrs1}href="{target}"{attrs2}>{inner}</a>'
        return m.group(0)
    body = re.sub(r'<a\b([^>]*?)href="([^"]*)"([^>]*)>(.*?)</a>', sub, body, flags=re.S)
    return head + body
LEGAL_OLD = "<span>Confidentialité · Conditions d'utilisation</span>"
LEGAL_NEW = '<span><a href="politique-de-confidentialite.html">Confidentialité</a> · <a href="conditions-utilisation.html">Conditions d\'utilisation</a></span>'
for n in list(PAGES): PAGES[n] = rewrite(n, PAGES[n].replace(LEGAL_OLD, LEGAL_NEW))

navigation.apply(PAGES, svg('logo-enonce-horizontal-beige.svg'), svg('logo-enonce-horizontal-marine.svg'), jpg)

# ---------- fiche d'entreprise (HVACBusiness) sur chaque page indexable ----------
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
FICHE = next(x for x in json.loads(LD.search(PAGES['index.html']).group(1))['@graph'] if 'HVACBusiness' in x['@type'])
FICHE = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', **FICHE}, ensure_ascii=False) + '</script>'
for n, h in PAGES.items():
    if 'rel="canonical"' in h and 'HVACBusiness' not in h: PAGES[n] = h.replace('</head>', FICHE + '\n</head>', 1)

# ---------- bouton « plan du site » (test seulement) ----------
PLAN_BTN = '''<style>.offline-plan{position:fixed;left:14px;bottom:14px;z-index:99999;background:#000014;color:#fff;font:600 13px/1 system-ui,sans-serif;padding:10px 14px;border-radius:999px;text-decoration:none;opacity:.85;box-shadow:0 4px 16px rgba(0,0,0,.3)}.offline-plan:hover{opacity:1}@media(max-width:720px){.offline-plan{bottom:70px}}</style><a class="offline-plan" href="plan-du-site.html">☰ Plan du site (test)</a>'''
for n in PAGES:
    if n != 'plan-du-site.html': PAGES[n] = PAGES[n].replace('</body>', PLAN_BTN + '\n</body>', 1)

# ---------- écriture : dossier, images, police ----------
if os.path.exists(OUT) or os.path.exists(ZIP): 
    if OUT != str(SITE / 'dist/site-bedard-offline'): raise SystemExit('Choisissez un nouveau dossier de sortie.')
    shutil.rmtree(OUT, ignore_errors=True)
    if os.path.exists(ZIP): os.remove(ZIP)
os.makedirs(OUT + '/img'); os.makedirs(OUT + '/fonts')
def save_asset(kind, data):
    h = hashlib.sha1(data).hexdigest()[:10]
    fn = f'img/{kind}-{h}.{"webp" if kind=="photo" else "svg"}'
    if not os.path.exists(OUT + '/' + fn): open(OUT + '/' + fn, 'wb').write(data)
    return fn
def mobile(src):
    pt = src.replace('.webp', '-m.webp')
    if not os.path.exists(OUT + '/' + pt):
        im = Image.open(OUT + '/' + src).convert('RGB'); 
        for cote, q in ((1000, 60), (900, 50), (800, 45)):   # vise moins de 90 Ko
            im.thumbnail((cote, cote)); im.save(OUT + '/' + pt, 'WEBP', quality=q, method=6)
            if os.path.getsize(OUT + '/' + pt) < 90_000: break
    return pt
def externalize(html):
    html = re.sub(r'data:image/webp;base64,([A-Za-z0-9+/=]+)', lambda m: save_asset('photo', base64.b64decode(m.group(1))), html)
    html = re.sub(r'data:image/svg\+xml;base64,([A-Za-z0-9+/=]+)', lambda m: save_asset('logo', base64.b64decode(m.group(1))), html)
    # photo du haut de page en arrière-plan CSS : préchargée en priorité (sinon le navigateur ne la découvre qu'après le CSS)
    hc = re.search(r'<div class="(hero[^"]*)"', html)
    if hc:
        cls = set(hc.group(1).split()); var = None
        for sel, body in re.findall(r'([^{}]*)\{([^{}]*var\(--img-[a-z]+\)[^{}]*)\}', html[:html.index('</head>')]):   # le dernier gabarit qui s'applique l'emporte
            cm = re.fullmatch(r'\s*\.(hero[a-z-]*) \.bg\s*', sel.strip().split('\n')[-1])
            if cm and cm.group(1) in cls: var = re.search(r'var\(--img-([a-z]+)\)', body).group(1)
        u = re.search(r'--img-' + var + r':url\((img/[^)]+)\)', html) if var else None
        if u:
            pt = mobile(u.group(1))   # photo allégée pour téléphone : le plus gros élément de la page s'affiche plus tôt
            html = html.replace('<style>', f'<link rel="preload" as="image" href="{pt}" media="(max-width:640px)" fetchpriority="high">\n'
                                f'<link rel="preload" as="image" href="{u.group(1)}" media="(min-width:641px)" fetchpriority="high">\n<style>', 1)
            html = html.replace('</head>', f'<style>@media(max-width:640px){{:root{{--img-{var}:url({pt})}}}}</style>\n</head>', 1)
    return html
# police Mona Sans (OFL), téléchargée une seule fois
local_font = not os.environ.get('BEDARD_SYSTEM_FONT')
if local_font:
    css = urllib.request.urlopen(urllib.request.Request('https://fonts.googleapis.com/css2?family=Mona+Sans:ital,wdth,wght@0,75..125,200..900&display=swap', headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'})).read().decode()
    for u in sorted(set(re.findall(r'https://fonts\.gstatic\.com/[^)]+\.woff2', css))):
        fn = 'fonts/' + u.rsplit('/', 1)[1]
        open(OUT + '/' + fn, 'wb').write(urllib.request.urlopen(u).read())
        css = css.replace(u, fn.split('/', 1)[1])
    open(OUT + '/fonts/mona-sans.css', 'w', encoding='utf-8').write(css)
for n, html in PAGES.items():
    html = re.sub(r'<link rel="preconnect"[^>]*>\s*', '', html)
    if local_font: html = re.sub(r'<link href="https://fonts\.googleapis\.com[^>]*>', '<link rel="stylesheet" href="fonts/mona-sans.css">', html)
    open(OUT + '/' + n, 'w', encoding='utf-8').write(externalize(html))

readme = open(ROOT + 'offline-LISEZ-MOI.txt', encoding='utf-8').read() if os.path.exists(ROOT + 'offline-LISEZ-MOI.txt') else ''
open(OUT + '/LISEZ-MOI.txt', 'w', encoding='utf-8').write(readme)
# ---------- zip ----------

folder = os.path.basename(OUT)
with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for dp, _, fs in os.walk(OUT):
        for f in sorted(fs):
            p = os.path.join(dp, f); z.write(p, os.path.join(folder, os.path.relpath(p, OUT)))
print(len(PAGES), 'pages |', len(os.listdir(OUT + '/img')), 'images |', round(os.path.getsize(ZIP) / 1048576, 1), 'Mo ->', ZIP)
print('liens non branchés:', len(unmapped))
for u in unmapped: print('  ', u)
