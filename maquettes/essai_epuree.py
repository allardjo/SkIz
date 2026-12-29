"""Essai : version « épurée » de l'accueil et du contrôle de bâtiment, à comparer dans l'aperçu avec l'actuelle.
Direction demandée le 29 décembre 2026 : plus d'air, lettrage mince, fonds clairs, ton moins agressif.
Appelé par apercu.py. Ne touche ni aux pages du site ni au thème WordPress."""
import re, shutil
from pathlib import Path
LOGOS = Path(__file__).resolve().parent / 'img/produits/marques'
MARQUES = [('mitsubishi-electric.svg', 'Mitsubishi Electric', 166, 49, 2.9), ('daikin.svg', 'Daikin', 183, 39, 1.75), ('carrier.svg', 'Carrier', 288, 116, 3.1), ('stelpro.webp', 'Stelpro', 252, 40, 1.45), ('aldes.webp', 'Aldes', 245, 44, 1.5)]
T = '450-753-9426'
F = '<svg class="ico fl" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
TEL = f'<a class="nw" href="tel:+14507539426">{T}</a>'
PAIRES = {'accueil': 'accueil-epuree', 'controle-de-batiment-joliette': 'controle-epuree'}
FAMILLES = [[['accueil', 'Ancienne'], ['accueil-epuree', 'Beige'], ['accueil-revisee', 'Révisée']], [['controle-de-batiment-joliette', 'Ancienne'], ['controle-epuree', 'Beige']]]

