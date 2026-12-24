"""Fabrique source-accueil-v21.template.html : l'ancien design (v2) intact + bandeau de menu agrandi,
« Blogue » à la place de « Guides de prix », « chauffage d'appoint » et menu mobile fonctionnel."""
t = open('source-accueil-v2.template.html', encoding='utf-8').read()
def rep(a, b, count=1):
    global t
    assert a in t, a[:70]
    t = t.replace(a, b, count)

# --- polices de secours de même largeur que Mona Sans : le texte ne bouge plus quand la vraie police arrive
rep('"Ballinger","Mona Sans",system-ui,sans-serif;', '"Ballinger","Mona Sans","Repli titre",system-ui,sans-serif;')
rep('--font:"Mona Sans",system-ui', '--font:"Mona Sans","Repli texte",system-ui')
LOC = "src:local('Arial'),local('Helvetica'),local('Roboto'),local('Liberation Sans')"
rep('\n<style>', "\n<style>\n@font-face{font-family:'Repli titre';" + LOC.replace("')", " Bold')") + ";font-weight:400 900;size-adjust:86%}\n@font-face{font-family:'Repli texte';" + LOC + ";font-weight:200 500;size-adjust:107%}\n@font-face{font-family:'Repli texte';" + LOC.replace("')", " Bold')") + ";font-weight:501 900;size-adjust:101%}")

# --- vocabulaire
rep('<a href="#guides">Guides</a>', '<a href="#guides">Blogue</a>')
rep('<span class="eyebrow">Guides de prix</span><h2 class="reveal">Combien ça coûte? Les réponses, avant même de nous appeler</h2>',
    '<span class="eyebrow">Blogue</span><h2 class="reveal">Des conseils clairs pour décider, avant même de nous appeler</h2>')
rep('<p class="reveal d1">Des guides clairs et à jour, rédigés par notre équipe.</p>', '<p class="reveal d1">Des articles et des guides à jour, rédigés par notre équipe.</p>')
rep('<li><a href="#">Guides de prix</a></li>', '<li><a href="#">Blogue</a></li>')
rep('chauffage auxiliaire', "chauffage d'appoint")

# --- menu mobile fonctionnel (le burger de v2 ne faisait rien)
MOB = ('<div class="m-mobile" id="menu-mobile">'
  '<a class="m-simple" href="#univers">Résidentiel</a><a class="m-simple" href="#univers">Commercial</a><a class="m-simple" href="#services">Services</a>'
  '<a class="m-simple" href="#guides">Blogue</a><a class="m-simple" href="#avis">Avis</a><a class="m-simple" href="#carrieres">Carrières</a><a class="m-simple" href="#">Contact</a>'
  '<a class="btn btn-r" href="#soumission">Demander une soumission</a></div>')
rep('</header>', MOB + '\n</header>')
rep('<span class="burger" aria-label="Menu"><svg class="ico" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></span>',
    '<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu-mobile"><svg class="ico ouvre" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="ico ferme" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>')
rep("var h=document.getElementById('entete');", "var h=document.getElementById('entete');var bg=h.querySelector('.burger');if(bg)bg.addEventListener('click',function(){var o=h.classList.toggle('open');bg.setAttribute('aria-expanded',o)});")

