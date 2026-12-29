"""Génère le corps HTML de la sous-page Contrôle de bâtiment (maquettes/src/controle.body.html)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import depart
ARROW='<svg class="ico fl" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHECK='<svg class="ico" viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"/></svg>'
I={
'users':'<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
'clock':'<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
'tool':'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
'snow':'<path d="M12 2v20M4.9 6l14.2 12M19.1 6L4.9 18M2 12h20"/>',
'wind':'<path d="M9.59 4.59A2 2 0 1 1 11 8H2m10.59 11.41A2 2 0 1 0 14 16H2m15.73-8.27A2.5 2.5 0 1 1 19.5 12H2"/>',
'layers':'<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>',
'sliders':'<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
'ecran':'<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4M6 11l3-3 3 3 5-5"/>',
'temp':'<path d="M14 14.76V3.5a2.5 2.5 0 0 0-5 0v11.26a4.5 4.5 0 1 0 5 0z"/>',
'signal':'<path d="M5 12.55a11 11 0 0 1 14.08 0M1.42 9a16 16 0 0 1 21.16 0M8.53 16.11a6 6 0 0 1 6.95 0M12 20h.01"/>',
'refresh':'<polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/>',
}
def ic(n,c='ico'): return f'<svg class="{c}" viewBox="0 0 24 24">{I[n]}</svg>'
TEL='450-753-9426'
def carte(n,i,t,p,ul,fonce=False):
    return f'<div class="metier{" metier-fonce" if fonce else ""} reveal d{n%3}"><span class="num">0{n+1}</span><span class="ico-g">{ic(i)}</span><h3>{t}</h3><p>{p}</p><ul>'+''.join(f'<li>{x}</li>' for x in ul)+'</ul></div>'
cartes=''.join([
 carte(0,'ecran',"L'état des équipements","Voyez à distance ce qui fonctionne, ce qui est arrêté et ce qui demande une vérification.",["Appareils en marche ou à l'arrêt",'Températures mesurées','Anomalies à vérifier']),
 carte(1,'temp','La température à distance',"Changez la température d'un local ou d'une zone sans vous rendre sur place.",['Réglage par zone',"Horaires selon l'occupation",'Ajustement selon la saison'],True),
 carte(2,'signal','Le diagnostic et la réparation à distance',"Nous vérifions d'abord le système à distance. Un réglage ou une commande peut se corriger sans visite.",['Vérification des composantes','Correction des réglages','Visite quand la panne le demande']),
 carte(3,'sliders','Un contrôle centralisé',"Les composantes du système se gèrent au même endroit, au lieu d'un thermostat à la fois.",['Ventilation','Climatisation et chauffage','Zones et étages'],True),
 carte(4,'layers','Installation et mise à niveau','Nous évaluons votre bâtiment et vos équipements, puis nous proposons un contrôle adapté.',['Nouveau système','Système existant à moderniser','Mise en service']),
 carte(5,'tool','Entretien et service',"Un entretien périodique pour vos équipements et une équipe qui se déplace quand il le faut.",['Entretien périodique','Vérification des sondes et des commandes','Urgence 24 h']),
])
facteurs=[('Le nombre de zones','Chaque local ou étage à régler séparément demande ses sondes et ses commandes.'),('Les équipements à raccorder','Unités de toit, ventilation, climatisation, chauffage : leur nombre, leur âge et leur modèle.'),('Le système en place','Un contrôle neuf à installer, ou un système existant à moderniser.'),("L'accès et le câblage",'Hauteurs, plafonds fermés, travaux dans un bâtiment occupé.'),('Le niveau de contrôle voulu',"Suivre l'état des appareils, régler les températures, ou gérer tout le bâtiment.")]
fl=''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in facteurs)
faq=[
 ("Qu'est-ce que le contrôle de bâtiment?","C'est le système qui surveille et règle les composantes responsables de l'environnement intérieur : température, ventilation, climatisation et chauffage. On l'appelle aussi contrôle centralisé ou immotique."),
 ("Qu'est-ce qu'on peut faire à distance?","Voir l'état des équipements, changer la température, vérifier une anomalie et corriger certains réglages. Les possibilités dépendent des équipements raccordés."),
 ("Pouvez-vous réparer une panne à distance?","Oui, quand le problème vient d'un réglage ou d'une commande. Une pièce brisée demande une visite, mais le diagnostic à distance aide à préparer l'intervention."),
 ("Peut-on ajouter un contrôle à un système existant?","Souvent, oui. Cela dépend de l'âge, du modèle et de l'état de vos équipements. Nous les vérifions avant de vous proposer une solution."),
 ("Quelle est la différence avec un thermostat intelligent?","Un thermostat règle une pièce ou un appareil. Un contrôle de bâtiment coordonne plusieurs équipements et plusieurs zones au même endroit."),
 ("Quelle marque de contrôles installez-vous?","Nous installons les contrôles Prolon. C'est un fabricant établi à Mirabel, dont les produits sont conçus pour les bâtiments commerciaux."),
 ("Faut-il payer un abonnement pour l'accès à distance?","Non. Prolon offre gratuitement son logiciel, son application mobile et son service de connexion à distance. Il faut une connexion Internet dans le bâtiment."),
 ("J'ai déjà un système Prolon. Pouvez-vous le moderniser?","Souvent, oui, et sans tout remplacer. Par exemple, la nouvelle sonde à écran tactile fonctionne aussi avec les régulateurs Prolon des générations précédentes. Nous vérifions d'abord ce que vous avez."),
 ("Est-ce que je serai obligé de toujours faire affaire avec vous?","Non. Le système Prolon n'est pas lié à un seul entrepreneur. Vous pouvez choisir qui s'en occupe, ou le confier à votre équipe."),
 ("Combien coûte un système de contrôle de bâtiment?","Le prix dépend du nombre de zones, des équipements à raccorder et du système en place. Nous évaluons votre bâtiment, puis nous vous remettons une soumission détaillée."),
 ("Avez-vous un service d'urgence?",f"Oui, un service d'urgence est offert 24 heures sur 24. Appelez le {TEL}."),
]
faqh=''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(faq))
DEPART = depart.carte('Votre projet de contrôle', [('commercial', 'Contrôle de bâtiment : nouveau système'), ('commercial', 'Contrôle de bâtiment : mise à niveau'), ('commercial', 'Contrôle à distance des équipements'), ('commercial', 'Problème de contrôle ou de température')], note='Panne ou entretien?')
open('src/controle.faq.json','w',encoding='utf-8').write(json.dumps([{"q":q,"a":a} for q,a in faq],ensure_ascii=False))
# Exemple d'écran : noms et valeurs fictifs, annoncés comme tels sous l'image
zones=[('Bureaux','21,0 °C','En marche',''),('Aire de vente','20,5 °C','En marche',''),('Entrepôt','17,0 °C','Horaire de nuit','nuit'),('Unité de toit 2','Filtre','À vérifier','alerte')]
ecran=''.join(f'<li class="{c}"><b>{n}</b><span>{v}</span><i>{e}</i></li>' for n,v,e,c in zones)

body=f'''<main>
<!-- ================= HERO ================= -->
<div class="hero hero-service hero-comm hero-controle">
  <div class="bg"></div>
  <div class="wrap">
    <div>
      <nav class="fil" aria-label="Fil d'Ariane"><a href="#">Accueil</a><span>›</span><a href="#">Commercial</a><span>›</span><b>Contrôle de bâtiment</b></nav>
      <div class="pastille reveal"><b>{CHECK}</b>Commercial · Industriel · Institutionnel</div>
      <h1 class="reveal d1">Contrôle de bâtiment à <em>Joliette</em></h1>
      <p class="lead reveal d2"><b>Gérez l'environnement intérieur de votre bâtiment à distance.</b> Voyez l'état de vos équipements, changez la température et faites corriger certains problèmes sans attendre une visite.</p>
      <div class="cta reveal d3">
        <a class="btn btn-b" href="#soumission">Demander une soumission {ARROW}</a>
        <a class="btn btn-l" href="tel:+14507539426" data-track="call_tracking">{ic('clock')}<span>Urgence 24 h : {TEL}</span></a>
      </div>
    </div>
    {DEPART}
  </div>
</div>

<!-- ================= POINTS FORTS ================= -->
<div class="faits"><div class="wrap">
  <div class="boite reveal">
    <div class="fait">{ic('signal')}<b>À distance</b><span>État, température et diagnostic</span></div>
    <div class="fait">{ic('sliders')}<b>Centralisé</b><span>Vos équipements au même endroit</span></div>
    <div class="fait">{ic('users')}<b>65+ employés</b><span>Une équipe de plus de 40 ans d'expérience</span></div>
    <div class="fait">{ic('clock')}<b>Urgence 24 h</b><span>Quand une visite est nécessaire</span></div>
  </div>
</div></div>

<!-- ================= CONCRÈTEMENT ================= -->
<section><div class="wrap ctl">
  <div>
    <span class="eyebrow">Concrètement</span>
    <h2 class="reveal">Votre bâtiment, en un coup d'œil</h2>
    <p class="reveal d1">Trop chaud à l'étage, trop froid à l'entrepôt, un appareil qui s'arrête la fin de semaine : sans contrôle centralisé, on l'apprend souvent quand quelqu'un se plaint.</p>
    <p class="reveal d2">Avec un contrôle de bâtiment, l'information est au même endroit. On voit quelle zone pose problème, on ajuste ce qui peut l'être à distance et on envoie un technicien quand c'est nécessaire.</p>
    <a class="btn btn-r reveal d3" href="#soumission">Parler de votre bâtiment {ARROW}</a>
  </div>
  <figure class="reveal d1">
    <div class="ctl-ecran"><div class="ctl-tete"><b>Mon bâtiment</b><span>Vue à distance</span></div><ul>{ecran}</ul></div>
    <figcaption>Exemple simplifié. L'écran réel dépend du système choisi.</figcaption>
  </figure>
</div></section>

<!-- ================= SERVICES ================= -->
<section class="fond-beige"><div class="wrap">
  <div class="tete">
    <div><span class="eyebrow">Nos services</span><h2 class="reveal">Ce que le contrôle à distance permet</h2></div>
    <p class="reveal d1">Le contrôle à distance des composantes du système qui gère l'environnement intérieur de votre bâtiment.</p>
  </div>
  <div class="metiers metiers-6">{cartes}</div>
</div></section>

<!-- ================= PUBLICS ================= -->
<section><div class="wrap">
  <div class="tete">
    <div><span class="eyebrow">Types de bâtiments</span><h2 class="reveal">Pour qui est-ce utile?</h2></div>
    <p class="reveal d1">Surtout pour les bâtiments qui ont plusieurs zones, plusieurs appareils ou des heures d'occupation variables.</p>
  </div>
  <div class="publics">
    <div class="public reveal"><b>Commerces et bureaux</b><span>Une température confortable aux heures d'ouverture, et réduite le reste du temps.</span></div>
    <div class="public reveal d1"><b>Industries</b><span>Des ateliers, des entrepôts et des bureaux aux besoins différents, sous le même toit.</span></div>
    <div class="public reveal d2"><b>Institutions et gestionnaires</b><span>Plusieurs locaux ou plusieurs bâtiments à suivre, sans faire la tournée des thermostats.</span></div>
  </div>
</div></section>

<!-- ================= À DISTANCE D'ABORD ================= -->
<section class="sombre"><div class="wrap bande-urgence">
  <div>
    <span class="eyebrow" style="color:var(--cyan)">En cas de problème</span>
    <h2 class="reveal">On regarde à distance d'abord</h2>
    <p class="reveal d1">Quand une zone n'est pas confortable, le premier diagnostic peut se faire à distance. Si une visite est nécessaire, le technicien sait déjà quoi vérifier.</p>
    <a class="btn btn-b reveal d2" href="tel:+14507539426" data-track="call_tracking">{ic('clock')}<span>Urgence 24 h : {TEL}</span></a>
  </div>
  <ul class="liste-sombre">
    <li class="reveal"><b>1. Vous nous appelez</b><br>Vous décrivez la zone et le problème.</li>
    <li class="reveal d1"><b>2. Nous vérifions à distance</b><br>État des équipements, températures et réglages.</li>
    <li class="reveal d2"><b>3. Nous corrigeons ou nous nous déplaçons</b><br>À distance si c'est un réglage, sur place si c'est une pièce.</li>
  </ul>
</div></section>

<!-- ================= DÉROULEMENT ================= -->
<section><div class="wrap">
  <div class="tete"><div><span class="eyebrow">Déroulement</span><h2 class="reveal">Comment se déroule votre projet</h2></div></div>
  <div class="etapes etapes-4">
    <div class="etape reveal"><div class="n">01</div><h3>Visite du bâtiment</h3><p>Nous faisons le tour des zones, des équipements et des contrôles en place.</p></div>
    <div class="etape reveal d1"><div class="n">02</div><h3>Solution proposée</h3><p>Nous précisons ce qui peut être raccordé et vous recevez une soumission détaillée.</p></div>
    <div class="etape reveal d2"><div class="n">03</div><h3>Installation</h3><p>Nous installons les contrôles selon vos heures d'activité et l'échéancier convenu.</p></div>
    <div class="etape reveal d3"><div class="n">04</div><h3>Réglages et suivi</h3><p>Nous réglons les zones et les horaires, puis nous vous montrons comment vous en servir.</p></div>
  </div>
</div></section>

<!-- ================= PRIX ================= -->
<section class="fond-ciel"><div class="wrap prix">
  <div>
    <span class="eyebrow">Prix</span>
    <h2 class="reveal">Combien coûte un contrôle de bâtiment?</h2>
    <p class="intro reveal d1">Un petit commerce et un bâtiment de plusieurs étages n'ont pas les mêmes besoins. Voici ce qui fait varier le prix.</p>
    <ul class="facteurs reveal d2">{fl}</ul>
  </div>
  <aside class="carte-sombre reveal d1">
    <h3>Une soumission détaillée</h3>
    <p>Nous évaluons votre bâtiment et vos équipements avant de vous donner un prix. Vous savez exactement ce qui est inclus.</p>
    <a class="btn btn-b" href="#soumission">Demander une soumission {ARROW}</a>
    <a class="lien lien-clair" href="tel:+14507539426" data-track="call_tracking">Ou appelez le {TEL} {ARROW}</a>
  </aside>
</div></section>

<!-- ================= FAQ ================= -->
<section id="faq"><div class="wrap faq-zone">
  <div>
    <span class="eyebrow">Questions fréquentes</span>
    <h2 class="reveal">Contrôle de bâtiment : vos questions</h2>
    <p class="reveal d1" style="margin-top:18px;color:var(--doux);max-width:24em">Une autre question? Appelez-nous au <a href="tel:+14507539426" data-track="call_tracking" style="color:var(--bleu);font-weight:700;text-decoration:none">{TEL}</a>.</p>
  </div>
  <div>{faqh}</div>
</div></section>

<!-- ================= LIENS LIÉS ================= -->
<section class="fond-beige"><div class="wrap">
  <div class="tete"><div><span class="eyebrow">À consulter aussi</span><h2 class="reveal">Nos autres services commerciaux</h2></div></div>
  <div class="lies">
    <a class="lie reveal" href="commercial.html"><b>Services commerciaux</b><span>Tous nos services pour les bâtiments commerciaux.</span><i>{ic('layers')}</i></a>
    <a class="lie reveal d1" href="ventilation-commerciale-joliette.html"><b>Ventilation commerciale</b><span>Conception, installation et nettoyage.</span><i>{ic('wind')}</i></a>
    <a class="lie reveal d2" href="refrigeration-commerciale-joliette.html"><b>Réfrigération commerciale</b><span>Installation, service et entretien de vos systèmes.</span><i>{ic('snow')}</i></a>
    <a class="lie reveal d3" href="contrats.html"><b>Entretien préventif</b><span>Des visites planifiées pour vos équipements.</span><i>{ic('refresh')}</i></a>
  </div>
</div></section>

<!-- ================= APPEL FINAL ================= -->
<div class="final"><div class="wrap">
  <h2 class="reveal">Reprenez le contrôle de votre bâtiment.</h2>
  <p class="reveal d1">Parlez à un spécialiste Bédard : évaluation, installation, réglages et suivi.</p>
  <div class="cta reveal d2"><a class="btn btn-b" href="#soumission">Demander une soumission {ARROW}</a></div>
  <a class="grosphone reveal d3" href="tel:+14507539426" data-track="call_tracking">{TEL}</a>
</div></div>
</main>
'''
open('src/controle.body.html','w',encoding='utf-8').write(body)
print(len(body))