CSS = '''<style>
.ep{--font-titre:"Mona Sans","Repli texte",system-ui,sans-serif;--doux:#566a75;--trait:#dde5e8;--pale:#f4f7f8;--max:84rem;background:#fff}
.ep h1,.ep h2,.ep h3,.ep h4{font-weight:450;font-stretch:100%;letter-spacing:-.022em;line-height:1.14;color:var(--marine)}
.ep main section{padding:6.8rem 0}
.ep h1,.ep h2,.ep blockquote{text-wrap:balance}
.ep h2{font-size:clamp(1.85rem,2.7vw,2.5rem);max-width:17em}
.ep h3{font-size:1.3rem;font-weight:500;letter-spacing:-.012em;line-height:1.25}
.ep .tx{color:var(--doux);font-size:1.06rem;line-height:1.65;max-width:36em}.ep .tx+.tx{margin-top:1rem}
.ep .tx a,.ep .fine a{color:var(--bleu);font-weight:550;text-decoration:none}
.ep .pale{background:var(--pale)}
.ep .btn{border-radius:.7rem;font-weight:500;font-size:1rem;padding:.95rem 1.5rem;box-shadow:none}
.ep .btn:hover{transform:none}
.ep .btn-m,.ep .btn-r{background:var(--marine);color:#fff}.ep .btn-m:hover,.ep .btn-r:hover{background:var(--bleu)}
.ep .va{display:inline-flex;gap:.5rem;align-items:center;font-weight:500;color:var(--marine);text-decoration:none}.ep .va .ico{color:var(--cyan);width:1.1rem;height:1.1rem;transition:transform .2s}.ep .va:hover .ico{transform:translateX(.25rem)}
.ep main a:focus-visible,.ep main summary:focus-visible{outline:3px solid var(--cyan);outline-offset:4px;border-radius:.3rem}
/* en-tête toujours blanc */
.ep header.site.solid{background:#fff;box-shadow:none;border-bottom:1px solid var(--trait);-webkit-backdrop-filter:none;backdrop-filter:none;transition:background .3s}
.ep header.site.solid.defile:not(.open){background:rgba(255,255,255,.8);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-color:rgba(0,54,80,.1)}
.ep header.site .logo .on-dark{opacity:0!important}.ep header.site .logo .on-light{opacity:1!important}
.ep #entete #bn-nav summary::after{border-color:var(--bleu);color:var(--bleu);opacity:.75}.ep #entete #bn-nav summary,.ep #entete #bn-nav>a,.ep #entete .tel{color:var(--marine)}.ep #entete .tel .ico{color:var(--bleu)}
.ep #entete:not(.bn-small) #bn-nav summary:hover,.ep #entete:not(.bn-small) #bn-nav details[open] summary,.ep #entete:not(.bn-small) #bn-nav>a:hover{background:var(--pale)}
.ep #entete .burger{color:var(--marine);background:var(--pale);border-color:var(--trait)}.ep #entete .burger *{color:var(--marine)}
.ep #bn-nav>a{font-weight:500}.ep .bn-panel{border-radius:1.1rem;box-shadow:0 1.2rem 3rem rgba(0,54,80,.12);border:1px solid var(--trait)}.ep .bn-panel strong{text-transform:none;letter-spacing:0;font-size:.95rem;font-weight:500;color:var(--doux)}.ep .bn-panel a{font-weight:450}.ep .bn-panel .bn-tout,.ep .bn-panel .bn-card *{font-weight:500}
.ep #bn-nav summary,.ep #bn-nav .bn-mobile{font-weight:500}.ep .tel{font-weight:500}.ep .actions .btn{padding:.8rem 1.25rem;font-size:.95rem}
/* haut de page */
.ep .hero{background:#fff;color:var(--texte);padding:9.6rem 0 4.6rem}.ep .hero::before,.ep .hero::after{display:none}
.ep .hero .wrap{display:grid;grid-template-columns:1fr 1.02fr;gap:5rem;align-items:center}
.ep .hero h1{color:var(--marine);font-size:clamp(2.25rem,3.7vw,3.35rem);line-height:1.1;letter-spacing:-.03em;font-stretch:100%;margin-bottom:1.5rem;max-width:12em}
.ep .hero p.lead{color:var(--doux);font-size:1.16rem;line-height:1.6;margin-bottom:2.1rem;max-width:30em}
.ep .hero .cta{gap:1.6rem;align-items:center}
.ep .hero .fine{margin-top:2.2rem;color:var(--doux);font-size:.98rem}
.ep .fil{color:var(--doux);margin-bottom:1.6rem}.ep .fil a{color:var(--doux)}.ep .fil b{color:var(--marine);font-weight:500}
/* départ de soumission : une ligne discrète */
.ep .dep .devis,.ep .dep .devis-carte{background:var(--pale);box-shadow:none;border-radius:1.25rem;padding:1.7rem 2rem;display:grid;grid-template-columns:1.1fr 1.3fr 1fr auto;gap:1.2rem;align-items:end;width:auto;max-width:none;margin:0}
.ep .dep .devis-zone{margin:0}
.ep .dep h2{font-size:1.3rem;font-stretch:100%;max-width:none;font-weight:500;letter-spacing:-.012em;margin:0 0 .25rem}.ep .dep .sous,.ep .dep .tt p{margin:0;color:var(--doux);font-size:.95rem}
.ep .dep .champ{margin:0}.ep .dep label{text-transform:none;letter-spacing:0;font-weight:500;font-size:.92rem}
.ep .dep input,.ep .dep select{background-color:#fff;border:1px solid #c9d4d9;border-radius:.7rem;height:3.2rem;font-weight:450}.ep .dep .btn{height:3.2rem;padding:0 1.5rem}
.ep .dep .note{display:none}
/* trois repères */
.ep .rep{display:grid;grid-template-columns:repeat(3,1fr)}
.ep .rep div{padding:.3rem 2.6rem;border-left:1px solid var(--trait)}.ep .rep div:first-child{padding-left:0;border:0}
.ep .rep b{display:block;font-weight:350;font-size:clamp(2.4rem,3.8vw,3.4rem);letter-spacing:-.035em;line-height:1.1;color:var(--marine)}.ep .rep span{display:block;margin-top:.7rem;color:var(--doux);max-width:18em}
.ep .rep a{color:var(--bleu);text-decoration:none;font-weight:550}
.ep .entete{display:grid;grid-template-columns:1.1fr .9fr;gap:4rem;align-items:end;margin-bottom:3.4rem}
/* services en photos */
.ep .quatre{display:grid;grid-template-columns:repeat(4,1fr);gap:1.6rem}
.ep .quatre a{text-decoration:none;display:block}.ep .quatre .im{display:block;height:17.5rem;border-radius:1.1rem;overflow:hidden;background:var(--pale);margin-bottom:1.3rem}
.ep .quatre img{width:100%;height:100%;object-fit:cover;transition:transform .7s}.ep .quatre a:hover img{transform:scale(1.03)}.ep .quatre .prod img{object-fit:contain;padding:1.8rem;mix-blend-mode:multiply}
.ep .quatre h3{margin-bottom:.45rem}.ep .quatre p{color:var(--doux);font-size:1rem;margin-bottom:.9rem}
/* listes avec filets */
.ep .rangs{list-style:none;border-bottom:1px solid var(--trait)}
.ep .rangs a{display:grid;grid-template-columns:1fr 1.15fr auto;gap:2rem;align-items:center;padding:1.55rem 0;border-top:1px solid var(--trait);text-decoration:none}
.ep .rangs b{font-weight:450;font-size:1.4rem;letter-spacing:-.018em;color:var(--marine);line-height:1.25}.ep .rangs span{color:var(--doux)}.ep .rangs .ico{color:var(--cyan)}.ep .rangs a:hover b{color:var(--bleu)}
.ep .suite{margin-top:3.6rem}
.ep .duo{display:grid;grid-template-columns:1fr 1fr;gap:5rem;align-items:center}.ep .duo h2,.ep .deux h2,.ep .bloc h2{margin-bottom:1.3rem}
.ep .duo .ph img{width:100%;height:28rem;object-fit:cover;border-radius:1.25rem}
.ep .trois{display:grid;grid-template-columns:repeat(3,1fr);gap:3rem;margin-top:3rem}.ep .trois h3{margin-bottom:.6rem}.ep .trois p{color:var(--doux)}.ep .trois>div{border-top:1px solid #cfdade;padding-top:1.5rem}
.ep .cit blockquote{font-weight:350;font-size:clamp(1.6rem,2.5vw,2.25rem);line-height:1.35;letter-spacing:-.02em;color:var(--marine);max-width:27em}
.ep cite{display:block;font-style:normal;color:var(--doux);margin-top:1.1rem}
.ep .cit .deux{margin-top:3.4rem}.ep .cit .deux p{max-width:32em}
.ep .deux{display:grid;grid-template-columns:1fr 1fr;gap:5rem}
.ep .liste{list-style:none;margin-top:1.6rem}.ep .liste li{padding:1.15rem 0;border-top:1px solid var(--trait);color:var(--doux)}.ep .liste b{display:block;font-weight:500;color:var(--marine);font-size:1.1rem;margin-bottom:.15rem}
.ep .liste+.btn{margin-top:1.4rem}.ep .pale .liste li{border-color:#d3dde1}
.ep .marq{padding:0 0 6.8rem}.ep .marq p{color:var(--doux);margin-bottom:2.2rem}
.ep .marq ul{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:2.4rem 3rem;flex-wrap:wrap}.ep .marq img{width:auto;opacity:.8}
.ep .carte-adresse{box-shadow:none;border:1px solid var(--trait);border-radius:1.1rem;margin-top:0}.ep .carte-adresse dd{font-weight:500}.ep .carte-adresse .lien{font-weight:500}
.ep h3.ou{margin:2.6rem 0 1.1rem}
.ep details{border-color:var(--trait)}.ep details:first-of-type{border-color:var(--trait)}.ep main summary{font-weight:500;font-size:1.1rem}.ep main summary::after,.ep main details[open] summary::after{background:none;color:var(--bleu);font-weight:400}
.ep .zone-faq h2,.ep .faq-zone h2{margin-bottom:1.4rem}
/* écran d'exemple, en clair */
.ep .ctl-ecran{background:#fff;color:var(--marine);border:1px solid var(--trait);border-radius:1.25rem;box-shadow:0 1.6rem 3.6rem rgba(0,54,80,.09)}
.ep figure{margin:0}.ep .ctl-tete span{color:var(--doux)}.ep .ctl-tete b,.ep .ctl-ecran li b{font-weight:500}
.ep .ctl-ecran ul{gap:0}.ep .ctl-ecran li{background:none;border-radius:0;border-top:1px solid var(--trait);padding:1.05rem .4rem}
.ep .ctl-ecran li span{font-weight:400;font-size:1.5rem;letter-spacing:-.02em}.ep .ctl-ecran li i,.ep .ctl-ecran .nuit i,.ep .ctl-ecran .alerte i{color:var(--doux)}
.ep figcaption{margin-top:.9rem;font-size:.9rem;color:var(--doux);text-align:center}
/* fin de page */
.ep .fin{background:var(--marine);color:#fff;padding:5.4rem 0}.ep .fin .wrap{display:grid;grid-template-columns:1.3fr auto;gap:3rem;align-items:center}.ep .fin h2{color:#fff;margin-bottom:.8rem}.ep .fin p{color:#c9dbe1;font-size:1.06rem}
.ep .fin .act{display:flex;gap:1.8rem;align-items:center;flex-wrap:wrap}.ep .fin .btn{background:#fff;color:var(--marine)}.ep .fin .btn:hover{background:var(--ciel)}.ep .fin .act>a:last-child{color:#fff;text-decoration:none;font-weight:500;font-size:1.15rem}
.ep footer.pied{background:var(--marine);color:#b9ccd4;border-top:1px solid rgba(255,255,255,.14)}.ep footer.pied h4{color:#fff;font-size:1rem;letter-spacing:0;text-transform:none;font-weight:500}.ep footer.pied .legal{border-color:rgba(255,255,255,.14);color:#a5bbc4}
.ep footer.pied .logo{margin-left:-1.04rem}/* le fichier du logo a une marge à gauche */
.ep .barre-mobile{box-shadow:0 -1px 0 var(--trait)}.ep .barre-mobile a{font-weight:500}.ep .barre-mobile a:first-child{background:#fff;color:var(--marine)}.ep .barre-mobile a:last-child{background:var(--marine)}
@media(max-width:1000px){
.ep main section{padding:4.2rem 0}.ep .hero{padding:7.4rem 0 2.6rem}
.ep .hero .wrap,.ep .duo,.ep .deux,.ep .entete,.ep .fin .wrap{grid-template-columns:1fr;gap:2.6rem}.ep .entete{gap:1rem;margin-bottom:2.4rem}
.ep .duo .ph img{height:19rem}
.ep .quatre{grid-template-columns:1fr 1fr}.ep .trois{grid-template-columns:1fr;gap:2rem}
.ep .dep .devis,.ep .dep .devis-carte{grid-template-columns:1fr;padding:1.6rem}
.ep .rangs a{grid-template-columns:1fr auto;gap:.2rem 1.4rem;padding:1.25rem 0}.ep .rangs span{grid-area:2/1}.ep .rangs .ico{grid-area:1/2/3/3}
.ep .marq{padding-bottom:4.2rem}
}
@media(max-width:620px){
.ep .rep{grid-template-columns:1fr}.ep .rep div,.ep .rep div:first-child{padding:1.3rem 0;border:0;border-top:1px solid var(--trait)}.ep .rep div:first-child{border:0;padding-top:0}
.ep .marq ul{display:grid;grid-template-columns:1fr 1fr;justify-items:start;gap:2.2rem 1.5rem}.ep .quatre{grid-template-columns:1fr;gap:2.2rem}.ep .quatre .im{height:13.5rem}
}
</style>'''