CSS = r'''
/* ===== v2.1 : bandeau de menu agrandi ===== */
.urgence{font-size:.9rem}
header.site .barre,header.site.solid .barre{height:6.5rem;gap:1.2rem;width:calc(100% - 2*clamp(1rem,2.2vw,3.2rem))}
.barre .logo{height:3.8rem;width:15.4rem}
.barre .logo img{height:3.8rem}
nav.principal{gap:0;font-size:1.1rem;font-weight:600}
nav.principal a{padding:.8rem .85rem}
.tel{font-size:1.08rem}
.actions{gap:1rem}
.actions .btn{padding:.95rem 1.45rem;font-size:1rem}
.hero{padding-top:clamp(11rem,18vh,13.5rem)}
footer.pied .logo{height:4.4rem}
.burger{border:0;cursor:pointer}
.burger .ferme{display:none}
header.site.open .burger .ouvre{display:none}header.site.open .burger .ferme{display:block}
.m-mobile{display:none}

/* aspect identique en haut de page et au défilement : même bleu, mêmes couleurs, même taille. Seul le fond devient opaque. */
header.site,header.site.solid{background:rgba(0,32,50,calc(.97*var(--p,0)));box-shadow:0 .4rem 1.9rem rgba(0,10,25,calc(.38*var(--p,0)));backdrop-filter:blur(calc(10px*var(--p,0)));transform:translateY(calc(-1px*var(--s,0)));transition:none;will-change:transform}
header.site.solid .urgence{max-height:2.9rem;opacity:1}
header.site.solid .logo .on-light{opacity:0}header.site.solid .logo .on-dark{opacity:1}
header.site.solid nav.principal a{color:#fff}header.site.solid nav.principal a:hover{background:rgba(255,255,255,.14)}
header.site.solid .tel{color:#fff}header.site.solid .tel .ico{color:var(--cyan)}
header.site.solid .burger{background:rgba(255,255,255,.14);color:#fff}
@media (max-width:1400px){.barre .logo{height:3.5rem;width:14.2rem}.barre .logo img{height:3.5rem}nav.principal{font-size:1.04rem}nav.principal a{padding:.7rem .62rem}.tel{font-size:1.02rem}.actions{gap:.8rem}.actions .btn{padding:.85rem 1.2rem;font-size:.95rem}header.site .barre{gap:.8rem}}
@media (max-width:1240px){nav.principal{font-size:1rem}nav.principal a{padding:.65rem .5rem}.barre .logo{height:3.2rem;width:13rem}.barre .logo img{height:3.2rem}.tel span{display:none}.actions .btn{padding:.8rem 1.05rem;font-size:.92rem}}
@media (max-width:1100px){
  header.site .barre,header.site.solid .barre{height:5.2rem}
  .barre .logo{height:3.3rem;width:13.4rem}.barre .logo img{height:3.3rem}
  header.site .m-mobile{display:none;position:absolute;left:0;right:0;top:100%;background:#fff;box-shadow:0 1.6rem 2.6rem rgba(0,30,50,.18);padding:1rem var(--gut) 1.6rem;max-height:calc(100vh - 5.4rem);overflow:auto}
  header.site.open .m-mobile{display:block}
  .m-mobile .m-simple{display:block;padding:1rem 0;border-bottom:1px solid #e1e8ea;font-weight:700;color:var(--marine);text-decoration:none;font-size:1.1rem}
  .m-mobile .btn{margin-top:1.2rem;width:100%}
  header.site.open{background:#fff}
  header.site.open .logo .on-light{opacity:1}header.site.open .logo .on-dark{opacity:0}
  header.site.open .burger{background:#eef3f4;color:var(--marine)}
  .actions .tel,.actions>.btn{display:none}
}
'''
i = t.index('</style>')
t = t[:i] + CSS + t[i:]
# le numéro de téléphone reste visible (icône + numéro); classe pour le masquer à l'étroit
rep('<a class="tel" href="tel:+14507539426">', '<a class="tel" href="tel:+14507539426">')

# --- Carrières : le poste de dessinateur est comblé, celui de magasinier est ouvert
rep('Frigoristes, ferblantiers, dessinateurs : des métiers qualifiés', 'Frigoristes, ferblantiers, magasiniers : des métiers qualifiés')
rep('<span>Dessinateur(trice) en ventilation<small>Lanaudière</small></span>', '<span>Magasinier(ère)<small>Joliette</small></span>')

# --- Secteurs desservis et bureau : deux blocs distincts, bien étiquetés
_a = t.index('<div id="contact">'); _b = t.index('  <div>\n    <span class="eyebrow">Questions fréquentes</span>')
_mrc = ['Joliette','Notre-Dame-des-Prairies','Saint-Charles-Borromée','Crabtree','Saint-Paul','Saint-Thomas','Notre-Dame-de-Lourdes','Saint-Ambroise-de-Kildare','Sainte-Mélanie','Saint-Pierre']
_chips = ''.join('<span>%s</span>' % m for m in _mrc)
_new = ('<div id="contact">\n'
 '    <span class="eyebrow">Secteurs desservis</span>\n'
 '    <h2 class="reveal">Nous desservons Joliette et Lanaudière</h2>\n'
 '    <p class="sect-plus reveal">Toute la MRC de Joliette et plusieurs secteurs voisins de Lanaudière. <a class="lien" href="#">Voir la liste complète des secteurs desservis</a></p>\n'
 '    <span class="eyebrow eyebrow-bureau">Où nous trouver</span>\n'
 '    <div class="carte-adresse reveal">\n'
 '      <h3>Notre bureau à Joliette</h3>\n'
 '      <dl>\n'
 '        <dt>Adresse</dt><dd>304, boulevard de l\'Industrie<br>Joliette (Québec) J6E 8V2</dd>\n'
 '        <dt>Téléphone</dt><dd><a href="tel:+14507539426">450-753-9426</a></dd>\n'
 '        <dt>Sans frais</dt><dd><a href="tel:+18009530153">1-800-953-0153</a></dd>\n'
 '        <dt>Heures</dt><dd>Lundi au vendredi, 8 h à 17 h<br>(fermé de 12 h à 13 h)</dd>\n'
 '        <dt>Fin de semaine</dt><dd>Sur rendez-vous avec un représentant</dd>\n'
 '        <dt>Urgence</dt><dd>24 h sur 24, 7 jours sur 7<br><a href="tel:+14507539426">450-753-9426</a></dd>\n'
 '      </dl>\n'
 '      <a class="lien" href="https://www.google.com/maps/dir/?api=1&destination=304+boulevard+de+l%27Industrie+Joliette+QC" target="_blank" rel="noopener">Obtenir l\'itinéraire <svg class="ico fl" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>\n'
 '    </div>\n'
 '  </div>\n')
