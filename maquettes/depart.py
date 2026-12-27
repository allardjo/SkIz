"""Carte « Votre soumission gratuite » : premier pas du seul formulaire de soumission.

Elle ne demande aucune coordonnée. Le projet et la ville sont transmis à la page de soumission,
qui s'ouvre à l'étape suivante. Les demandes de rappel restent réservées à la réparation et à l'entretien.
Dans WordPress : codes courts [bpt_depart] et [bpt_rappel] (theme/inc/formulaires.php).
"""
import html, json, os
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../wordpress/theme/inc/projets.json'), encoding='utf-8'))
FLECHE = '<svg class="ico fl" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
TEL = '<a href="tel:+14507539426" data-track="call_tracking">Appelez le 450-753-9426</a>'
INCONNU = 'Je ne sais pas encore'
CHOISIR = 'Choisir'

def valeur(cle, nom): return html.escape(cle if nom in (INCONNU, CHOISIR) else f'{cle}|{nom}')
def options(choix): return ''.join(f'<option value="{valeur(c, n)}">{n}</option>' for c, n in choix)
def choix_page(url=''):
    p = P['premier'].get(url)
    return sorted((c for c in P['choix'] if c[1] != CHOISIR), key=lambda x: x[1] != p) if p else P['choix']

def carte(titre='Votre soumission gratuite', choix=None, url='', classe='devis-carte reveal d2', question='Votre projet',
          texte='Sans engagement, environ 2 minutes.', note='Une panne?'):
    zone = classe.startswith('devis ')
    tete = f'<div class="tt"><h2>{titre}</h2><p>{texte}</p></div>' if zone else f'<h2>{titre}</h2><p class="sous">{texte}</p>'
    return (f'<form class="{classe}" id="depart" action="soumission.html#soum" method="get" data-depart>{tete}'
            f'<div class="champ"><label for="depart-projet">{question}</label><select id="depart-projet" name="bp_projet">{options(choix or choix_page(url))}</select></div>'
            '<div class="champ"><label for="depart-ville">Ville du projet</label><input id="depart-ville" name="bp_ville" autocomplete="address-level2" maxlength="80" placeholder="Joliette"></div>'
            f'<button class="btn btn-r" type="submit">Commencer {FLECHE}</button>' + (f'<p class="note">{note} {TEL}</p>' if note else '') + '</form>')

def service(choix):
    return ('<form class="devis-carte mini reveal d1" id="soumission" action="#" onsubmit="return false"><h2>Demande de service</h2><p class="sous">Un technicien vous rappelle rapidement.</p>'
            '<div class="champ"><label for="nom">Nom</label><input id="nom" autocomplete="name" placeholder="Votre nom"></div><div class="champ"><label for="tel">Téléphone</label><input id="tel" type="tel" autocomplete="tel" placeholder="450 000-0000"></div>'
            '<div class="champ"><label for="type">Votre besoin</label><select id="type">' + ''.join(f'<option>{c}</option>' for c in choix) + '</select></div>'
            f'<button class="btn btn-r" type="submit">Être rappelé</button><p class="note">Urgence? {TEL}</p></form>')

def formulaire_page(url):
    """Carte de la colonne de droite des pages de texte et des articles."""
    return service(P['service'][url]) if url in P['service'] else carte(url=url, classe='devis-carte mini reveal d1')