# Haut de page : une grande photo en courbe qui va jusqu'au bord de l'écran, avec deux bandes qui suivent la courbe.
CSS += """<style>
.ep .hero{overflow:hidden;padding:5.75rem 0 0;margin-bottom:3.2rem}.ep .hero .wrap{grid-template-columns:.86fr 1.14fr;gap:3rem;min-height:40rem}
.courbe{position:relative;height:40rem;isolation:isolate;margin-right:calc(-1*max(var(--gut),(100vw - var(--max))/2))}
.courbe .cadre{position:absolute;inset:-.6rem 0 4rem 4rem;overflow:hidden;border-radius:0 0 0 22rem}.courbe img{display:block;width:100%;height:100%;object-fit:cover;object-position:var(--ou,50% 50%)}
.courbe::before,.courbe::after{content:"";position:absolute;z-index:-1}.courbe::before{inset:-.6rem 0 0;background:#eef4f6;border-radius:0 0 0 26rem}.courbe::after{inset:-.6rem 0 2rem 2rem;background:#bbe4eb;border-radius:0 0 0 24rem}
@media(prefers-reduced-motion:no-preference){@keyframes courbe{from{transform:scale(1.07)}}.courbe img{animation:courbe 1.6s cubic-bezier(.2,.7,.2,1)}}
@media(max-width:1000px){.ep .hero{padding:7.4rem 0 0;margin-bottom:2.2rem}.ep .hero .wrap{grid-template-columns:1fr;gap:2.4rem;min-height:0}.courbe{height:21rem}
.courbe .cadre{inset:0 0 2rem 2rem;border-radius:0 0 0 10rem}.courbe::before{inset:0;border-radius:0 0 0 12rem}.courbe::after{inset:0 0 1rem 1rem;border-radius:0 0 0 11rem}}
</style>"""
def courbe(photo, ou): return f'<div class="courbe" style="--ou:{ou}"><div class="cadre">{photo}</div></div>'