t = t[:_a] + _new + t[_b:]
CSS_ZONE = """
/* secteurs desservis / bureau */
.sect-plus{color:var(--doux);margin:1.2rem 0 0;max-width:34em;font-size:1rem}
.eyebrow-bureau{margin-top:2.8rem}
.carte-adresse .lien{display:inline-flex;margin-top:1.4rem;color:var(--bleu);font-weight:700}
"""
_i = t.index('</style>'); t = t[:_i] + CSS_ZONE + t[_i:]

# --- bandeau du haut : l'urgence 24 h et les heures du bureau ne doivent pas se confondre
rep('<span class="pt"><i></i>Service d\'urgence 24 h<span class="hrs"> · Lundi au vendredi, 8 h à 17 h</span></span>', '<span class="pt"><i></i>Service d\'urgence 24 h sur 24, 7 jours sur 7</span>')
_a = t.index('<span class="adr">'); _b = t.index('</span>', _a) + 7
t = t[:_a] + '<span class="adr"><svg class="ico" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>Bureau ouvert du lundi au vendredi, 8 h à 17 h</span>' + t[_b:]

# --- défilement continu
rep("function onScroll(){h.classList.toggle('solid',window.scrollY>40)}",
    "var urg=h.querySelector('.urgence');function onScroll(){var y=window.scrollY,uh=urg?urg.offsetHeight:0;h.classList.toggle('solid',y>40);h.style.setProperty('--p',Math.max(0,Math.min(1,y/90)).toFixed(3));h.style.setProperty('--s',Math.max(0,Math.min(y,uh)))}")
# --- bandeau du haut supprimé (urgence 24 h, heures, sans frais : déjà dans le pied de page, la page Contact et les données structurées)
_a = t.index('  <div class="urgence"><div class="wrap">'); _b = t.index('</div></div>', _a) + len('</div></div>\n')
t = t[:_a] + t[_b:]
assert 'class="urgence"' not in t

# --- photos de contenu : vraies balises <img> (alt, dimensions, priorité), au lieu d'images de fond
rep("background:var(--img-hero) 12% 42%/cover no-repeat;", "")
rep('<div class="photo-hero" role="img" aria-label="Une cliente détendue sur son canapé"></div>', '<div class="photo-hero">{{PHOTO:hero:eager}}</div>')
import re as _re
t, _n = _re.subn(r'<div class="photo" style="background-image:url\(\{\{IMG_([A-Z]+)\}\}\)"></div>', lambda m: '<div class="photo">{{PHOTO:%s}}</div>' % {'RESIDENTIEL':'residentiel','COMMERCIAL':'commercial','THERMO':'thermo','ENTRETIEN':'entretien','CHAUFFAGE':'chauffage'}[m.group(1)], t); assert _n == 5, _n
t, _n = _re.subn(r'<div class="img" style="background-image:url\(\{\{IMG_([A-Z]+)\}\}\)">', lambda m: '<div class="img">{{PHOTO:%s}}' % {'RESIDENTIEL':'residentiel','GUIDE':'guide','CHAUFFAGE':'chauffage'}[m.group(1)], t); assert _n == 3, _n
rep("background:url({{IMG_EQUIPE}}) 40% center/cover}", "}")
rep('<div class="cadre"></div>', '<div class="cadre">{{PHOTO:equipe}}</div>')
CSS_IMG = """
/* photos de contenu */
.photo-hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:12% 42%}
.u-carte .photo img,.t-photo .photo img{width:100%;height:100%;object-fit:cover;object-position:center;display:block}
.guide .img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pourquoi .visuel .cadre img{width:100%;height:100%;object-fit:cover;object-position:40% center;display:block}
"""
_i = t.index('</style>'); t = t[:_i] + CSS_IMG + t[_i:]

