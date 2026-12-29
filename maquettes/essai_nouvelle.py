"""Essai : version « nouvelle » de l'accueil et du contrôle de bâtiment, à comparer dans l'aperçu avec l'actuelle.
Appelé par apercu.py. Ne touche ni aux pages du site ni au thème WordPress."""
import re
T = '450-753-9426'
F = '<svg class="ico fl" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
TEL = f'<a class="nw" href="tel:+14507539426">{T}</a>'
PAIRES = {'accueil': 'accueil-nouvelle', 'controle-de-batiment-joliette': 'controle-nouvelle'}

CSS = '''<style>
.nv section{padding:6.5rem 0}
.nv h2{max-width:17em;font-size:clamp(2.1rem,3.6vw,3.2rem)}
.nv .tx{font-size:1.12rem;color:var(--doux);max-width:36em}
.nv .tx+.tx{margin-top:1rem}
.nv .lien{border-bottom:2px solid var(--ciel);padding-bottom:.15rem}
.nv .fait-ligne{margin-top:2.2rem;color:#d6e6ea;font-size:1rem;max-width:34em}.nv .fait-ligne a{color:#fff;font-weight:700;text-decoration:none}
/* accueil : la photo va jusqu'au bord de l'écran */
.nv-acc .hero{padding:0;background:#003650}.nv-acc .hero::before,.nv-acc .hero::after{display:none}
.nv-acc .hero .wrap{display:block}
.nv-acc .hero .texte{width:47%;padding:clamp(9rem,19vh,13rem) 0 clamp(8.5rem,17vh,12rem)}
.nv-acc .hero .bord{position:absolute;inset:0;z-index:1}
.nv-acc .hero .bord::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,30,50,.86) 0,rgba(0,30,50,.5) 6rem,rgba(0,30,50,0) 11rem),linear-gradient(90deg,#003650 0,#003650 27%,rgba(0,54,80,.9) 40%,rgba(0,54,80,0) 68%)}
.nv form h2{font-size:1.55rem}
.nv-prix{background:#f3f8f9}
.nv-acc .hero .bord img{width:74%;margin-left:26%;height:100%;object-fit:cover;object-position:50% 30%;transform:scaleX(-1)}
.nv-acc .devis{border-radius:1rem}
.nv-intro .wrap{display:grid;grid-template-columns:1.5fr 1fr;gap:5rem;align-items:end}
.nv-intro .grand{font-family:var(--font-titre);font-weight:800;color:var(--marine);font-size:clamp(1.9rem,3.2vw,2.9rem);line-height:1.12;letter-spacing:-.02em;font-stretch:88%}
.nv-serv .wrap{display:grid;grid-template-columns:.95fr 1.05fr;gap:4.5rem;align-items:stretch}
.nv-serv .tuile{min-height:34rem;border-radius:1rem;padding:2.6rem}.nv-serv .tuile h2{color:#fff;margin-bottom:.9rem}.nv-serv .tuile p{font-size:1.1rem}
.nv-rang{list-style:none}
.nv-rang a{display:grid;grid-template-columns:1fr auto;gap:.2rem 1.5rem;align-items:center;padding:1.35rem 0;border-bottom:1px solid #d5dfe2;text-decoration:none}
.nv-rang li:first-child a{padding-top:0}
.nv-rang b{font-family:var(--font-titre);font-weight:800;font-size:1.5rem;color:var(--marine);letter-spacing:-.015em;font-stretch:88%;line-height:1.15}
.nv-rang span{color:var(--doux);grid-column:1}.nv-rang .ico{grid-area:1/2/3/3;color:var(--bleu)}
.nv-rang a:hover b{color:var(--bleu)}.nv-rang .urg b{color:var(--rouille)}
.nv-com{position:relative;color:#fff;background:var(--marine);overflow:hidden}
.nv-com .ph{position:absolute;inset:0 55% 0 0}.nv-com .ph img{width:100%;height:100%;object-fit:cover}
.nv-com .wrap>div{margin-left:52%}
.nv-com h2{color:#fff;margin-bottom:1.3rem}.nv-com p{color:#d6e6ea;font-size:1.12rem;max-width:33em}
.nv-com ul{list-style:none;margin:2rem 0 2.2rem}.nv-com li a{display:inline-block;padding:.45rem 0;font-weight:700;font-size:1.2rem;color:#fff;text-decoration:underline;text-decoration-color:var(--cyan);text-decoration-thickness:2px;text-underline-offset:.35em}
.nv-chez .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:5rem;align-items:center}
.nv-chez h2{margin-bottom:1.8rem}.nv-chez img{border-radius:1rem;width:100%;height:36rem;object-fit:cover}
.nv-chez .tx b{color:var(--marine)}
.nv-avis blockquote{font-family:var(--font-titre);font-weight:800;color:var(--marine);font-size:clamp(1.8rem,3.1vw,2.8rem);line-height:1.15;letter-spacing:-.02em;font-stretch:88%;max-width:24em}
.nv-avis cite{display:block;font-style:normal;font-weight:600;margin-top:1rem;color:var(--texte)}
.nv-avis .deux{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4rem;margin-top:3.5rem;padding-top:2.4rem;border-top:1px solid #c9c8b8;align-items:start}
.nv-avis .deux p{font-size:1.05rem}.nv-avis .note{font-size:1.05rem}.nv-avis .note b{display:block;font-family:var(--font-titre);font-size:2rem;color:var(--marine);line-height:1.1;margin-bottom:.4rem}.nv-avis .note .lien{margin-top:.9rem}
.nv-marq{padding:2.2rem 0;border-bottom:1px solid #e1e8ea;color:var(--doux);font-size:1.1rem}.nv-marq b{color:var(--marine)}
.nv-blog .wrap{display:grid;grid-template-columns:.8fr 1.2fr;gap:5rem}
.nv-blog h2{margin-bottom:1.2rem}
.nv-job{background:#f3f8f9}.nv-job .wrap{display:grid;grid-template-columns:1.2fr auto;gap:3rem;align-items:center}.nv-job h2{margin-bottom:1rem}
.nv-faq h2{margin-bottom:1.6rem}.nv-faq h3.ou{font-size:1.7rem;margin:2.6rem 0 1.1rem}.nv-faq .carte-adresse{margin-top:0;border-radius:1rem}
/* contrôle de bâtiment */
.nv-ctl .hero h1{max-width:9em}
.nv-ctl .ctl h2,.nv-ctl .paire h2,.nv-ctl .bat h2{margin-bottom:1.3rem}
.nv-ctl .ctl-ecran{border-radius:1rem}
.nv-ctl .paire{display:grid;grid-template-columns:1fr 1fr;gap:5rem}
.nv-ctl .paire ul{list-style:none;margin-top:1.8rem}.nv-ctl .paire ul li{padding:1.1rem 0;border-top:1px solid #cfcebf;color:var(--doux)}.nv-ctl .paire ul li b{color:var(--marine);display:block;font-size:1.1rem}
.nv-ctl .bat{display:grid;grid-template-columns:.9fr 1.1fr;gap:5rem}
.nv-ctl .sombre .wrap{display:block}.nv-ctl .sombre h2{color:#fff;margin-bottom:1.4rem;max-width:18em}.nv-ctl .sombre p{color:#d6e6ea;font-size:1.25rem;line-height:1.6;max-width:44em}.nv-ctl .sombre p+p{margin-top:1.1rem}.nv-ctl .sombre p a{color:#fff;font-weight:700}
.nv-ctl ol{padding-left:1.4rem;margin-top:1.8rem;color:var(--doux)}.nv-ctl ol li{padding:.7rem 0 .7rem .6rem;font-size:1.08rem}.nv-ctl ol li::marker{color:var(--bleu);font-weight:700}.nv-ctl ol b{color:var(--marine);display:inline}
.nv-ctl .aussi-l{font-size:1.15rem;color:var(--doux);max-width:46em}.nv-ctl .aussi-l a{color:var(--bleu);font-weight:600}
@media(max-width:1000px){
.nv section{padding:4.2rem 0}
.nv-acc .hero .texte{width:auto;padding:8rem 0 2.6rem}.nv-acc .hero .bord{position:relative;inset:auto;height:20rem}.nv-acc .hero .bord img{width:100%;margin:0}.nv-acc .hero .bord::after{background:linear-gradient(180deg,#003650 0,rgba(0,54,80,0) 35%)}.nv-acc .devis-zone{margin-top:-2.5rem}
.nv-intro .wrap,.nv-serv .wrap,.nv-chez .wrap,.nv-blog .wrap,.nv-job .wrap,.nv-avis .deux,.nv-ctl .paire,.nv-ctl .bat{grid-template-columns:1fr;gap:2.4rem}
.nv-serv .tuile{min-height:27rem;padding:1.8rem}
.nv-com{padding-top:0!important}.nv-com .ph{position:relative;inset:auto;height:17rem;margin-bottom:2.6rem}.nv-com .wrap>div{margin-left:0}
.nv-chez img{height:21rem}.nv-chez .photo-c{order:2}
.nv-job .btn{justify-self:start}
}
</style>'''