# Couleurs retenues : sections bleu pâle, et le beige du logo à partir de « Un projet ou une question? » seulement (plus haut, il détonne à côté du blanc).
CSS += """<style>
.ep{--pale:#e2f2f6;--doux:#4d626d}.ep .dep .devis,.ep .dep .devis-carte{background:#cdeaf0}.ep .courbe::before{background:#e2f2f6}
.ep .rep b{color:var(--bleu)}.ep .rangs .ico,.ep .va .ico{color:var(--bleu)}
.ep .trois>div{border-top:3px solid var(--cyan)}.ep .pale .liste li,.ep .pale details,.ep .pale details:first-of-type{border-color:#c2dde4}.ep .carte-adresse{border-color:#c2dde4}
.ep .fin h2,.ep .fin .act>a:last-child,.ep footer.pied h4{color:var(--beige)}
.ep .fin p,.ep footer.pied,.ep footer.pied a,.ep footer.pied p,.ep footer.pied .legal,.ep footer.pied .legal *{color:rgba(229,228,217,.8)}.ep footer.pied a:hover{color:var(--beige)}
.ep .fin .btn{background:var(--beige);color:var(--marine)}.ep .fin .btn:hover{background:#fff}
.ep footer.pied,.ep footer.pied .legal{border-color:rgba(229,228,217,.2)}
</style>"""

def rangs(L):
    return '<ul class="rangs">' + ''.join(f'<li><a href="{u}"><b>{t}</b><span>{d}</span>{F}</a></li>' for u, t, d in L) + '</ul>'

def pris(motif, t, n=0):
    m = re.search(motif, t, re.S); assert m, motif; return m.group(n)

def img(f, alt, w, h, plus='loading="lazy" decoding="async"'):
    return f'<img src="img/{f}.webp" alt="{alt}" width="{w}" height="{h}" {plus}>'

def fin(h, p):
    return f'''<div class="fin"><div class="wrap"><div><h2>{h}</h2><p>{p}</p></div>
  <div class="act"><a class="btn" href="soumission.html">Demander une soumission</a><a class="nw" href="tel:+14507539426">{T}</a></div></div></div>
</main>'''

SALLE = img('photo-bb01d62047', "Salle mécanique d'un bâtiment commercial avec conduits de ventilation", 900, 1200)

def accueil(t):
    hero = pris(r'<img src="img/photo-30919bf4c7[^>]*>', t)
    devis = pris(r'<form class="devis reveal".*?</form>', t).replace(' reveal"', '"', 1)
    adresse = pris(r'<div class="carte-adresse reveal">.*?</dl>.*?</a>\s*</div>', t).replace('<h3>Notre bureau à Joliette</h3>', '').replace(' reveal"', '"', 1)
    faq = pris(r'(<details>.*</details>)', t, 1)
    def carte(u, h, p, im, c=''):
        return f'<a href="{u}"><span class="im{c}">{im}</span><h3>{h}</h3><p>{p}</p><span class="va">Voir {F}</span></a>'
    cartes = ''.join([
        carte('thermopompes-murales.html', 'Thermopompe murale', "Elle climatise l'été, chauffe le reste de l'année et n'a pas besoin de conduits.", img('photo-10590d1a81', 'Thermopompe murale Daikin, unités intérieure et extérieure', 587, 543), ' prod'),
        carte('thermopompes-centrales.html', 'Thermopompe centrale', 'Pour une maison qui a déjà des conduits.', img('photo-62407fa06a', "Thermopompe centrale installée à l'extérieur d'une maison", 1000, 668)),
        carte('chauffage.html', 'Chauffage', "Fournaises, géothermie, planchers radiants et chauffage d'appoint.", img('photo-28ee1dbd68', "Femme se réchauffant près d'un chauffage électrique d'appoint", 1000, 667)),
        carte('entretien-nettoyage-thermopompe-climatiseur-joliette.html', 'Entretien et réparation', 'Nettoyage, entretien périodique et dépannage, toutes les marques.', img('photo-3c2b884ea4', 'Technicien avec ses manomètres de réfrigération', 1400, 934)),
    ])
    return f'''<main>
<div class="hero"><div class="wrap">
  <div>
    <h1>Thermopompes et climatisation à Joliette</h1>
    <p class="lead">Nous installons des thermopompes murales et centrales partout dans Lanaudière. Nous nous occupons aussi de l'entretien, de la réparation, du chauffage et de la ventilation.</p>
    <div class="cta"><a class="btn btn-m" href="soumission.html">Demander une soumission</a><a class="va" href="demande-service.html">Demander un service {F}</a></div>
    <p class="fine">Urgence, 24 heures sur 24 : {TEL}</p>
  </div>
  {courbe(hero, '30% 50%')}
</div></div>

<div class="dep"><div class="wrap">{devis}</div></div>

<section><div class="wrap"><div class="rep">
  <div><b>1983</b><span>Bédard est à Joliette depuis plus de 40 ans.</span></div>
  <div><b>65+</b><span>Ce sont nos employés qui vont chez vous.</span></div>
  <div><b>4,7 sur 5</b><span>Notre note sur Google, avec plus de 200 avis. <a href="avis.html">Lire les avis</a></span></div>
</div></div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="entete"><h2>Pour votre maison</h2><p class="tx">Un conseiller regarde votre maison et vous propose le système qui lui convient.</p></div>
  <div class="quatre">{cartes}</div>
  <div class="suite">{rangs([
    ('qualite-de-l-air.html', "Ventilation et qualité de l'air", "Échangeurs d'air, humidificateurs et purificateurs"),
    ('choisir.html', 'Murale, multizone ou centrale?', 'Comment choisir selon votre maison'),
    ('residentiel.html', 'Tout le résidentiel', 'Tous nos systèmes et nos services pour la maison'),
  ])}</div>
</div></section>

<section class="pale"><div class="wrap duo">
  <div class="ph">{img('photo-5ac378b952', 'Chambre froide commerciale avec évaporateur au plafond', 1100, 734)}</div>
  <div><h2>Pour votre bâtiment</h2>
    <p class="tx">Nos frigoristes et nos ferblantiers travaillent dans les commerces, les industries et les institutions.</p>
    <ul class="liste">
      <li><a class="va" href="ventilation-commerciale-joliette.html">Ventilation commerciale {F}</a></li>
      <li><a class="va" href="refrigeration-commerciale-joliette.html">Réfrigération commerciale {F}</a></li>
      <li><a class="va" href="controle-epuree.html">Contrôle de bâtiment {F}</a></li>
    </ul>
    <a class="btn btn-m" href="commercial.html">Voir le commercial</a></div>
</div></section>

<section><div class="wrap">
  <h2>Comment nous travaillons</h2>
  <div class="trois">
    <div><h3>Avant</h3><p>Un conseiller évalue votre maison et vous remet une soumission. Vous parlez à la même personne du début à la fin.</p></div>
    <div><h3>Pendant</h3><p>Nos installateurs arrivent à la date prévue, travaillent proprement et ramassent avant de partir.</p></div>
    <div><h3>Après</h3><p>Nous entretenons votre appareil. En cas de panne, le service d'urgence répond jour et nuit.</p></div>
  </div>
</div></section>

<section class="pale cit"><div class="wrap">
  <blockquote>« … Si quelqu'un me pose la question où acheter une thermopompe… c'est vous que je recommanderai. »</blockquote><cite>Mat L., sur Google</cite>
  <div class="deux">
    <div><p>« Service très courtois et efficace. À partir du premier appel pour soumission jusqu'à la fin de l'installation. »</p><cite>Martin Loyer, sur Google</cite></div>
    <div><p>« J'ai fait installer deux climatiseurs muraux. Travail très propre. Respect des dates d'échéance. Personnel très courtois et professionnel. Excellente compagnie! »</p><cite>K. Gianna, sur Google</cite></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="entete"><h2>Avant d'acheter</h2><p class="tx">Des prix et des conseils pour vous aider à décider. <a href="blogue.html">Tous les articles</a></p></div>
  {rangs([
    ('prix-climatiseur-mural.html', "Combien coûte un climatiseur mural?", 'Les prix selon la puissance et ce qui les fait varier'),
    ('guide-remplacer-thermopompe.html', "Remplacer une thermopompe\u00a0: à quel prix?", "Et comment savoir s'il est temps de la changer"),
    ('guide-humidificateur.html', 'Quel humidificateur choisir?', 'Central ou portatif, selon la maison'),
  ])}
</div></section>
<div class="wrap marq"><p>Les marques que nous installons</p><ul>{''.join(f'<li><img src="img/marques/{f}" alt="{n}" width="{w}" height="{h}" style="height:{r}rem" loading="lazy" decoding="async"></li>' for f, n, w, h, r in MARQUES)}</ul></div>

<section class="pale" id="faq"><div class="wrap zone-faq">
  <div><h2>Où nous allons</h2>
    <p class="tx">De Terrebonne à Saint-Michel-des-Saints, en passant par Repentigny, Joliette et Rawdon. Nous allons aussi dans l'est de Montréal et dans certains secteurs de la Mauricie et des Laurentides. <a href="contact-climatisation-joliette.html">Voir les secteurs desservis</a></p>
    <h3 class="ou">Notre bureau</h3>{adresse}</div>
  <div><h2>Questions fréquentes</h2>{faq}</div>
</div></section>

<section><div class="wrap entete" style="margin-bottom:0;align-items:center"><div><h2 style="margin-bottom:.8rem">Travailler chez Bédard</h2><p class="tx">Nous cherchons des frigoristes, des ferblantiers et des magasiniers.</p></div><div><a class="va" href="carrieres.html">Voir les postes {F}</a></div></div></section>

{fin('Un projet ou une question?', "Écrivez-nous ou appelez-nous. Quelqu'un de chez Bédard va vous répondre.")}'''