# --- thermopompe murale : le mot « climatiseur mural » reste là où les gens le cherchent (article prix, page pilier);
#     ailleurs on parle de ce qu'on installe vraiment : la thermopompe murale
rep('<option>Une thermopompe</option><option>Un climatiseur mural</option>', '<option>Une thermopompe murale</option><option>Une thermopompe centrale</option>')
rep('Thermopompes, climatisation murale, chauffage et ventilation :', 'Thermopompes murales et centrales, chauffage et ventilation :')
rep('<li>Thermopompe</li><li>Climatiseur mural</li><li>Chauffage</li>', '<li>Thermopompe murale</li><li>Thermopompe centrale</li><li>Chauffage</li>')
rep('<h3 style="font-size:2.4rem">Thermopompe</h3><p>Murale ou centrale : installation, remplacement et conversion de votre système actuel. Moins de consommation, plus de confort, été comme hiver.</p>',
    '<h3 style="font-size:2.4rem">Thermopompe murale</h3><p>Aussi appelée climatiseur mural : elle chauffe et climatise sans conduits. Installation, remplacement et conversion de votre système actuel, été comme hiver.</p>')
rep('<h3>Climatiseur mural</h3><p>Vente et installation propre, dans les délais convenus. Le confort de chaque pièce, à votre rythme.</p>',
    '<h3>Thermopompe centrale</h3><p>Pour une maison avec conduits : installation, remplacement et conversion d\'un système existant, avec une soumission détaillée.</p>')
rep('<li><a href="#">Thermopompe</a></li><li><a href="#">Climatiseur mural</a></li>', '<li><a href="#">Thermopompe</a></li><li><a href="#">Thermopompe murale</a></li>')
rep('<summary>Combien coûte un climatiseur mural installé?</summary>', '<summary>Combien coûte une thermopompe murale (climatiseur mural) installée?</summary>')
# géothermie et planchers radiants : deux services différents, deux tuiles
BAS = '\n      <div class="bas"><span>Voir le service</span><span class="fl-c"><svg class="ico" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></div></a>'
rep('<a class="tuile t-beige t-clair s6 reveal" href="#"><h3>Géothermie et planchers radiants</h3><p>Conception et installation de systèmes géothermiques et radiants, pour un confort silencieux et durable.</p>',
    '<a class="tuile t-beige t-clair s4 reveal" href="#"><h3>Géothermie</h3><p>Conception et installation de systèmes géothermiques : chauffer et climatiser avec l\'énergie du sol, pour un confort silencieux et durable.</p>' + BAS + '\n    <a class="tuile t-ciel t-clair s4 reveal d1" href="#"><h3>Planchers radiants</h3><p>Une chaleur douce et uniforme par le plancher, sans bruit ni courant d\'air.</p>')
rep('<a class="tuile t-marine s6 reveal d1" href="#"><h3>Commercial', '<a class="tuile t-marine s4 reveal d2" href="#"><h3>Commercial')

# --- note et nombre d'avis : valeurs réelles de la fiche Google (4,7 sur 5, 202 avis Google, relevé du 2026-10-27)
rep('<span>4,9 sur 5<small>180+ avis clients</small></span>', '<span>4,7 sur 5<small>200+ avis Google</small></span>')
rep('<span data-count="4.9" data-dec="1">4,9</span><sup>/5</sup></div><p><b>180+ avis clients</b>Google et Facebook</p>', '<span data-count="4.7" data-dec="1">4,7</span><sup>/5</sup></div><p><b>200+ avis Google</b>Note moyenne des clients</p>')
rep('<div class="grand">4,9<small>/5</small></div>', '<div class="grand">4,7<small>/5</small></div>')
rep('aria-label="4,9 étoiles sur 5"', 'aria-label="4,7 étoiles sur 5"')
rep('<p>Plus de 180 clients nous ont évalués sur Google et Facebook. <em style="opacity:.7">[chiffres à valider sur la fiche Google]</em></p>', '<p>Plus de 200 clients nous ont évalués sur Google.</p>')

# --- phrase retirée (section Services de l'accueil) : elle promettait un prix sur chaque page
rep('\n    <p class="reveal d1">Chaque service a sa page dédiée : déroulement, prix, questions fréquentes.</p>', '')

# --- la photo (unité extérieure à gros boîtier) illustre une thermopompe centrale, pas une murale :
#     la grande tuile « Thermopompe murale » reçoit un dessin d'unité murale; la photo passe à la tuile « Thermopompe centrale »
ILLU_MURALE = ('<svg class="illu-murale" viewBox="0 0 420 190" aria-hidden="true" focusable="false">'
  '<rect x="18" y="14" width="384" height="112" rx="26" fill="#eef4f6"/>'
  '<rect x="18" y="14" width="384" height="46" rx="26" fill="#fff"/>'
  '<rect x="44" y="94" width="332" height="14" rx="7" fill="#c3d6dc"/>'
  '<rect x="44" y="94" width="332" height="5" rx="2.5" fill="#a9c2ca"/>'
  '<circle cx="368" cy="44" r="6" fill="#28b0d8"/>'
  '<rect x="44" y="36" width="70" height="8" rx="4" fill="#d7e4e8"/>'
  '<path d="M90 128c-8 18-8 32 0 50M170 130c-8 20-8 34 0 52M250 130c-8 20-8 34 0 52M330 128c-8 18-8 32 0 50" fill="none" stroke="#28b0d8" stroke-width="5" stroke-linecap="round" opacity=".55"/>'
  '</svg>')
