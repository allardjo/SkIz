"""Menu principal commun à toutes les pages (menu déroulant sur ordinateur, accordéon sur téléphone).

Structure proposée par ChatGPT, resserrée : chaque page de vente est dans le menu, sans doublons inutiles.
En-tête : src/navigation.entete.html; styles : src/navigation.css; comportement : src/navigation.js.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'src'
# Liens à part, au bas du panneau
BAS = {'Résidentiel': [('Tout le résidentiel', 'residentiel'), ('Installation de thermopompe', 'thermopompe-installation')],
       'Commercial': [('Tout le commercial', 'commercial'), ('Soumission commerciale', 'commercial#depart')]}
REPAIR = 'reparation-thermopompe-climatiseur-joliette'
CARE = 'entretien-nettoyage-thermopompe-climatiseur-joliette'
PHONE = 'tel:+14507539426'
# Titre, colonnes, carte mise en évidence (titre, texte, page, photo)
MENUS = [
 ('Résidentiel', [
    ('Thermopompes et climatisation', [('Thermopompe murale', 'thermopompes-murales'), ('Thermopompe multizone', 'thermopompes-multizones'), ('Thermopompe centrale', 'thermopompes-centrales'), ('Climatiseur mural', 'climatiseur-mural-thermopompe'), ('Climatiseur central', 'climatiseurs-centraux')]),
    ('Chauffage', [('Fournaises électriques', 'fournaises-electriques'), ('Géothermie', 'geothermie'), ('Planchers radiants', 'planchers-radiants'), ('Chauffage d’appoint', 'chauffage-auxiliaire-joliette'), ('Tous les systèmes de chauffage', 'chauffage')]),
    ('Qualité de l’air', [('Échangeurs d’air', 'echangeurs-d-air'), ('Purificateurs d’air', 'purificateurs-d-air'), ('Humidificateurs', 'humidificateurs'), ('Boutique de filtres', 'boutique'), ('Quelle solution choisir?', 'qualite-de-l-air')])],
    ('Murale ou centrale?', 'Comparez les systèmes selon votre maison.', 'choisir', 'residentiel')),
 ('Commercial', [
    ('Nos spécialités', [('Ventilation et ferblanterie', 'ventilation-commerciale-joliette'), ('Réfrigération', 'refrigeration-commerciale-joliette'), ('Climatisation', 'commercial#climatisation'), ('Chauffage', 'commercial#chauffage'), ('Contrôles de ventilation', 'commercial#controles')]),
    ('Service et entretien', [('Entretien préventif', 'contrats'), ('Réparation et dépannage', REPAIR), ('Urgence 24 h : 450-753-9426', PHONE)])],
    ('Gérez-vous un bâtiment?', 'Planifiez l’entretien de vos équipements.', 'contrats', 'commercial')),
 ('Entretien et réparation', [
    ('Dépannage', [('Réparation', REPAIR), ('Demander un service', 'demande-service'), ('Urgence 24 h : 450-753-9426', PHONE)]),
    ('Entretien', [('Entretien et nettoyage', CARE), ('Entretien préventif commercial', 'contrats'), ('Boutique de filtres', 'boutique')])],
    ('Un appareil en panne?', 'Joignez la bonne équipe du premier coup.', 'demande-service', 'entretien')),
 ('Conseils', [
    ('Prix', [('Prix d’un climatiseur mural', 'prix-climatiseur-mural'), ('Prix pour remplacer une thermopompe', 'guide-remplacer-thermopompe'), ('Financement et garanties', 'financement')]),
    ('Bien choisir', [('Murale, multizone ou centrale?', 'choisir'), ('Climatiseur ou thermopompe?', 'climatiseur-mural-thermopompe'), ('Quel humidificateur choisir?', 'guide-humidificateur')]),
    ('Ressources', [('Tous les articles', 'blogue'), ('Questions fréquentes', 'index#faq')])],
    ('Combien ça coûte?', 'Nos fourchettes de prix par capacité.', 'guide-remplacer-thermopompe', 'guide-thermopompe')),
 ('Bédard', [
    ('Notre entreprise', [('Notre histoire et notre équipe', 'bedard'), ('Tous nos services', 'services'), ('Nos marques', 'bedard#marques'), ('Licences et affiliations', 'bedard#licences'), ('Avis clients', 'avis')]),
    ('Nous joindre', [('Coordonnées et heures', 'contact-climatisation-joliette'), ('Secteurs desservis', 'contact-climatisation-joliette#secteurs'), ('Carrières', 'carrieres')])],
    ('À Joliette depuis 1983', 'Les métiers derrière nos installations.', 'bedard', 'equipe')),
]

def url(key):
    name, sep, anchor = key.partition('#')
    return key if key.startswith('tel:') else name + '.html' + sep + anchor

def header(beige, marine, jpg):
    items = ''
    for title, groups, (heading, desc, key, photo) in MENUS:
        cols = ''.join(f'<div><strong>{label}</strong>' + ''.join(f'<a href="{url(k)}">{text}</a>' for text, k in links) + '</div>' for label, links in groups)
        bas = ''.join(f'<a class="bn-tout" href="{url(k)}">{text}</a>' for text, k in BAS.get(title, []))
        items += (f'<details name="categories"><summary>{title}</summary>\n<div class="bn-panel">{cols}'
                  f'<a class="bn-card" href="{url(key)}"><img alt="" loading="lazy" src="{jpg(photo)}"><b>{heading}</b><span>{desc}</span></a>{bas}</div></details>\n')
    return (ROOT / 'navigation.entete.html').read_text(encoding='utf-8').replace('@@ITEMS@@', items).replace('@@BEIGE@@', beige).replace('@@MARINE@@', marine).strip()

def apply(pages, beige, marine, jpg):
    nav = header(beige, marine, jpg)
    style = '<style>' + (ROOT / 'navigation.css').read_text(encoding='utf-8') + '</style>'
    script = '<script>' + (ROOT / 'navigation.js').read_text(encoding='utf-8') + '</script>'
    for name, page in pages.items():
        page, n = re.subn(r'<header class="site"[^>]*>.*?</header>', lambda _: nav, page, count=1, flags=re.S)
        assert n == 1, name
        pages[name] = page.replace('</head>', style + '</head>', 1).replace('</body>', script + '</body>', 1)