CSS += """<style>
/* accueil révisé */
.rv main section{padding:5.6rem 0}.rv .hero{margin-bottom:0}
.rv .dep{position:relative;z-index:2;margin-top:-3.4rem}.rv .dep .devis{background:#fff;box-shadow:0 1.2rem 3rem rgba(0,54,80,.13)}
.etoiles{display:block;width:8.6rem;height:auto}
.rv .note-avis{display:grid;grid-template-columns:auto 1fr;gap:5.5rem;align-items:center}
.rv .note-avis .n{font-weight:350;font-size:clamp(4rem,6.6vw,6rem);line-height:1;letter-spacing:-.045em;color:var(--bleu);margin:.9rem 0 .8rem}.rv .note-avis .n small{font-size:.34em;letter-spacing:-.02em;margin-left:.3em}
.rv .note-avis p{color:var(--doux)}.rv .note-avis .va{margin-top:1.1rem}
.rv .note-avis blockquote{font-weight:350;font-size:clamp(1.6rem,2.7vw,2.45rem);line-height:1.32;letter-spacing:-.022em;color:var(--marine)}
.rv .faits{list-style:none;display:flex;gap:.7rem 2.6rem;flex-wrap:wrap;margin-top:2.2rem;padding-top:1.5rem;border-top:1px solid var(--trait);color:var(--doux)}.rv .faits b{color:var(--marine);font-weight:500}
.rv .paire{display:grid;grid-template-columns:1fr 1fr;gap:1.6rem}
.rv .paire a{display:grid;grid-template-columns:1fr 1.05fr;gap:1.5rem;align-items:center;background:var(--pale);border-radius:1.4rem;padding:2.4rem 2.2rem 2.4rem 2.6rem;min-height:21rem;text-decoration:none;transition:background .25s}.rv .paire a:hover{background:#d5ecf2}
.rv .paire h3{font-size:1.75rem;font-weight:450;letter-spacing:-.022em;margin-bottom:.8rem}.rv .paire p{color:var(--doux);margin-bottom:1.4rem}.rv .paire img{width:100%;height:16rem;object-fit:contain;mix-blend-mode:multiply}
.rv .autres{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:0 2.2rem;margin-top:2.6rem}.rv .autres a{display:block;height:100%;border-top:1px solid var(--trait);padding:1.3rem 0 0;text-decoration:none}
.rv .autres b{display:flex;justify-content:space-between;gap:1rem;font-weight:500;font-size:1.1rem;color:var(--marine);margin-bottom:.35rem}.rv .autres .ico{color:var(--bleu);width:1.1rem;height:1.1rem;flex:none;margin-top:.25rem}.rv .autres span{color:var(--doux);font-size:.98rem}.rv .autres a:hover b{color:var(--bleu)}
.rv .marq{padding:3.6rem 0 0}.rv .marq p{margin-bottom:1.6rem}
/* la même courbe, de l'autre côté : c'est la forme exacte d'un morceau du symbole */
.rv .bat{padding:0 0 5.6rem;overflow:hidden}.rv .bat .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:5rem;align-items:center}
.rv .bat .courbe{height:33rem;margin:0 0 0 calc(-1*max(var(--gut),(100vw - var(--max))/2))}
.rv .bat .cadre{inset:0 3.2rem 3.2rem 0;border-radius:0 0 18rem 0}.rv .bat .courbe::before{inset:0;border-radius:0 0 21.2rem 0}.rv .bat .courbe::after{inset:0 1.6rem 1.6rem 0;border-radius:0 0 19.6rem 0}.rv .bat .courbe img{animation:none}
.rv .bat h2{margin-bottom:1.2rem}
.rv .etapes{display:grid;grid-template-columns:.9fr 2.6fr;gap:3.5rem}.rv .etapes .trois{margin-top:.5rem;gap:2.2rem}.rv .etapes h2{max-width:7em}
.rv .acheter{display:grid;grid-template-columns:.85fr 1.15fr;gap:5rem}.rv .acheter h2{margin-bottom:1rem}.rv .acheter .liste{margin-top:1.8rem}.rv .acheter .liste li{border-color:#c2dde4}.rv .acheter .va{color:var(--marine)}.rv .acheter .titre-faq{font-size:1.3rem;font-weight:500;letter-spacing:-.012em;margin:.5rem 0 1.4rem}
.rv .colonnes{display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:4rem}.rv .colonnes h2{font-size:1.55rem;margin-bottom:1rem}.rv .colonnes .tx{font-size:1rem}.rv .colonnes .va{margin-top:1.2rem}
.rv .colonnes .carte-adresse{border:0;padding:0;border-radius:0;background:none}
@media(max-width:1000px){
.rv main section{padding:4rem 0}.rv .dep{margin-top:-1.2rem}
.rv .note-avis,.rv .paire,.rv .bat .wrap,.rv .etapes,.rv .acheter,.rv .colonnes{grid-template-columns:1fr;gap:2.4rem}.rv .paire{gap:1.2rem}.rv .etapes{gap:1.8rem}.rv .etapes h2{max-width:none}.rv .acheter{gap:3rem}
.rv .autres{grid-template-columns:1fr 1fr;gap:1.8rem 1.6rem}.rv .bat{padding:0 0 4rem}.rv .bat .courbe{height:21rem;margin-right:var(--gut)}.rv .bat .cadre{inset:0 2rem 2rem 0;border-radius:0 0 10rem 0}.rv .bat .courbe::before{border-radius:0 0 12rem 0}.rv .bat .courbe::after{inset:0 1rem 1rem 0;border-radius:0 0 11rem 0}.rv .marq{padding:3rem 0 0}
}
@media(max-width:620px){.rv .paire a{grid-template-columns:1fr .8fr;padding:1.7rem 1.4rem;min-height:0;gap:.8rem}.rv .paire h3{font-size:1.4rem}.rv .paire p{font-size:.98rem;margin-bottom:1rem}.rv .paire img{height:10rem}.rv .faits{flex-direction:column}.rv .etapes .trois{grid-template-columns:1fr;gap:1.6rem}}
</style>"""
def etoiles(note):
    e = 'M10 1.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8L10 14.9l-5.2 2.7 1-5.8L1.6 7.7l5.8-.8z'
    dessin = ''.join(f'<path transform="translate({22*i} 0)" d="{e}"/>' for i in range(5))
    plein = 22 * int(note) + 1.6 + 16.8 * (note - int(note))
    return f'<svg class="etoiles" viewBox="0 0 108 19" role="img" aria-label="{str(note).replace(".", ",")} étoiles sur 5"><clipPath id="note"><rect width="{plein:.1f}" height="19"/></clipPath><g fill="#c9d9df">{dessin}</g><g fill="#0974a1" clip-path="url(#note)">{dessin}</g></svg>'