rep('<a class="tuile t-photo s7 l2 reveal" href="#"><div class="photo">{{PHOTO:thermo}}</div>', '<a class="tuile t-marine t-ill s7 l2 reveal" href="#">' + ILLU_MURALE)
rep('<a class="tuile t-marine s5 reveal d1" href="#"><h3>Thermopompe centrale</h3>', '<a class="tuile t-photo s5 reveal d1" href="#"><div class="photo">{{PHOTO:thermo}}</div><h3>Thermopompe centrale</h3>')
CSS_ILLU = """
.t-ill,.t-photo{justify-content:flex-end}
.t-ill .bas,.t-photo .bas{margin-top:0}
.illu-murale{align-self:flex-end;width:min(26rem,72%);height:auto;margin:0 0 auto;filter:drop-shadow(0 1.2rem 1.6rem rgba(0,10,25,.35))}
@media (max-width:760px){.illu-murale{align-self:stretch;width:100%;margin-bottom:1.4rem}}
"""
_i = t.index('</style>'); t = t[:_i] + CSS_ILLU + t[_i:]

# --- tuiles photo : dégradé plus foncé pour que le texte reste lisible sur la photo
rep('background:linear-gradient(180deg,rgba(0,30,50,.1) 20%,rgba(0,30,50,.92) 100%)', 'background:linear-gradient(180deg,rgba(0,30,50,.5) 0%,rgba(0,30,50,.93) 100%)')

# --- équipe : les 65+ sont tous les employés (techniciens, administration, comptabilité, paie, répartition…), pas seulement des professionnels de métier
t = t.replace('65 professionnels', '65 employés')
rep('<p><b>Professionnels</b>à votre service</p>', '<p><b>Employés</b>à votre service</p>')
rep("<b>professionnels</b>frigoristes, ferblantiers, dessinateurs et équipes d'installation", "<b>employés</b>frigoristes, ferblantiers, dessinateurs, chargés de projets, installation, répartition et administration")

# --- pied de page : services classés par besoin, avec le mot « thermopompe » (plus forte demande) dans le premier lien
rep('<li><a href="#">Thermopompe</a></li><li><a href="#">Thermopompe murale</a></li><li><a href="#">Réparation et dépannage</a></li><li><a href="#">Entretien et nettoyage</a></li><li><a href="#">Ventilation</a></li><li><a href="#">Commercial</a></li>',
    '<li><a href="#">Thermopompes et climatisation</a></li><li><a href="#">Chauffage</a></li><li><a href="#">Ventilation et qualité de l\'air</a></li><li><a href="#">Réparation et dépannage</a></li><li><a href="#">Entretien et nettoyage</a></li><li><a href="#">Commercial</a></li>')