def rangs(L):
    return '<ul class="nv-rang">' + ''.join(f'<li{c}><a href="{u}"><b>{t}</b><span>{d}</span>{F}</a></li>' for u, t, d, c in L) + '</ul>'

def pris(motif, t, n=0):
    m = re.search(motif, t, re.S); assert m, motif; return m.group(n)

def accueil(t):
    im = {k: pris(r'<img src="' + v + r'[^>]*>', t) for k, v in dict(hero='img/photo-30919bf4c7', com='img/photo-bb01d62047', eq='img/photo-3c2b884ea4').items()}
    devis = pris(r'<div class="devis-zone">.*?</form>\s*</div></div>', t)
    ill = pris(r'<a class="tuile t-marine t-ill[^>]*>\s*(<svg.*?</svg>)', t, 1)
    adresse = pris(r'<div class="carte-adresse reveal">.*?</dl>.*?</a>\s*</div>', t).replace('<h3>Notre bureau à Joliette</h3>', '')
    faq = pris(r'(<details>.*</details>)', t, 1)
    return f'''<main class="nv nv-acc">
<div class="hero">
  <div class="wrap"><div class="texte">
    <h1>Thermopompes et climatisation à Joliette</h1>
    <p class="lead">Nous installons des thermopompes murales et centrales partout dans Lanaudière. Nous faisons aussi l'entretien et la réparation, le chauffage et la ventilation.</p>
    <div class="cta"><a class="btn btn-b" href="soumission.html">Demander une soumission</a><a class="btn btn-l" href="demande-service.html">Demander un service</a></div>
    <p class="fait-ligne">En panne? Appelez au {TEL}, 24 heures sur 24.</p>
  </div></div>
  <div class="bord">{im['hero']}</div>
</div>
{devis}
<section class="nv-intro"><div class="wrap">
  <p class="grand">Bédard est à Joliette depuis 1983. Nous sommes plus de 65 aujourd'hui, et ce sont nos employés qui vont installer votre appareil.</p>
  <p class="tx">Vous parlez à la même personne du début à la fin du projet. <a class="lien" href="bedard.html">Voir qui nous sommes</a></p>
</div></section>

<section class="nv-serv" style="padding-top:0"><div class="wrap">
  <a class="tuile t-marine t-ill" href="thermopompes-murales.html">{ill}
    <h2 style="margin-top:auto">Thermopompe murale</h2><p>Beaucoup de gens l'appellent « climatiseur mural ». Elle climatise l'été, elle chauffe le reste de l'année, et elle n'a pas besoin de conduits.</p>
    <div class="bas" style="margin-top:0"><span>Voir les modèles et les prix</span><span class="fl-c">{F}</span></div></a>
  {rangs([
   ('thermopompes-centrales.html', 'Thermopompe centrale', 'Pour une maison qui a déjà des conduits.', ''),
   ('chauffage.html', 'Chauffage', "Fournaises, géothermie, planchers radiants et chauffage d'appoint.", ''),
   ('qualite-de-l-air.html', "Ventilation et qualité de l'air", "Échangeurs d'air, humidificateurs et purificateurs.", ''),
   ('entretien-nettoyage-thermopompe-climatiseur-joliette.html', 'Entretien et nettoyage', "Pour garder votre appareil propre et éviter les pannes.", ''),
   ('reparation-thermopompe-climatiseur-joliette.html', 'Réparation', 'Toutes les marques, jour et nuit.', ' class="urg"'),
   ('residentiel.html', 'Tout ce que nous faisons pour les maisons', 'Et comment choisir selon la vôtre.', ''),
  ])}
</div></section>

<section class="nv-com"><div class="ph">{im['com']}</div><div class="wrap"><div>
  <h2>Nous travaillons aussi dans les commerces, les usines et les écoles</h2>
  <p>Nos frigoristes et nos ferblantiers installent, réparent et entretiennent les systèmes de bâtiments de toutes tailles.</p>
  <ul><li><a href="ventilation-commerciale-joliette.html">Ventilation commerciale</a></li><li><a href="refrigeration-commerciale-joliette.html">Réfrigération commerciale</a></li><li><a href="controle-nouvelle.html">Contrôle de bâtiment</a></li></ul>
  <a class="btn btn-b" href="commercial.html">Voir le commercial</a>
</div></div></section>

<section class="nv-chez"><div class="wrap">
  <div>
    <h2>Quand nous allons chez vous</h2>
    <p class="tx"><b>Un conseiller regarde votre maison avant de vous donner un prix.</b> La grandeur, l'isolation et le chauffage déjà en place changent l'appareil qu'il vous faut.</p>
    <p class="tx"><b>Nous arrivons à la date prévue.</b> Nos installateurs travaillent proprement et ramassent avant de partir.</p>
    <p class="tx"><b>Après, vous avez encore un numéro à appeler.</b> Nous faisons l'entretien, et le service d'urgence répond la nuit et la fin de semaine.</p>
  </div>
  <div class="photo-c">{im['eq']}</div>
</div></section>

<section class="nv-avis fond-beige"><div class="wrap">
  <blockquote>« … Si quelqu'un me pose la question où acheter une thermopompe… c'est vous que je recommanderai. »</blockquote>
  <cite>Mat L., sur Google</cite>
  <div class="deux">
    <div><p>« Service très courtois et efficace. À partir du premier appel pour soumission jusqu'à la fin de l'installation. »</p><cite>Martin Loyer</cite></div>
    <div><p>« J'ai fait installer deux climatiseurs muraux. Travail très propre. Respect des dates d'échéance. Personnel très courtois et professionnel. Excellente compagnie! »</p><cite>K. Gianna</cite></div>
    <p class="note"><b>4,7 sur 5</b>C'est notre note sur Google, avec plus de 200 avis.<br><a class="lien" href="avis.html">Lire les avis</a></p>
  </div>
</div></section>

<div class="nv-marq"><div class="wrap">Nous installons surtout du <b>Mitsubishi Electric</b>, du <b>Daikin</b>, du <b>Carrier</b>, du <b>Stelpro</b> et de l'<b>Aldes</b>.</div></div>

<section class="nv-blog"><div class="wrap">
  <div><h2>Avant d'acheter</h2><p class="tx">Les questions que les gens nous posent le plus souvent, avec de vrais prix.</p><p style="margin-top:1.4rem"><a class="lien" href="blogue.html">Tous les articles</a></p></div>
  {rangs([
   ('prix-climatiseur-mural.html', 'Combien coûte un climatiseur mural?', "Les prix selon la puissance et ce qui les fait monter.", ''),
   ('guide-remplacer-thermopompe.html', 'Remplacer une thermopompe : à quel prix?', "Et comment savoir s'il est temps de la changer.", ''),
   ('guide-humidificateur.html', 'Quel humidificateur choisir?', 'Central ou portatif, selon la maison.', ''),
  ])}
</div></section>

<section class="nv-job"><div class="wrap">
  <div><h2>Nous cherchons des frigoristes et des ferblantiers</h2><p class="tx">Et des magasiniers aussi. Le bureau est à Joliette et les chantiers sont un peu partout dans Lanaudière.</p></div>
  <a class="btn btn-m" href="carrieres.html">Voir les postes</a>
</div></section>

<section class="fond-beige nv-faq" id="faq"><div class="wrap zone-faq">
  <div><h2>Où nous allons</h2>
    <p class="tx">De Terrebonne à Saint-Michel-des-Saints, en passant par Repentigny, Joliette et Rawdon. Nous allons aussi dans l'est de Montréal et dans certains secteurs de la Mauricie et des Laurentides.</p>
    <p style="margin-top:1.2rem"><a class="lien" href="contact-climatisation-joliette.html">Voir les secteurs desservis</a></p>
    <h3 class="ou">Notre bureau</h3>{adresse}</div>
  <div><h2>Questions fréquentes</h2>{faq}</div>
</div></section>

<div class="final"><div class="wrap">
  <h2 style="margin-inline:auto">Vous avez un projet ou une question?</h2>
  <p>Écrivez-nous ou appelez-nous. Quelqu'un de chez Bédard va vous répondre.</p>
  <div class="cta"><a class="btn btn-b" href="soumission.html">Demander une soumission</a></div>
  <a class="grosphone" href="tel:+14507539426"><span class="nw">{T}</span></a>
</div></div>
</main>'''