def revisee(t):
    """Accueil révisé : même contenu essentiel en huit blocs plutôt que douze."""
    v = accueil(t)
    hero, devis, adresse, faq = pris(r'<div class="hero">.*?(?=\n\n<div class="dep">)', v), pris(r'<form class="devis".*?</form>', v), pris(r'<div class="carte-adresse">.*?</a>\s*</div>', v), pris(r'<details>.*</details>', v)
    marques, bas = pris(r'<div class="wrap marq">.*?</ul></div>', v).replace('wrap marq', 'marq', 1), pris(r'<div class="fin">.*', v)
    hero = re.sub(r'<p class="lead">.*?</p>', "<p class=\"lead\">Nous installons, entretenons et réparons des thermopompes partout dans Lanaudière. Nous nous occupons aussi du chauffage et de la ventilation.</p>", hero, flags=re.S)
    def grande(u, h, p, im): return f'<a href="{u}"><span><h3>{h}</h3><p>{p}</p><span class="va">Voir {F}</span></span>{im}</a>'
    def autre(u, h, p): return f'<li><a href="{u}"><b>{h}{F}</b><span>{p}</span></a></li>'
    return f'''<main>
{hero}

<div class="dep"><div class="wrap">{devis}</div></div>

<section><div class="wrap note-avis">
  <div>{etoiles(4.7)}<div class="n">4,7<small>sur 5</small></div><p>Plus de 200 avis sur Google</p><a class="va" href="avis.html">Lire les avis {F}</a></div>
  <div><blockquote>« … Si quelqu'un me pose la question où acheter une thermopompe… c'est vous que je recommanderai. »</blockquote><cite>Mat L., sur Google</cite>
    <ul class="faits"><li><b>Depuis 1983</b> à Joliette</li><li><b>Plus de 65 employés</b></li><li><b>Urgence</b> jour et nuit</li></ul></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="entete"><h2>Pour votre maison</h2><p class="tx">Un conseiller regarde votre maison et vous propose le système qui lui convient. <a href="choisir.html">Murale ou centrale?</a></p></div>
  <div class="paire">{grande('thermopompes-murales.html', 'Thermopompe murale', "Elle climatise l'été, chauffe le reste de l'année et n'a pas besoin de conduits.", img('photo-10590d1a81', 'Thermopompe murale Daikin, unités intérieure et extérieure', 587, 543))}{grande('thermopompes-centrales.html', 'Thermopompe centrale', 'Pour une maison qui a déjà des conduits. Elle chauffe et climatise toutes les pièces.', img('photo-3875d2ec4e', 'Unité extérieure de thermopompe centrale Daikin Fit', 561, 640))}</div>
  <ul class="autres">{autre('chauffage.html', 'Chauffage', "Fournaises, géothermie, planchers radiants")}{autre('qualite-de-l-air.html', "Qualité de l'air", "Échangeurs d'air, humidificateurs, purificateurs")}{autre('entretien-nettoyage-thermopompe-climatiseur-joliette.html', 'Entretien', 'Nettoyage et entretien périodique')}{autre('reparation-thermopompe-climatiseur-joliette.html', 'Réparation', 'Toutes les marques')}</ul>
  {marques}
</div></section>

<section class="bat"><div class="wrap">
  {courbe(SALLE, '50% 40%')}
  <div><h2>Pour votre bâtiment</h2>
    <p class="tx">Nos frigoristes et nos ferblantiers travaillent dans les commerces, les industries et les institutions.</p>
    <ul class="liste">
      <li><a class="va" href="ventilation-commerciale-joliette.html">Ventilation commerciale {F}</a></li>
      <li><a class="va" href="refrigeration-commerciale-joliette.html">Réfrigération commerciale {F}</a></li>
      <li><a class="va" href="controle-epuree.html">Contrôle de bâtiment {F}</a></li>
    </ul>
    <a class="btn btn-m" href="commercial.html">Voir le commercial</a></div>
</div></section>

<section style="padding-top:0"><div class="wrap etapes">
  <h2>Comment nous travaillons</h2>
  {pris(r'<div class="trois">.*?</div>\s*</div>', v)}
</div></section>

<section class="pale" id="faq"><div class="wrap acheter">
  <div><h2>Avant d'acheter</h2><p class="tx">Des prix et des conseils pour vous aider à décider.</p>
    <ul class="liste">
      <li><a class="va" href="prix-climatiseur-mural.html">Combien coûte un climatiseur mural? {F}</a></li>
      <li><a class="va" href="guide-remplacer-thermopompe.html">Remplacer une thermopompe\u00a0: à quel prix? {F}</a></li>
      <li><a class="va" href="guide-humidificateur.html">Quel humidificateur choisir? {F}</a></li>
      <li><a class="va" href="blogue.html">Tous les articles {F}</a></li>
    </ul></div>
  <div><h3 class="titre-faq">Questions fréquentes</h3>{faq}</div>
</div></section>

<section><div class="wrap colonnes">
  <div><h2>Où nous allons</h2><p class="tx">De Terrebonne à Saint-Michel-des-Saints, en passant par Repentigny, Joliette et Rawdon. Nous allons aussi dans l'est de Montréal et dans certains secteurs de la Mauricie et des Laurentides.</p><a class="va" href="contact-climatisation-joliette.html">Voir les secteurs {F}</a></div>
  <div><h2>Notre bureau</h2>{adresse}</div>
  <div><h2>Travailler chez Bédard</h2><p class="tx">Nous cherchons des frigoristes, des ferblantiers et des magasiniers.</p><a class="va" href="carrieres.html">Voir les postes {F}</a></div>
</div></section>

{bas}'''