# Référencement local et liens vers les pages du site
rep('<title>Chauffage, climatisation et thermopompe à Joliette | Bédard</title>', '<title>Thermopompes, climatisation et chauffage à Joliette | Bédard</title>')
rep('<meta name="description" content="Plus de 65 employés en chauffage, climatisation, thermopompe, ventilation et réfrigération à Joliette et dans Lanaudière. Plus de 40 ans d\'expertise. Service d\'urgence 24 h.">', '<meta name="description" content="Bédard installe, répare et entretient vos thermopompes à Joliette et dans Lanaudière. Chauffage, ventilation et réfrigération commerciale depuis 1983.">\n<link rel="canonical" href="https://cbedard.com/">')
rep('Plus de 65 employés · Joliette et Lanaudière', 'Depuis 1983 · Joliette et Lanaudière')
rep('Chauffage, climatisation et ventilation à <em>Joliette</em>', 'Thermopompes et climatisation à <em>Joliette</em>')
rep('      <p class="lead reveal d2"><b>Le chef de file régional du confort thermique.</b> Plus de 40 ans d\'expertise, une équipe de plus de 65 employés et un service d\'urgence 24 h, pour votre maison comme pour votre commerce.</p>', '      <p class="lead reveal d2"><b>Nos employés installent votre thermopompe murale ou centrale.</b> Partout dans Lanaudière, notre équipe assure aussi la réparation et l’entretien de vos systèmes de chauffage et de ventilation.</p>')
rep('<b>employés</b>frigoristes, ferblantiers, dessinateurs, chargés de projets, installation, répartition et administration <em style="opacity:.6">[à valider]</em></span>', '<b>employés</b>De la vente à l’entretien, sans sous-traitance.</span>')
rep('Rejoignez une équipe de plus de 65 employés', 'Joignez-vous à l’équipe Bédard')
rep('Plus de 65 employés à votre service.', 'RBQ 2163-6048-78.')
rep('Votre bâtiment, conçu et entretenu pour durer', 'Réfrigération et ventilation commerciales')
rep('Réfrigération commerciale, ventilation, ferblanterie et entretien périodique pour les commerces et les bâtiments.', 'De la conception des conduits à l’entretien préventif de vos équipements, nos équipes accompagnent les commerces de Lanaudière.')
rep("Tout ce qu'il faut pour un confort sans compromis", 'Chauffage, climatisation et ventilation')
rep('Voir le service', 'Voir les thermopompes murales')
rep('Voir le service', 'Voir les thermopompes centrales')
rep('Une installation propre, à la date convenue, par une équipe qualifiée.', 'Nos employés réalisent votre installation sans sous-traitance.')
rep('Nous desservons Joliette et Lanaudière', 'Joliette et toute la région de Lanaudière')
rep('    <p class="sect-plus reveal">Toute la MRC de Joliette et plusieurs secteurs voisins de Lanaudière. <a class="lien" href="#">Voir la liste complète des secteurs desservis</a></p>', '    <p class="sect-plus reveal">Nous desservons tout Lanaudière, de Terrebonne à Saint-Michel-des-Saints en passant par Repentigny, Joliette et Rawdon, ainsi que l’est de Montréal. En Mauricie et dans les Laurentides, nous couvrons certains secteurs voisins de Lanaudière. <a class="lien" href="/contact-climatisation-joliette/">Vérifier votre secteur avec notre équipe</a></p>')
rep("    <details><summary>Combien coûte une thermopompe murale (climatiseur mural) installée?</summary><p>Le prix dépend de la puissance, du nombre de zones et de l'installation. Nous vous remettons une soumission détaillée après avoir évalué votre projet. <em>[Fourchette de prix à valider avant publication]</em></p></details>", '    <details><summary>Combien coûte une thermopompe murale installée?</summary><p>Le prix dépend de la puissance, du nombre de zones et des travaux électriques. Pour une soumission, précisez les pièces à desservir et le chauffage actuel. <a class="lien" href="/services/installation-thermopompe-joliette/">Voir les étapes de l’installation</a>.</p></details>\n    <details><summary>Quelle garantie couvre la main-d’œuvre?</summary><p>{{G_MO}}</p></details>\n    <details><summary>Offrez-vous du financement?</summary><p>Oui. Vous pouvez demander un financement avec Financeit, sous réserve d’approbation. Mentionnez votre intérêt lors de la demande de soumission.</p></details>')
rep('<a class="logo" href="#" aria-label="Bédard — Performance thermique">', '<a class="logo" href="/" aria-label="Bédard — Performance thermique">')
rep('<a class="m-simple" href="#">Contact', '<a class="m-simple" href="/contact-climatisation-joliette/">Contact')
rep('<a class="u-carte reveal" href="#">', '<a class="u-carte reveal" href="/residentiel/">')
rep('<a class="u-carte reveal d1" href="#">', '<a class="u-carte reveal d1" href="/commercial/">')
rep('<a class="tuile t-marine t-ill s7 l2 reveal" href="#">', '<a class="tuile t-marine t-ill s7 l2 reveal" href="/produits/chauffage/thermopompes-murales/">')
rep('<a class="tuile t-photo s5 reveal d1" href="#">', '<a class="tuile t-photo s5 reveal d1" href="/produits/chauffage/thermopompes-centrales/">')
rep('<a class="tuile t-photo s4 reveal" href="#">', '<a class="tuile t-photo s4 reveal" href="/services/entretien-nettoyage-thermopompe-climatiseur-joliette/">')
rep('<a class="tuile t-photo s4 reveal d1" href="#">', '<a class="tuile t-photo s4 reveal d1" href="/produits/chauffage/">')
rep('<a class="tuile t-ciel t-clair s4 reveal d2" href="#">', '<a class="tuile t-ciel t-clair s4 reveal d2" href="/produits/qualite-de-lair/">')
rep('<a class="tuile t-beige t-clair s4 reveal" href="#">', '<a class="tuile t-beige t-clair s4 reveal" href="/produits/geothermie/">')
rep('<a class="tuile t-ciel t-clair s4 reveal d1" href="#">', '<a class="tuile t-ciel t-clair s4 reveal d1" href="/produits/planchers-radiants/">')
rep('<a class="tuile t-marine s4 reveal d2" href="#">', '<a class="tuile t-marine s4 reveal d2" href="/commercial/">')
rep('<a class="btn btn-m" href="#">Lire tous les avis ', '<a class="btn btn-m" href="/avis/">Lire tous les avis ')
rep('<a class="guide reveal" href="#">', '<a class="guide reveal" href="/air-climatise-mural-a-quel-prix-sattendre/">')
rep('<a class="guide reveal d1" href="#">', '<a class="guide reveal d1" href="/remplacer-thermopompe-a-quel-prix/">')
rep('<a class="guide reveal d2" href="#">', '<a class="guide reveal d2" href="/quel-est-meilleur-humidificateur-pour-maison/">')
rep('<a class="btn btn-b" href="#">Voir les postes ', '<a class="btn btn-b" href="/carrieres/">Voir les postes ')
rep('<a class="poste" href="#">', '<a class="poste" href="/carrieres/">', 3)
rep('<a href="#">Thermopompes et climatisation', '<a href="/climatiseur-mural-air-climatise-thermopompe-joliette/">Thermopompes et climatisation')
rep('<a href="#">Chauffage', '<a href="/produits/chauffage/">Chauffage')
rep('<a href="#">Ventilation et qualité de l\'air', '<a href="/produits/qualite-de-lair/">Ventilation et qualité de l\'air')
rep('<a href="#">Réparation et dépannage', '<a href="/services/reparation-thermopompe-climatiseur-joliette/">Réparation et dépannage')
rep('<a href="#">Entretien et nettoyage', '<a href="/services/entretien-nettoyage-thermopompe-climatiseur-joliette/">Entretien et nettoyage')
rep('<a href="#">Commercial', '<a href="/commercial/">Commercial')
rep('<a href="#">Blogue', '<a href="/blogue/">Blogue')
rep('<a href="#">Avis clients', '<a href="/avis/">Avis clients')
rep('<a href="#">Boutique de filtres', '<a href="/boutique-web/">Boutique de filtres')
rep('<a href="#">Carrières', '<a href="/carrieres/">Carrières')
rep('<a href="#">Contact', '<a href="/contact-climatisation-joliette/">Contact')