def controle(t):
    depart = pris(r'<h1.*?<div class="cta.*?</div>\s*</div>\s*(.*?)\n  </div>\n</div>', t, 1)
    fig = pris(r'<figure class="reveal d1">.*?</figure>', t)
    faq = pris(r'(<details.*</details>)', t, 1)
    return f'''<main class="nv nv-ctl">
<div class="hero hero-service hero-comm hero-controle"><div class="bg"></div><div class="wrap">
  <div>
    <nav class="fil" aria-label="Fil d'Ariane"><a href="accueil.html">Accueil</a><span>›</span><a href="commercial.html">Commercial</a><span>›</span><b>Contrôle de bâtiment</b></nav>
    <h1>Contrôle de bâtiment à Joliette</h1>
    <p class="lead">Voyez l'état de vos équipements et changez la température sans être sur place. Si quelque chose accroche, nous pouvons regarder à distance avant d'envoyer quelqu'un.</p>
    <div class="cta"><a class="btn btn-b" href="soumission.html">Demander une soumission</a></div>
    <p class="fait-ligne">Urgence, 24 heures sur 24 : {TEL}</p>
  </div>
  {depart}
</div></div>

<section><div class="wrap ctl">
  <div>
    <h2>Savoir ce qui se passe sans faire le tour du bâtiment</h2>
    <p>Il fait trop chaud à l'étage, trop froid dans l'entrepôt, ou un appareil arrête la fin de semaine. D'habitude, vous l'apprenez quand quelqu'un se plaint.</p>
    <p>Avec un contrôle de bâtiment, vous voyez les zones et les appareils au même endroit. Vous changez une température, vous réglez un horaire, et vous savez où est le problème.</p>
  </div>
  {fig}
</div></section>

<section class="fond-beige"><div class="wrap paire">
  <div>
    <h2>Ce qui se fait à distance</h2>
    <p class="tx">De votre côté comme du nôtre.</p>
    <ul>
      <li><b>Voir l'état des équipements</b>Ce qui marche, ce qui est arrêté et ce qu'il faut vérifier.</li>
      <li><b>Changer la température</b>Par local ou par zone, avec des horaires selon l'occupation.</li>
      <li><b>Trouver la cause d'un problème</b>Et le corriger tout de suite quand c'est un réglage ou une commande.</li>
    </ul>
  </div>
  <div>
    <h2>Ce que nous faisons sur place</h2>
    <p class="tx">Avec nos frigoristes et nos ferblantiers.</p>
    <ul>
      <li><b>Installer un système neuf</b>Ventilation, climatisation, chauffage et unités de toit raccordés ensemble.</li>
      <li><b>Moderniser celui que vous avez</b>Souvent, on peut garder une partie des équipements en place.</li>
      <li><b>Entretenir et réparer</b>Sondes, commandes et appareils. Une pièce brisée demande toujours une visite.</li>
    </ul>
  </div>
</div></section>

<section class="sombre"><div class="wrap">
  <h2>Quand il fait trop chaud au bureau un lundi matin</h2>
  <p>Vous nous appelez et vous nous dites dans quelle zone. Nous regardons l'état des équipements, les températures et les réglages à distance.</p>
  <p>Si c'est un horaire ou une consigne, nous le corrigeons à distance. Si c'est une pièce, le technicien part en sachant déjà quoi vérifier. Le numéro est le {TEL}, jour et nuit.</p>
</div></section>

<section><div class="wrap bat">
  <h2>Est-ce que ça vaut la peine pour votre bâtiment?</h2>
  <div>
    <p class="tx">Oui, si vous avez plusieurs zones, plusieurs appareils ou des heures d'occupation qui changent. C'est le cas de beaucoup de commerces, de bureaux, d'usines, d'entrepôts et d'écoles. C'est utile aussi quand vous gérez plusieurs bâtiments.</p>
    <p class="tx">Pour un petit local avec un seul appareil, un bon thermostat suffit souvent. Nous allons vous le dire.</p>
  </div>
</div></section>

<section class="nv-prix"><div class="wrap paire">
  <div>
    <h2>Comment ça se passe</h2>
    <ol>
      <li><b>Nous visitons le bâtiment</b> pour voir les zones, les équipements et les contrôles en place.</li>
      <li><b>Vous recevez une soumission détaillée</b> qui dit ce qui sera raccordé et ce qui est inclus.</li>
      <li><b>Nous installons les contrôles</b> selon vos heures d'activité.</li>
      <li><b>Nous réglons les zones et les horaires</b>, puis nous vous montrons comment vous en servir.</li>
    </ol>
  </div>
  <div>
    <h2>Ce qui fait varier le prix</h2>
    <p class="tx">Un petit commerce et un bâtiment de plusieurs étages n'ont pas le même prix. Nous regardons surtout le nombre de zones, les appareils à raccorder, leur âge, les contrôles déjà en place et l'accès pour passer le câblage.</p>
    <p style="margin-top:1.8rem"><a class="btn btn-r" href="soumission.html">Demander une soumission</a></p>
  </div>
</div></section>

<section id="faq"><div class="wrap faq-zone">
  <div><h2>Questions fréquentes</h2><p class="tx" style="margin-top:1.1rem">Il vous en reste une? Appelez au {TEL}.</p></div>
  <div>{faq}</div>
</div></section>

<section style="padding-top:0"><div class="wrap"><p class="aussi-l">Nous faisons aussi la <a href="ventilation-commerciale-joliette.html">ventilation commerciale</a>, la <a href="refrigeration-commerciale-joliette.html">réfrigération commerciale</a> et l'<a href="contrats.html">entretien préventif</a> de vos équipements.</p></div></section>

<div class="final"><div class="wrap">
  <h2 style="margin-inline:auto">Parlez-nous de votre bâtiment</h2>
  <p>Combien de zones, quels appareils, qu'est-ce qui ne va pas. On part de là.</p>
  <div class="cta"><a class="btn btn-b" href="soumission.html">Demander une soumission</a></div>
  <a class="grosphone" href="tel:+14507539426"><span class="nw">{T}</span></a>
</div></div>
</main>'''

def creer(site):
    for (a, n), f in zip(PAIRES.items(), (accueil, controle)):
        t = (site / f'{a}.html').read_text(encoding='utf-8')
        m = re.search(r'<main>.*</main>', t, re.S); assert m, a
        t = t[:m.start()] + f(m.group(0)) + t[m.end():]
        i = t.index('</head>'); t = t[:i] + CSS + t[i:]
        for x, y in PAIRES.items(): t = t.replace(f'href="{x}.html"', f'href="{y}.html"')
        (site / f'{n}.html').write_text(t, encoding='utf-8')