def controle(t):
    depart = pris(r'<form class="devis-carte.*?</form>', t).replace(' reveal d2"', '"', 1)
    depart = re.sub(r'(<h2>.*?</h2><p class="sous">.*?</p>)', r'<div>\1</div>', depart, count=1, flags=re.S)
    fig = pris(r'<figure class="reveal d1">.*?</figure>', t).replace(' class="reveal d1"', '', 1)
    faq = pris(r'(<details.*</details>)', t, 1)
    return f'''<main>
<div class="hero"><div class="wrap">
  <div>
    <nav class="fil" aria-label="Fil d'Ariane"><a href="accueil.html">Accueil</a><span>›</span><a href="commercial.html">Commercial</a><span>›</span><b>Contrôle de bâtiment</b></nav>
    <h1>Contrôle de bâtiment à Joliette</h1>
    <p class="lead">Voyez l'état de vos équipements et changez la température sans être sur place. En cas de problème, nous pouvons regarder à distance avant d'envoyer quelqu'un.</p>
    <div class="cta"><a class="btn btn-m" href="soumission.html">Demander une soumission</a><a class="va" href="#faq">Questions fréquentes {F}</a></div>
    <p class="fine">Urgence, 24 heures sur 24 : {TEL}</p>
  </div>
  {courbe(SALLE.replace('loading="lazy"', 'fetchpriority="high"'), '50% 40%')}
</div></div>

<div class="dep"><div class="wrap">{depart}</div></div>

<section><div class="wrap duo">
  <div>
    <h2>Savoir ce qui se passe, sans faire le tour du bâtiment</h2>
    <p class="tx">Il fait trop chaud à l'étage, trop froid dans l'entrepôt, ou un appareil arrête la fin de semaine. Sans contrôle centralisé, vous l'apprenez souvent quand quelqu'un se plaint.</p>
    <p class="tx">Avec un contrôle de bâtiment, vous voyez les zones et les appareils au même endroit. Vous changez une température, vous réglez un horaire, et vous savez où est le problème.</p>
  </div>
  {fig}
</div></section>

<section class="pale"><div class="wrap deux">
  <div><h2>À distance</h2>
    <ul class="liste">
      <li><b>État des équipements</b>Ce qui marche, ce qui est arrêté et ce qu'il faut vérifier.</li>
      <li><b>Température</b>Par local ou par zone, avec des horaires selon l'occupation.</li>
      <li><b>Diagnostic et réparation</b>La cause est cherchée à distance. Un réglage ou une commande peut se corriger tout de suite.</li>
    </ul></div>
  <div><h2>Sur place</h2>
    <ul class="liste">
      <li><b>Nouveau système</b>Ventilation, climatisation, chauffage et unités de toit raccordés ensemble.</li>
      <li><b>Mise à niveau</b>Nous vérifions ce qui peut être gardé dans votre système actuel.</li>
      <li><b>Entretien et service</b>Sondes, commandes et appareils. Une pièce brisée demande une visite.</li>
    </ul></div>
</div></section>

<section><div class="wrap">
  <h2>Quand une zone n'est pas confortable</h2>
  <div class="trois">
    <div><h3>Vous nous appelez</h3><p>Vous décrivez la zone et le problème. Le numéro est le même jour et nuit.</p></div>
    <div><h3>Nous regardons à distance</h3><p>État des équipements, températures, horaires et réglages.</p></div>
    <div><h3>Nous corrigeons</h3><p>À distance si c'est un réglage. Sinon, un technicien se déplace en sachant déjà quoi vérifier.</p></div>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap deux">
  <h2>Pour quels bâtiments?</h2>
  <div>
    <p class="tx">Les commerces, les bureaux, les industries et les institutions qui ont plusieurs zones, plusieurs appareils ou des heures d'occupation variables. C'est utile aussi quand vous gérez plus d'un bâtiment.</p>
    <p class="tx">Pour un petit local avec un seul appareil, un bon thermostat suffit souvent.</p>
  </div>
</div></section>

<section class="pale"><div class="wrap deux">
  <div><h2>Déroulement</h2>
    <ul class="liste">
      <li><b>Visite du bâtiment</b>Zones, équipements et contrôles en place.</li>
      <li><b>Soumission détaillée</b>Ce qui sera raccordé et ce qui est inclus.</li>
      <li><b>Installation</b>Selon vos heures d'activité.</li>
      <li><b>Réglages et formation</b>Nous vous montrons comment vous en servir.</li>
    </ul></div>
  <div><h2>Prix</h2>
    <p class="tx">Un petit commerce et un bâtiment de plusieurs étages n'ont pas les mêmes besoins. Le prix dépend surtout :</p>
    <ul class="liste"><li>du nombre de zones</li><li>des appareils à raccorder et de leur âge</li><li>des contrôles déjà en place</li><li>de l'accès pour passer le câblage</li></ul>
    <a class="btn btn-m" href="soumission.html">Demander une soumission</a></div>
</div></section>

<section id="faq"><div class="wrap faq-zone">
  <div><h2>Questions fréquentes</h2><p class="tx">Il vous en reste une? Appelez au {TEL}.</p></div>
  <div>{faq}</div>
</div></section>

<section style="padding-top:0"><div class="wrap"><h2 style="margin-bottom:2rem">Aussi en commercial</h2>{rangs([
    ('ventilation-commerciale-joliette.html', 'Ventilation commerciale', 'Conception, installation et nettoyage'),
    ('refrigeration-commerciale-joliette.html', 'Réfrigération commerciale', 'Installation, service et entretien'),
    ('contrats.html', 'Entretien préventif', 'Des visites planifiées pour vos équipements'),
  ])}</div></section>

{fin('Parlez-nous de votre bâtiment', 'Une visite permet de voir vos zones, vos équipements et vos besoins.')}'''