# Le menu est aussi utilisé sur les pages intérieures.
for fragment, label, url in [
    ('univers', 'Résidentiel', 'residentiel'), ('univers', 'Commercial', 'commercial'),
    ('services', 'Services', 'services'), ('guides', 'Blogue', 'blogue'),
    ('avis', 'Avis', 'avis'), ('carrieres', 'Carrières', 'carrieres')
]:
    rep(f'href="#{fragment}">{label}</a>', f'href="/{url}/">{label}</a>', 2)


# ---- Accueil allégé (décembre 2026) : même visuel, moins de texte et moins de blocs
rep('Aussi appelée climatiseur mural : elle chauffe et climatise sans conduits. Installation, remplacement et conversion de votre système actuel, été comme hiver.', 'Aussi appelée climatiseur mural : elle climatise l’été et chauffe le reste de l’année, sans conduits.')
rep('<p>Thermopompes murales et centrales, chauffage et ventilation : le bon système, installé proprement et entretenu dans le temps.</p>', '<p>Le bon système, installé proprement et entretenu dans le temps.</p>')
rep('<p>De la conception des conduits à l’entretien préventif de vos équipements, nos équipes accompagnent les commerces de Lanaudière.</p>', '<p>De la conception des conduits à l’entretien préventif de vos équipements.</p>')
rep('Un seul partenaire, pour la maison comme pour le commerce', 'Pour la maison comme pour le commerce')
rep('\n    <p class="reveal d1">Des solutions complètes, conçues, installées et entretenues par la même équipe.</p>', '')
rep('\n    <p class="reveal d1">Des articles et des guides à jour, rédigés par notre équipe.</p>', '')
rep('Des conseils clairs pour décider, avant même de nous appeler', 'Des conseils clairs pour décider')
rep("<p>Pour une maison avec conduits : installation, remplacement et conversion d'un système existant, avec une soumission détaillée.</p>", '<p>Pour une maison avec conduits : installation et remplacement.</p>')
rep('<p>Frigoristes, ferblantiers, magasiniers : des métiers qualifiés, une entreprise établie et de vrais projets. Découvrez nos postes ouverts.</p>', '<p>Des métiers qualifiés, une entreprise établie et de vrais projets.</p>')
rep('Un suivi courtois et efficace, de la soumission à la mise en service. Un seul interlocuteur, une équipe complète derrière lui.', 'Un seul interlocuteur, et nos propres employés pour l’installation.')
rep('Nous arrivons à la date prévue, nous travaillons proprement et nous laissons les lieux impeccables.', 'Nous arrivons à la date prévue et nous laissons les lieux impeccables.')
rep("Un service d'entretien périodique personnalisé et une équipe d'urgence disponible 24 h sur 24.", 'Un entretien périodique personnalisé et une urgence 24 h.')
rep('Nous desservons tout Lanaudière, de Terrebonne à Saint-Michel-des-Saints en passant par Repentigny, Joliette et Rawdon, ainsi que l’est de Montréal. En Mauricie et dans les Laurentides, nous couvrons certains secteurs voisins de Lanaudière.', 'De Terrebonne à Saint-Michel-des-Saints, en passant par Repentigny, Joliette et Rawdon. Nous desservons aussi l’est de Montréal et certains secteurs voisins en Mauricie et dans les Laurentides.')
rep('Vérifier votre secteur avec notre équipe', 'Voir les secteurs desservis')
rep('<summary>Combien coûte une thermopompe murale installée?</summary><p>Le prix dépend de la puissance, du nombre de zones et des travaux électriques. Pour une soumission, précisez les pièces à desservir et le chauffage actuel. <a class="lien" href="/services/installation-thermopompe-joliette/">Voir les étapes de l’installation</a>.</p>', '<summary>Combien coûte une thermopompe murale (climatiseur mural) installée?</summary><p>Comptez {{P_MUR}}, selon la capacité. {{P_COND}} <a class="lien" href="/remplacer-thermopompe-a-quel-prix/">Voir les prix par capacité</a></p>')
# second bouton du haut de page : demander un service (le téléphone est déjà dans l'en-tête)
_i = t.index('<a class="btn btn-l" href="tel:+14507539426">'); _j = t.index('</a>', _i) + 4
t = t[:_i] + '<a class="btn btn-l" href="/demande-service/">Demander un service</a>' + t[_j:]
# troisième rangée de tuiles et section « étapes » : remplacées par une ligne de liens
_i = t.index('    <a class="tuile t-beige t-clair s4 reveal" href="/produits/geothermie/">'); _j = t.index('  </div>\n</div></section>', _i)
t = t[:_i] + '  </div>\n  <p class="aussi reveal"><b>Aussi chez Bédard</b><a href="/produits/geothermie/">Géothermie</a><a href="/produits/planchers-radiants/">Planchers radiants</a><a href="/produits/chauffage/fournaises-electriques/">Fournaises électriques</a><a href="/services/installation-thermopompe-joliette/">Installation de thermopompe</a><a href="/financement/">Financement</a></p>' + t[_j + len('  </div>'):]
_i = t.index('<!-- ================= ÉTAPES'); _j = t.index('<!-- ================= ZONE + FAQ', _i)
t = t[:_i] + t[_j:]
# marques, sous les avis
rep('<!-- ================= GUIDES', '<!-- ================= MARQUES ================= -->\n<div class="marques"><div class="wrap"><span>Nous installons</span><b>Mitsubishi Electric</b><b>Daikin</b><b>Carrier</b><b>Stelpro</b><b>Aldes</b></div></div>\n\n<!-- ================= GUIDES')
rep('</style>', """
/* accueil allégé */
.aussi{display:flex;flex-wrap:wrap;gap:.7rem;align-items:center;margin-top:1.8rem}
.aussi b{color:var(--marine);margin-right:.5rem}
.aussi a{padding:.6rem 1.15rem;border-radius:999px;border:1px solid #c9d8dd;color:var(--marine);font-weight:600;font-size:.96rem;text-decoration:none;transition:background .2s,border-color .2s}
.aussi a:hover{background:var(--ciel);border-color:var(--ciel)}
.marques{background:#f3f8f9;border-top:1px solid #dde7ea}
.marques .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:1rem 2.4rem;padding-top:2rem;padding-bottom:2rem}
.marques span{color:var(--doux);font-size:.95rem}
.marques b{color:var(--marine);font-size:1.3rem;letter-spacing:-.02em}
.u-carte{min-height:31rem}
@media (max-width:640px){.u-carte{min-height:25rem}.tuile{min-height:13.5rem}.marques .wrap{justify-content:flex-start}.marques span{flex:1 0 100%}.marques b{font-size:1.12rem}.chiffres .n{font-size:3rem}}
</style>""")

# Réutiliser les questions visibles pour éviter deux versions des réponses.
import json, re
ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
schema = json.loads(ld[1])
company, faq = schema['@graph']
company.pop('numberOfEmployees', None)
company.update(name='Bédard', foundingDate='1983', areaServed=['Lanaudière', 'Joliette', 'Est de Montréal', 'Secteurs de la Mauricie et des Laurentides limitrophes de Lanaudière'])
pairs = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', t)
assert len(pairs) == t.count('<summary>') > 0
faq['mainEntity'] = [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}}
    for q, a in pairs
]
rep(ld[1], '\n' + json.dumps(schema, ensure_ascii=False) + '\n')

open('source-accueil-v21.template.html', 'w', encoding='utf-8').write(t)
print(len(t) // 1024, 'Ko')
