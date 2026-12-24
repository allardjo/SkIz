"""Navigation commune de la maquette hors ligne."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'src'
REPAIR = 'reparation-thermopompe-climatiseur-joliette'
CARE = 'entretien-nettoyage-thermopompe-climatiseur-joliette'
COMPARE = 'climatiseur-mural-thermopompe'
PHONE = 'tel:+14507539426'
# Titre, colonnes, lien mis en évidence
MENUS = [
 ('Résidentiel', [
    ('Thermopompes', [('Murales','thermopompes-murales'), ('Centrales','thermopompes-centrales'), ('Multizones','thermopompes-multizones'), ('Installation et remplacement','thermopompe-installation')]),
    ('Chauffage et climatisation', [('Climatiseur mural','climatiseur-mural-seul'), ('Chauffage résidentiel','chauffage'), ('Chauffage d’appoint','chauffage-auxiliaire-joliette'), ('Tous les produits','residentiel')]),
    ('Air et confort', [('Échangeurs d’air','echangeurs-d-air'), ('Ventilation et filtration','air-interieur'), ('Financement et garanties','financement'), ('Nos marques','bedard#marques')])],
    ('Murale ou centrale?', 'Comparez les deux systèmes selon votre maison.', 'choisir', 'residentiel')),
 ('Commercial', [
    ('Nos métiers', [('Ventilation commerciale','ventilation-commerciale-joliette'), ('Réfrigération commerciale','refrigeration-commerciale-joliette'), ('Ferblanterie','ferblanterie-joliette')]),
    ('Votre bâtiment', [('Expertises commerciales','commercial'), ('Entretien préventif','contrats'), ('Réparation et dépannage',REPAIR)]),
    ('Votre projet', [('Nos réalisations','commercial#projets'), ('Soumission commerciale','commercial#soumission'), ('Nous joindre','contact-climatisation-joliette')])],
    ('Gérez-vous un bâtiment?', 'Préparez votre demande de contrat d’entretien.', 'contrats','commercial')),
 ('Entretien et réparation', [
    ('Entretien', [('Entretien et nettoyage', CARE), ('Échangeurs et filtres','air-interieur'), ('Contrats commerciaux','contrats')]),
    ('Dépannage', [('Réparation de thermopompe ou de climatiseur',REPAIR), ('Demander un service','demande-service'), ('Urgence 24 h • 450-753-9426',PHONE)]),
    ('Autres besoins', [('Remplacer un appareil','thermopompe-installation'), ('Tous nos services','services'), ('Territoires desservis','index#faq')])],
    ('Un appareil en panne?', 'Trouvez le bon interlocuteur pour votre demande.', 'demande-service','entretien')),
 ('Conseils', [
    ('Bien choisir', [('Murale ou centrale?', 'choisir'), ('Climatiseur ou thermopompe?',COMPARE), ('Prix d’un climatiseur mural','prix-climatiseur-mural')]),
    ('Budget', [('Financement Financeit','financement'), ('Subventions','financement#aide'), ('Garantie de main-d’œuvre','financement#garantie')]),
    ('Ressources', [('Questions fréquentes','index#faq'), ('Articles et guides','blogue'), ('Nos marques','bedard#marques')])],
    ('Un projet en tête?', 'Découvrez les étapes de l’installation.', 'thermopompe-installation','guide-thermopompe')),
 ('Bédard', [
    ('Notre entreprise', [('Notre histoire et notre équipe','bedard'), ('Licences et affiliations','bedard#licences'), ('Carrières','carrieres')]),
    ('Notre travail', [('Nos réalisations','commercial#projets'), ('Avis clients','avis'), ('Nos marques','bedard#marques')]),
    ('Nous joindre', [('Coordonnées et heures','contact-climatisation-joliette'), ('Territoires desservis','index#faq'), ('Demander un service','demande-service')])],
    ('À Joliette depuis 1983', 'Découvrez les métiers derrière nos installations.', 'bedard','equipe'))
]

def url(key):
    name, sep, anchor = key.partition('#')
    return key if key.startswith('tel:') else name + '.html' + sep + anchor

def header(logo, jpg):
    items = []
    for title, groups, feature in MENUS:
        columns = ''
        for label, links in groups:
            columns += f'<div><strong>{label}</strong>'
            columns += ''.join(f'<a href="{url(key)}">{text}</a>' for text,key in links) + '</div>'
        heading, desc, key, photo = feature
        items.append(f"""<details name="categories"><summary>{title}</summary>
          <div class="bn-panel">{columns}
            <a class="bn-card" href="{url(key)}"><img alt="" src="{jpg(photo)}">
            <b>{heading} ↗</b><span>{desc}</span></a>
          </div></details>""")
    return f"""<header class="site" id="entete">
    <div class="bn-top"><div class="bn-line">
      <a href="{PHONE}">450-753-9426</a><a href="{PHONE}">Urgence 24 h</a>
      <a href="carrieres.html">Carrières</a><a href="contact-climatisation-joliette.html">Nous joindre</a>
    </div></div>
    <div class="bn-line bn-main">
      <a href="index.html"><img class="bn-brand" src="{logo}" alt="Bédard — Accueil"></a>
      <button id="bn-toggle" type="button" aria-expanded="false" aria-controls="bn-nav">Menu</button>
      <nav id="bn-nav" aria-label="Navigation principale">{''.join(items)}
        <a class="bn-mobile" href="demande-service.html">Demander un service</a>
        <a class="bn-mobile" href="contact-climatisation-joliette.html">Nous joindre</a>
        <a class="bn-mobile" href="carrieres.html">Carrières</a>
      </nav>
      <a class="bn-quote" href="soumission.html">Soumission gratuite</a>
    </div></header>"""

def apply(pages, logo, jpg):
    nav = header(logo,jpg)
    style = '<style>' + (ROOT/'navigation.css').read_text() + '</style>'
    script = '<script>' + (ROOT/'navigation.js').read_text() + '</script>'
    for name,page in pages.items():
        page,n = re.subn(r'<header class="site"[^>]*>.*?</header>',lambda _:nav,page,count=1,flags=re.S)
        assert n == 1, name
        page = page.replace('</head>',style+'</head>').replace('</body>',script+'</body>')
        page = page.replace('href="qualite-de-l-air.html"><b>Résidentiel', 'href="residentiel.html"><b>Résidentiel')
        page = page.replace('href="qualite-de-l-air.html"', 'href="air-interieur.html"')
        pages[name] = page
    home = pages['index.html']
    home = re.sub(r'<a class="btn btn-l" href="tel:[^"]+">.*?</a>', '<a class="btn btn-l" href="demande-service.html">Demander un service →</a>',home,count=1,flags=re.S)
    home = re.sub(r'<a class="tuile [^"]*" href="(?:geothermie|planchers-radiants|commercial)\.html">.*?</a>', '',home,flags=re.S)
    home = re.sub(r'<section id="carrieres".*?</section>', '<div class="bn-strip" id="carrieres">Envie de travailler avec nous? <a href="carrieres.html">Voir les postes →</a></div>',home,flags=re.S)
    home = re.sub(r'<!-- =+ ÉTAPES =+ -->.*?</section>', '',home,flags=re.S)
    home = home.replace('<section id="guides"',"""<section class="bn-focus"><div class="wrap">
      <span class="eyebrow">Nos marques</span><h2>Daikin, Mitsubishi Electric, Carrier et Stelpro</h2>
      <div class="bn-links"><a href="financement.html">Financement et garanties →</a>
      <a href="commercial.html#projets">Réalisations commerciales →</a>
      <a href="contrats.html">Entretien préventif →</a></div></div></section>
      <section id="guides" """)
    pages['index.html'] = home
    commercial = pages['commercial.html'].replace('<h2>Quelques projets de référence</h2>', '<h2 id="projets">Nos réalisations</h2>')
    commercial = re.sub(r'<p>Section réservée aux projets.*?</p>', '<p>Les photos de nos chantiers seront ajoutées après autorisation. Pour discuter d’un projet comparable au vôtre, <a href="contact-climatisation-joliette.html">joignez notre équipe commerciale</a>.</p>',commercial,flags=re.S)
    pages['commercial.html'] = commercial.replace('Trois métiers, une seule équipe</h2>', 'Trois métiers, une seule équipe</h2><p><a class="lien" href="contrats.html">Contrats d’entretien préventif →</a></p>')

GUIDES = {
 'choisir': ('Thermopompe murale ou centrale?', 'Commencez par regarder comment la chaleur se distribue chez vous.', [
    ('Sans conduits', 'Si vous chauffez avec des plinthes, une <a href="thermopompes-murales.html">thermopompe murale</a> peut desservir une aire ouverte. Pour des chambres fermées ou plusieurs étages, comparez aussi les <a href="thermopompes-multizones.html">systèmes multizones</a>.'),
    ('Avec des conduits', 'Si votre maison possède une fournaise à air pulsé, une <a href="thermopompes-centrales.html">thermopompe centrale</a> peut utiliser le réseau existant. Faites vérifier le débit d’air et la compatibilité de la fournaise avant de choisir.'),
    ('Pour préparer la visite', 'Indiquez les pièces difficiles à chauffer et les endroits qui surchauffent en été. <a href="thermopompe-installation.html">Voir les étapes de l’installation →</a>')]),
 'contrats': ('Entretien préventif commercial', 'Planifiez les interventions selon les équipements de votre bâtiment et vos heures d’activité.', [
    ('Quels appareils faut-il suivre?', 'Dressez la liste des unités de ventilation, de climatisation et de réfrigération. Pour chacune, notez son emplacement, son modèle et les problèmes récurrents.'),
    ('Quelles périodes faut-il éviter?', 'Une épicerie et un immeuble de bureaux ont des contraintes différentes. Précisez les heures d’accès, les périodes de pointe et les appareils dont l’arrêt interromprait vos activités.'),
    ('Discuter d’un contrat', 'Pour établir la fréquence des visites et les travaux à inclure, indiquez l’adresse du bâtiment et le responsable à joindre. <a href="commercial.html#soumission">Préparer une soumission commerciale →</a>')]),
 'demande-service': ('Demander un service', 'Votre appareil est déjà installé? Voici comment joindre la bonne équipe.', [
    ('Panne urgente', 'Pour une urgence, appelez directement le <a href="tel:+14507539426">450-753-9426</a>. Le service d’urgence est disponible 24 h sur 24.'),
    ('Réparation ou entretien', 'Préparez la marque, le modèle, votre municipalité et le code d’erreur, s’il y en a un. <a href="contact-climatisation-joliette.html">Joindre le service</a> ou <a href="mailto:info@cbedard.com?subject=Demande%20de%20service">préparer un courriel</a>.'),
    ('Gestionnaires d’immeubles', '<a href="contrats.html">Préparer une demande d’entretien préventif commercial →</a>')]),
 'financement': ('Financement et garanties', 'Les points à vérifier avant de choisir votre équipement.', [
    ('Financement avec Financeit', 'Mentionnez votre intérêt au moment de la <a href="soumission.html">demande de soumission</a>. Le financement est offert sous réserve d’approbation.'),
    ('Subventions', 'L’admissibilité peut varier selon le bâtiment, le modèle et les dates des travaux. Avant de signer, demandez les références exactes des unités et vérifiez les conditions du programme applicable.'),
    ('Garantie de main-d’œuvre', 'La couverture peut atteindre 12 ans selon le fabricant et les conditions applicables. Demandez les durées distinctes pour les pièces et la main-d’œuvre ainsi que les conditions d’enregistrement.')]),
 'air-interieur': ('Ventilation et filtration', 'Renouveler l’air et filtrer les particules répondent à des besoins différents.', [
    ('Renouveler l’air', 'Un échangeur d’air évacue l’air vicié et introduit de l’air extérieur. <a href="echangeurs-d-air.html">Comparer les échangeurs d’air →</a>'),
    ('Choisir un filtre', 'Relevez le modèle de votre appareil et les dimensions inscrites sur le cadre du filtre. <a href="contact-climatisation-joliette.html">Vérifier la disponibilité avec notre équipe →</a>')]),
 'bedard': ('Bédard depuis 1983', 'Une équipe de Joliette au service des maisons et des commerces de Lanaudière.', [
    ('Notre équipe', 'Frigoristes, ferblantiers, dessinateurs et chargés de projets travaillent ensemble. Nos employés réalisent les installations sans sous-traitance. <a href="carrieres.html">Découvrir les métiers chez Bédard →</a>'),
    ('Licences et affiliations', 'Licence RBQ 2163-6048-78. Bédard est partenaire CAA et détient une accréditation Novoclimat.'),
    ('Nos marques', 'Mitsubishi Electric, Daikin, Carrier et Stelpro font partie des marques que nous offrons. <a href="choisir.html">Comparer les systèmes →</a>')])
}

def guides(shell,hero):
    ids={'Subventions':'aide','Garantie de main-d’œuvre':'garantie','Licences et affiliations':'licences','Nos marques':'marques'}
    for key,(title,lead,sections) in GUIDES.items():
        body=hero(title,lead,'Bédard',title)+'<div class="bn-copy">'
        for i,(label,text) in enumerate(sections):
            body+=f'<h2 id="{ids.get(label,i)}">{label}</h2><p>{text}</p>'
        yield key+'.html',shell(title,lead,body+'</div></main>')