def creer(site):
    assert len(list(LOGOS.glob('*.*'))) == len(MARQUES), 'lancer logos_marques.py'
    shutil.copytree(LOGOS, site / 'img/marques')
    for (a, n), f in zip(PAIRES.items(), (accueil, controle)):
        t = (site / f'{a}.html').read_text(encoding='utf-8')
        m = re.search(r'<main>.*</main>', t, re.S); assert m, a
        t = t[:m.start()] + f(m.group(0)) + t[m.end():]
        for x, y in ((r'</head>', CSS + '</head>'), ('<body>', '<body class="ep">'), ('<header class="site" id="entete">', '<header class="site solid" id="entete">'), ("toggle('solid',y>40)", "add('solid');h.classList.toggle('defile',y>20)"), ("Math.max(0,Math.min(1,y/90)).toFixed(3)", "1")):
            assert t.count(x) == 1, (x, t.count(x)); t = t.replace(x, y)
        assert t.count('RBQ 2163-6048-78.</p>') == 1; t = t.replace('RBQ 2163-6048-78.</p>', '<span style="white-space:nowrap">RBQ 2163-6048-78.</span></p>')
        for x, y in PAIRES.items(): t = t.replace(f'href="{x}.html"', f'href="{y}.html"')
        if a != 'accueil': t = t.replace('href="accueil-epuree.html"', 'href="accueil-revisee.html"')
        (site / f'{n}.html').write_text(t, encoding='utf-8')
        if a == 'accueil':
            u = re.sub(r'<main>.*</main>', lambda _: revisee(m.group(0)), t, flags=re.S).replace('<body class="ep">', '<body class="ep rv">').replace('href="accueil-epuree.html"', 'href="accueil-revisee.html"')
            (site / 'accueil-revisee.html').write_text(u, encoding='utf-8')
