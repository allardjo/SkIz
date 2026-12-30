"""Pages réécrites à partir du contenu en ligne (relevé dans data/contenu-actuel). Même format que parcours.PAGES.

Chargé par parcours.py. Règles : aucun prix ni garantie inventés; une donnée technique vient de la page actuelle,
du catalogue ou d'une source officielle citée; chaque page répond à une question différente.
"""
import base64
from pathlib import Path
from parcours import L, P, table, liste, tuiles, GARANTIE_Q, FINANCEMENT_Q

def logos(items):
    """Bande de logos : (nom, fichier, largeur, hauteur, hauteur affichée en rem). Fichiers créés par logos_marques.py, hors du dépôt public."""
    d = Path(__file__).resolve().parent / 'img/produits'; r = ''
    for nom, f, w, h, rem in items:
        if not (d / f).exists(): raise SystemExit(f'{f} manquant : lancer python3 -I maquettes/logos_marques.py')
        src = f"data:image/{'svg+xml' if f.endswith('svg') else 'webp'};base64," + base64.b64encode((d / f).read_bytes()).decode()
        r += f'<li style="margin:0;padding:0"><img src="{src}" alt="{nom}" width="{w}" height="{h}" style="height:min({rem}rem,{rem * 2.5:.2f}vw);width:auto;max-width:none;display:block" loading="lazy" decoding="async"></li>'
    return f'<ul style="list-style:none;display:flex;align-items:center;gap:clamp(1rem,4.4vw,2.8rem);margin:1.8rem 0 2rem;padding:0">{r}</ul>'

EXT = lambda url, texte: f'<a href="{url}" rel="noopener">{texte}</a>'
SOUM = lambda texte: f'<div class="cta-ligne"><a class="btn btn-r" href="soumission.html">{texte}</a></div>'
QC_MAZOUT = 'https://www.quebec.ca/habitation-territoire/chauffage-consommation-energie/chauffage-mazout'
LOGISVERT = 'https://www.hydroquebec.com/residentiel/mieux-consommer/aides-financieres/logisvert/'
QC_VENT = 'https://www.quebec.ca/habitation-territoire/chauffage-consommation-energie/conseils-consommation-energie-maison/isolation-etancheite-ventilation/ventilation'
RN = 'https://ressources-naturelles.canada.ca/'
RN_VRC = RN + 'efficacite-energetique/energy-star/produits/liste-produits-certifies/ventilateurs-recuperateurs-chaleur-energie'
RN_S9 = RN + 'efficacite-energetique/efficacite-energetique-maison/emprisonnons-chaleur-section-9-rendement-votre-maison-thermostats-chauffe-eau-fournaises-autres-systemes-chauffage-refroidissement'
SC = 'https://www.canada.ca/fr/sante-canada/services/'
SC_PURIF = SC + 'qualite-air/contaminants-air-interieur/choisir-purificateur-portatif.html'
SC_OZONE = SC + 'sante-environnement-milieu-travail/rapports-publications/qualite-air/ozone-air-interieur-sante-environnement-milieu-travail.html'
SC_HUM = SC + 'qualite-air/contaminants-air-interieur/reduisez-humidite-et-moisissures.html'

URLS = {
 'types-chauffage': '/tout-savoir-sur-differents-types-systemes-chauffage/', 'planchers-radiants': '/produits/planchers-radiants/',
 'humidificateurs': '/produits/qualite-de-lair/humidificateurs-deshumidificateurs/', 'fournaises-electriques': '/produits/chauffage/fournaises-electriques/',
 'geothermie': '/produits/geothermie/', 'guide-purificateur': '/choisir-meilleur-purificateur-dair/',
 'guide-ventilation': '/quel-est-le-meilleur-systeme-de-ventilation-residentiel/', 'purificateurs-d-air': '/produits/qualite-de-lair/purificateurs-dair/',
 'conditions-utilisation': '/conditions-dutilisation/', 'climatisation': '/produits/climatisation-lanaudiere/',
 'climatiseurs-centraux': '/produits/climatisation-lanaudiere/climatiseur-central/', 'guide-echangeur-air': '/echangeur-dair-au-quebec-utilisation-et-entretien/',
}
ARTICLES = {
 'types-chauffage': ('2023-03-29', '2026-12-27'), 'guide-purificateur': ('2022-08-30', '2026-12-27'),
 'guide-ventilation': ('2024-01-18', '2026-12-27'), 'guide-echangeur-air': ('2026-10-12', '2026-12-27'),
}
PAGES = {
 'types-chauffage': (
  'Les types de systèmes de chauffage au Québec',
  'Air pulsé, thermopompe murale, plinthes, gaz, bois, mazout, plancher chauffant : comment fonctionne chaque type de chauffage, ses forces et ses limites.',
  'Tout savoir sur les différents types de systèmes de chauffage',
  'Comment chaque système produit et distribue la chaleur, avec ses forces et ses limites.', 'Conseils', [
  ('reponse', 'En bref', 'Les types de chauffage en bref',
   P('Un système de chauffage se définit par deux choses : l’énergie qu’il utilise et la façon dont il distribue la chaleur. C’est la distribution qui change le plus votre confort, et c’est aussi elle qui coûte le plus cher à modifier dans une maison existante.')
   + table(['Type', 'Énergie', 'Distribution'], [
    ['Air pulsé', 'Électricité, gaz ou bois', 'Conduits et bouches d’air'],
    ['Thermopompe murale', 'Électricité', 'Air soufflé dans une pièce'],
    ['Plinthes et convecteurs', 'Électricité', 'Chaque pièce, séparément'],
    ['Poêle ou foyer', 'Bois, granules ou gaz', 'Autour de l’appareil'],
    ['Plancher chauffant', 'Eau chaude ou câbles électriques', 'Toute la surface du plancher'],
    ['Solaire', 'Soleil', 'En complément d’un autre système']])),
  ('air-pulse', 'Le système à air pulsé', 'Le système à air pulsé',
   P('Un ventilateur pousse l’air dans les conduits de la maison. La chaleur vient d’une ' + L('fournaises-electriques', 'fournaise') + ', d’une ' + L('thermopompes-centrales', 'thermopompe centrale') + ' ou des deux ensemble. La thermopompe centrale chauffe et climatise. Elle est généralement jumelée à une fournaise électrique, mais elle peut aussi être raccordée à un système au gaz.')
   + liste(['<b>Forces :</b> une chaleur répartie dans toute la maison, la climatisation par les mêmes conduits, et la possibilité d’y ajouter un filtre ou un humidificateur.', '<b>Limites :</b> il faut des conduits. En ajouter dans une maison finie est un gros chantier.'])),
  ('murale', 'La thermopompe murale', 'La thermopompe murale',
   P('Elle fonctionne sans conduits et coûte moins cher à l’achat qu’un système central. C’est un choix judicieux pour une maison déjà construite. Son rendement est intéressant, mais une ' + L('thermopompes-murales', 'thermopompe murale') + ' demeure un chauffage d’appoint, même si certains modèles chauffent encore à -30 °C.')
   + liste(['<b>Forces :</b> peu de travaux, climatisation incluse, moins d’électricité que les plinthes pour la même chaleur.', '<b>Limites :</b> les pièces fermées reçoivent peu de chaleur, et vous devez garder un chauffage principal.'])),
  ('electrique', 'Les plinthes et convecteurs', 'Le chauffage électrique : plinthes et convecteurs',
   P('L’élément électrique réchauffe l’air de la pièce où il se trouve. Il est facile à installer et peut servir de chauffage principal ou d’appoint.')
   + liste(['<b>Forces :</b> peu coûteux à l’achat, presque sans entretien, un thermostat par pièce.', '<b>Limites :</b> 1 kWh d’électricité donne 1 kWh de chaleur, sans plus. Il ne climatise pas.'])),
  ('gaz', 'Le chauffage au gaz', 'Le chauffage au gaz',
   P('Il brûle du gaz naturel ou du propane. Il faut donc un accès au réseau de gaz naturel ou un réservoir de propane.')
   + liste(['<b>Forces :</b> beaucoup de puissance, même par très grand froid.', '<b>Limites :</b> une évacuation des gaz de combustion, un entretien à respecter et une énergie fossile. Informez-vous des règles qui s’appliquent dans votre municipalité.'])),
  ('bois', 'Le chauffage au bois', 'Le chauffage au bois',
   P('Les poêles, les foyers et les fournaises à bois brûlent des bûches, des granules ou des copeaux. Ils servent de chauffage principal ou d’appoint.')
   + liste(['<b>Forces :</b> une bonne sécurité pendant une panne de courant, si l’appareil fonctionne sans électricité.', '<b>Limites :</b> la manutention, le ramonage et les règles municipales. Prévenez aussi votre assureur.'])),
  ('mazout', 'Le chauffage au mazout', 'Le chauffage au mazout',
   P('Au Québec, on ne peut plus remplacer une fournaise au mazout par une autre au mazout dans la plupart des maisons existantes. Passer du mazout au gaz n’est pas permis non plus. ' + EXT(QC_MAZOUT, 'Les règles et les exceptions sont sur le site du gouvernement du Québec') + '. Si la vôtre arrive en fin de vie, une thermopompe centrale jumelée à une fournaise électrique est une bonne solution de remplacement.')),
  ('plancher', 'Le plancher chauffant', 'Le plancher chauffant',
   P('Des tuyaux d’eau chaude ou des câbles électriques sont installés sous le revêtement de sol. La chaleur est douce et uniforme. L’installation coûte généralement plus cher que les autres systèmes, surtout dans une maison finie. ' + L('planchers-radiants', 'Voir comment fonctionne un plancher radiant') + '.')),
  ('solaire', 'Le chauffage solaire', 'Le chauffage solaire',
   P('Des panneaux captent la chaleur du soleil. C’est une option écologique, mais coûteuse à installer, et sa production est la plus faible en décembre et en janvier, quand vous en avez le plus besoin. Il faut donc un autre système à côté.')),
  ('suite', 'Et maintenant?', 'Lequel choisir pour votre maison?',
   P('Votre choix dépendra du budget, de l’énergie disponible, de la superficie et surtout de la présence de conduits. ' + L('chauffage', 'Comparez les systèmes que nous installons') + ' ou demandez l’avis d’un conseiller. Une énergie renouvelable vous intéresse? Lisez aussi notre page sur la ' + L('geothermie', 'géothermie') + '.')
   + SOUM('Demander une soumission')),
  ], [
  ('Quel est le type de chauffage le plus répandu au Québec?', 'L’électricité est la principale énergie de chauffage des maisons québécoises, le plus souvent avec des plinthes, des convecteurs ou une fournaise électrique.'),
  ('Peut-on combiner deux systèmes de chauffage?', 'Oui, et c’est même courant. Une thermopompe fait le gros du travail la majeure partie de l’hiver, puis une fournaise ou des plinthes prennent le relais par grand froid.'),
  ('Quel chauffage fonctionne pendant une panne de courant?', 'Un poêle à bois sans ventilateur obligatoire. Une fournaise, une thermopompe et la plupart des appareils à granules ont besoin d’électricité.')]),

 'planchers-radiants': (
  'Plancher radiant à Joliette : conception et installation',
  'Plancher radiant à eau chaude : fonctionnement, composantes, revêtements compatibles et ce qui fait varier le prix. Conception et installation à Joliette.',
  'Plancher radiant à Joliette',
  'Une chaleur douce qui part du sol, sans bruit et sans courant d’air. Nous concevons et installons votre système.', 'Chauffage résidentiel', [
  ('fonctionnement', 'Comment ça fonctionne', 'Comment fonctionne un plancher radiant?',
   P('Une bouilloire chauffe de l’eau, qu’une pompe fait circuler dans des tuyaux cachés sous le plancher ou dans la dalle de béton. Le plancher devient une grande surface tiède qui réchauffe la pièce et les gens qui s’y trouvent. Le même principe s’applique au plafond quand on ne peut pas toucher au plancher.')
   + P('L’eau circule à une température bien plus basse que dans un radiateur classique, parce que la surface de chauffe est beaucoup plus grande.')),
  ('pour-qui', 'Est-ce pour vous?', 'Un plancher radiant est-il fait pour votre projet?',
   table(['Votre projet', 'Notre avis'], [
    ['Construction neuve ou agrandissement', '<b>Le meilleur moment.</b> Les tuyaux se posent avant la dalle ou le plancher.'],
    ['Sous-sol ou garage avec dalle à couler', '<b>Très bon choix.</b> Le béton garde la chaleur longtemps.'],
    ['Rénovation avec planchers à refaire', 'Possible. La hauteur disponible est à vérifier.'],
    ['Maison finie, planchers en bon état', 'Rarement rentable. Regardez plutôt une ' + L('thermopompes-murales', 'thermopompe murale') + '.']])
   + P('Un plancher radiant ne climatise pas et ne renouvelle pas l’air. Prévoyez une solution pour l’été et un ' + L('echangeurs-d-air', 'échangeur d’air') + '. Vous hésitez encore? ' + L('types-chauffage', 'Comparez les types de chauffage') + '.')),
  ('composantes', 'Les composantes', 'Ce que comprend un système hydronique',
   P('« Hydronique » veut dire à eau chaude. Voici les composantes que nous proposons.')
   + table(['Composante', 'Son rôle', 'Ce que nous proposons'], [
    ['Bouilloire électrique', 'Chauffe l’eau', 'BTH Ultra, de 3 à 36 kW, 208/240 V, avec contrôle UltraSmart qui affiche l’état de l’appareil'],
    ['Tuyauterie', 'Transporte la chaleur', 'Uponor, en PEX de grade A avec barrière à oxygène'],
    ['Nourrice', 'Répartit l’eau entre les zones', 'Uponor, avec débitmètres pour équilibrer chaque circuit'],
    ['Thermostats', 'Règlent chaque zone', 'Salus sans fil ou Tekmar filaire']])
   + P('La barrière à oxygène empêche l’air de traverser le tuyau. Sans elle, l’eau se charge d’oxygène et fait rouiller les pièces métalliques du système.')),
  ('revetement', 'Le revêtement', 'Quel revêtement poser sur un plancher radiant?',
   liste(['<b>Céramique, pierre et béton poli :</b> les meilleurs. La chaleur passe facilement.', '<b>Bois d’ingénierie, stratifié et vinyle :</b> possibles si le fabricant l’autorise. Respectez la température maximale indiquée.', '<b>Bois massif :</b> plus délicat, parce qu’il travaille avec la chaleur et l’humidité.', '<b>Tapis épais :</b> à éviter. Il isole le plancher et retient la chaleur.'])
   + P('Choisissez le revêtement avant la conception. Il change la température de l’eau et l’espacement des tuyaux.')),
  ('prix', 'Ce qui fait le prix', 'Ce qui fait varier le prix',
   liste(['La superficie à chauffer et le nombre de zones.', 'Le type de pose : dans la dalle, sous le plancher ou au plafond.', 'La puissance de la bouilloire et la capacité de votre panneau électrique.', 'L’isolation sous la dalle et l’accès aux planchers.'])
   + P('Un prix au pied carré trouvé en ligne ne vaut pas grand-chose sans ces informations. Envoyez-nous vos plans : la soumission est gratuite.')
   + SOUM('Demander une soumission')),
  ], [
  ('Un plancher radiant peut-il chauffer toute une maison?', 'Oui, si la maison est bien isolée et si le système est calculé pour ses pertes de chaleur. Nous faisons ce calcul avant de choisir la bouilloire.'),
  ('Plancher à eau chaude ou à câbles électriques?', 'Les câbles conviennent surtout à une petite pièce, comme une salle de bain. L’eau chaude devient plus intéressante pour un étage complet, un sous-sol ou un garage.'),
  ('Est-ce long à réchauffer?', 'Oui, surtout dans une dalle de béton. Gardez une température stable au lieu de la baisser beaucoup la nuit.'),
  FINANCEMENT_Q]),

 'humidificateurs': (
  'Humidificateur et déshumidificateur central à Joliette',
  'Humidificateur à vapeur Thermolec pour l’air sec, déshumidificateur Aprilaire pour les sous-sols humides : vente et installation à Joliette et dans Lanaudière.',
  'Humidificateurs et déshumidificateurs centraux',
  'Air trop sec l’hiver, sous-sol trop humide l’été : deux problèmes contraires, deux appareils différents.', 'Qualité de l’air', [
  ('lequel', 'Lequel vous faut-il', 'Humidificateur ou déshumidificateur?',
   P('Commencez par mesurer. Un hygromètre coûte quelques dollars et vous évite d’acheter le mauvais appareil. ' + EXT(SC_HUM, 'Santé Canada') + ' recommande de garder l’humidité relative entre 30 % et 50 %.')
   + table(['Ce que vous mesurez', 'Ce qu’il vous faut'], [
    ['Moins de 30 % l’hiver, peau sèche, électricité statique', '<b>Humidificateur</b>'],
    ['Plus de 50 % l’été, odeur de renfermé au sous-sol', '<b>Déshumidificateur</b>'],
    ['Buée dans les fenêtres l’hiver', L('echangeurs-d-air', 'Échangeur d’air') + ', pour évacuer l’humidité'],
    ['Entre 30 % et 50 % toute l’année', 'Rien du tout. Gardez votre argent.']])),
  ('humidificateur', 'Humidificateur à vapeur', 'Humidificateur à vapeur Thermolec Acu-Steam',
   P('L’appareil chauffe l’eau et envoie la vapeur dans les conduits. Il dessert toute la maison et fonctionne aussi bien avec une fournaise qu’avec une thermopompe centrale.')
   + table(['Caractéristique', 'Acu-Steam'], [
    ['Capacité', '4,2 à 12,8 lb de vapeur par heure, selon le modèle'], ['Installation', 'Sur un système central avec conduits'],
    ['Garantie du fabricant', '2 ans sur les composants électriques, 5 ans sur le réservoir, 10 ans sur les éléments']])
   + P('Vous hésitez entre un appareil portatif, à évaporation ou à vapeur? ' + L('guide-humidificateur', 'Notre guide compare les trois') + '.')),
  ('deshumidificateur', 'Déshumidificateur', 'Déshumidificateur Aprilaire',
   P('Le déshumidificateur retire l’eau de l’air et l’envoie directement au drain. Pas de seau à vider, contrairement à un appareil portatif.')
   + table(['Caractéristique', 'Aprilaire'], [
    ['Capacité', '9 à 16 gallons par jour, selon le modèle'], ['Évacuation', 'Raccord vers un drain'], ['Contrôle', 'Numérique, intégré à l’appareil'], ['Filtre', 'Lavable, cote MERV 8']])
   + P('Un déshumidificateur ne règle pas une infiltration. Si l’eau entre par la fondation, corrigez d’abord la fuite.')),
  ('installation', 'L’installation', 'Ce que nous vérifions avant d’installer',
   liste(['Le volume et l’étanchéité de la maison, pour choisir la bonne capacité.', 'L’état des conduits et l’endroit où raccorder l’appareil.', 'L’alimentation électrique, l’arrivée d’eau et le drain.', 'Le type d’eau. Une eau dure encrasse plus vite un humidificateur à vapeur.'])
   + SOUM('Demander une soumission')),
  ], [
  ('Un humidificateur central fonctionne-t-il sans conduits?', 'Non. Avec des plinthes ou une thermopompe murale seulement, prenez un appareil portatif.'),
  ('Un climatiseur peut-il remplacer un déshumidificateur?', 'En partie. Un climatiseur retire de l’humidité quand il fonctionne. Par temps frais et pluvieux, il démarre peu, et le sous-sol reste humide.'),
  ('Un déshumidificateur remplace-t-il un échangeur d’air?', 'Non. Le déshumidificateur assèche l’air déjà présent dans la maison. L’échangeur le remplace par de l’air neuf. ' + L('guide-echangeur-air', 'Bien régler votre échangeur d’air') + '.')]),

 'fournaises-electriques': (
  'Fournaise électrique à Joliette : achat et installation',
  'Fournaises électriques Stelpro et Carrier, au gaz et au bois : puissance à choisir, jumelage avec une thermopompe et installation à Joliette.',
  'Fournaise électrique à Joliette',
  'Vente, remplacement et installation de fournaises électriques, au gaz et au bois.', 'Chauffage résidentiel', [
  ('comparer', 'Comparer les fournaises', 'Quelle fournaise choisir?',
   table(['Type', 'Puissance offerte', 'À retenir'], [
    ['<b>Électrique</b>', '5 à 30 kW, selon la marque', 'Pas de cheminée, peu d’entretien, idéale avec une thermopompe'],
    ['Au gaz', '60 000 à 120 000 BTU', 'Très puissante par grand froid; demande une évacuation'],
    ['Au bois', 'Maisons de 1 000 à 3 500 pi²', 'Chaleur de base économique si vous avez du bois; plus de travail']])
   + P('Pour une maison déjà à air pulsé, l’électrique est le choix le plus simple dans la majorité des cas.')),
  ('electrique', 'Nos fournaises électriques', 'Nos fournaises électriques : Stelpro et Carrier',
   '<h3>Stelpro, de 10 à 30 kW</h3>'
   + liste(['Éléments modulants, pour une chaleur plus stable.', 'Boîtier en acier galvanisé et porte compartimentée qui donne accès à toutes les composantes.', 'Installation verticale ou horizontale, directement contre un mur au besoin.', 'Ventilation continue à basse ou à haute vitesse.'])
   + '<h3>Carrier, de 5 à 25 kW</h3>'
   + P('Offertes dans les séries Comfort, Performance et Infinity. La série Infinity ajoute un ventilateur à vitesse variable, plus silencieux, et s’harmonise avec un purificateur d’air et un humidificateur.')),
  ('puissance', 'Quelle puissance', 'Quelle puissance pour une fournaise électrique?',
   P('La puissance se calcule selon les pertes de chaleur de la maison : superficie, isolation, fenêtres et étanchéité. Reprendre la puissance de l’ancienne fournaise est une mauvaise habitude, car elle était souvent trop grosse, ou la maison a été rénovée depuis.')
   + table(['Puissance', 'Équivalent en BTU/h', 'Courant à 240 V'], [
    ['10 kW', 'environ 34 000', 'environ 42 A'], ['15 kW', 'environ 51 000', 'environ 63 A'], ['20 kW', 'environ 68 000', 'environ 83 A'], ['25 kW', 'environ 85 000', 'environ 104 A']])
   + P('Le courant compte autant que la puissance. Une fournaise de 20 kW occupe à elle seule une bonne partie d’un panneau de 200 A. Nous le vérifions avant de vous proposer un modèle.')),
  ('thermopompe', 'Avec une thermopompe', 'Jumeler la fournaise à une thermopompe',
   P('Seule, une fournaise électrique donne 1 kWh de chaleur pour chaque kWh d’électricité. Jumelée à une ' + L('thermopompes-centrales', 'thermopompe centrale') + ', elle ne sert plus que par grand froid, et vous gagnez la climatisation. Si votre fournaise arrive en fin de vie, faites évaluer les deux en même temps : c’est là que les travaux coûtent le moins cher à combiner.')
   + P('Une thermopompe centrale de 2 tonnes coûte {{P_CEN_2}}. {{P_COND}}')),
  ('gaz-bois', 'Gaz et bois', 'Fournaises au gaz et au bois',
   '<h3>Au gaz : Carrier</h3>' + P('De 60 000 à 120 000 BTU, dans les séries Comfort, Performance et Infinity. Le rendement annuel (AFUE) atteint 96,7 % sur les modèles les plus performants.')
   + '<h3>Au bois : PSG Caddy</h3>' + P('Les modèles Caddy, Caddy Advanced et MaxCaddy chauffent des maisons de 1 000 à 3 500 pi². Une version combinée bois et électricité prend le relais quand le feu s’éteint. Vérifiez d’abord les règles de votre municipalité et de votre assureur.')
   + P('Vous remplacez une fournaise au mazout? Au Québec, passer au gaz n’est pas permis dans la plupart des maisons existantes. ' + L('chauffage', 'Voir vos options') + '.')),
  ('remplacer', 'Quand la remplacer', 'Les signes qu’il est temps de la remplacer',
   liste(['Des pièces froides, même quand la fournaise fonctionne sans arrêt.', 'Des réparations qui se répètent.', 'Un ventilateur bruyant ou un disjoncteur qui saute.', 'Des pièces de rechange difficiles à trouver.'])
   + P('Un seul de ces signes ne suffit pas toujours. Une ' + L('reparation-thermopompe-climatiseur-joliette', 'réparation') + ' ou un ' + L('entretien-nettoyage-thermopompe-climatiseur-joliette', 'entretien') + ' règle parfois le problème, et nous vous le dirons.')
   + SOUM('Demander une soumission')),
  ], [
  ('Combien coûte une fournaise électrique installée?', 'Le prix dépend de la puissance, du modèle, de l’état des conduits et du panneau électrique. Nous vous remettons un prix ferme après la visite. La soumission est gratuite.'),
  ('Quelle est la différence entre une fournaise et un ventilo-convecteur?', 'Les deux ont un ventilateur dans un cabinet. Le ventilo-convecteur contient surtout le serpentin d’une thermopompe, avec ou sans éléments électriques. La fournaise produit elle-même sa chaleur.'),
  ('Peut-on garder les conduits existants?', 'Souvent, oui. Nous vérifions leur état et leur dimension, surtout si vous ajoutez une thermopompe, qui demande plus de débit d’air.'),
  FINANCEMENT_Q]),

 'geothermie': (
  'Géothermie résidentielle dans Lanaudière',
  'Géothermie résidentielle dans Lanaudière : appareils Carrier, WaterFurnace et Hydron Module, boucle ouverte ou fermée, coûts et aide financière.',
  'Géothermie résidentielle dans Lanaudière',
  'Chauffer, climatiser et préchauffer l’eau avec la chaleur du sol. Un gros investissement, à faire pour les bonnes raisons.', 'Chauffer et climatiser', [
  ('fonctionnement', 'Comment ça fonctionne', 'Comment fonctionne la géothermie?',
   P('À quelques mètres sous terre, la température reste presque la même toute l’année. Une thermopompe géothermique puise cette chaleur l’hiver, puis renvoie celle de la maison dans le sol l’été. Contrairement à une thermopompe à air, elle ne perd pas sa capacité quand il fait -25 °C dehors.')
   + P('Certains modèles préchauffent aussi l’eau chaude de la maison.')),
  ('pour-qui', 'Est-ce pour vous?', 'La géothermie est-elle faite pour vous?',
   table(['Bon projet', 'À reconsidérer'], [
    ['Grande maison ou besoins de chauffage élevés', 'Petite maison déjà bien isolée'],
    ['Construction neuve ou terrain accessible à une foreuse', 'Terrain exigu ou aménagement à protéger'],
    ['Vous restez longtemps dans la maison', 'Vous pensez vendre d’ici quelques années'],
    ['Conduits en place ou à construire', 'Maison à plinthes, sans conduits']])
   + P('Dans la colonne de droite, une ' + L('thermopompes-centrales', 'thermopompe centrale') + ' ou ' + L('thermopompes-murales', 'murale') + ' vous donnera souvent un meilleur retour sur votre argent. On vous le dira franchement.')),
  ('boucle', 'Boucle fermée ou ouverte', 'Boucle fermée ou boucle ouverte?',
   table(['', 'Boucle fermée', 'Boucle ouverte'], [
    ['Principe', 'Un liquide circule dans un tuyau scellé', 'L’eau d’un puits passe dans l’appareil'],
    ['Condition', 'Un forage ou une tranchée', 'Un puits au débit suffisant et une eau de bonne qualité'],
    ['Entretien', 'Plus simple', 'Dépend de la qualité de l’eau']])
   + P('Le forage est encadré par la réglementation québécoise, et un permis municipal est habituellement requis. Informez-vous auprès de votre municipalité avant de fixer une date.')),
  ('qui', 'Qui fait quoi', 'Qui fait quoi dans votre projet?',
   table(['Étape', 'Par qui'], [
    ['Évaluation de la maison et choix de l’appareil', 'Bédard'], ['Forage', '<b>Un foreur externe spécialisé</b>'], ['Installation et mise en marche de l’appareil', 'Bédard'], ['Entretien et réparation de l’appareil', 'Bédard']])
   + P('Le forage est un métier à part, avec sa propre machinerie. C’est la seule étape que nos équipes ne font pas elles-mêmes, et la soumission le précise.')),
  ('appareils', 'Nos appareils', 'Carrier, WaterFurnace et Hydron Module',
   P('Nous installons trois marques de thermopompes géothermiques. Le plus souvent, l’appareil se place à l’intérieur, là où irait une fournaise, et utilise les conduits de la maison. Rien ne paraît dehors, et il n’y a pas de ventilateur dans la cour.')
   + logos([('Carrier', 'marques/carrier.svg', 288, 116, 3.6), ('WaterFurnace', 'marques-geo/waterfurnace.svg', 510, 63, 1.7), ('Hydron Module', 'marques-geo/hydron-module.webp', 300, 142, 4)])
   + table(['Marque', 'Air chaud et climatisation par les conduits', 'Eau chaude pour un plancher radiant', 'Avec une fournaise existante'], [
    ['Carrier', 'Infinity GCA et Comfort GBA', 'GWA', 'Infinity GZA'],
    ['<span style="hyphens:manual;-webkit-hyphens:manual">Water<wbr>Furnace</span>', 'Séries 7, 5 et 3', 'Série 5 hydronique. La série 5 3D fait aussi l’air chaud.', 'Série 5 bibloc'],
    ['Hydron Module (Enertech)', 'YT, VS/VT et ZS/ZT', 'WV, WS et WT', 'BS/BT']])
   + P('Depuis 2025, le fabricant de Hydron Module vend ses appareils sous les noms Enertech et GeoComfort.')
   + P('Voici ce qu’il faut comparer d’un modèle à l’autre :')
   + liste(['<b>La capacité,</b> calculée selon les pertes de chaleur de la maison.', '<b>Le COP :</b> la chaleur produite pour chaque kWh d’électricité. Un COP de 4 veut dire 4 kWh de chaleur pour 1 kWh consommé, dans les conditions d’essai.', '<b>Le compresseur :</b> à plusieurs vitesses, il tient une température plus stable.', '<b>Le préchauffage de l’eau domestique,</b> selon le modèle.'])
   + P('Les gammes évoluent. La soumission précise la marque et le modèle offerts, leur rendement et leurs garanties.')),
  ('cout', 'Coût et aide financière', 'Combien coûte la géothermie?',
   P('Plus cher à l’installation qu’une thermopompe à air, parce que le forage s’ajoute à la mécanique. Le prix dépend de la profondeur à forer, du type de sol, de la capacité requise et des conduits. Il n’y a pas de prix sérieux sans visite.')
   + P('Hydro-Québec offre une aide financière pour les thermopompes géothermiques admissibles. Les montants et les conditions changent : consultez le ' + EXT(LOGISVERT, 'programme LogisVert') + ' avant de signer quoi que ce soit.')
   + SOUM('Faire évaluer mon projet')),
  ], [
  ('Faut-il un grand terrain?', 'Pas nécessairement. Un forage vertical prend peu de place, mais la foreuse doit pouvoir se rendre à l’endroit prévu.'),
  ('La géothermie climatise-t-elle?', 'Oui. L’été, l’appareil retire la chaleur de la maison et la renvoie dans le sol.'),
  ('J’ai déjà un appareil Hydron Module. Pouvez-vous l’entretenir?', 'Oui. Le nom a changé, mais nous entretenons et réparons les appareils déjà installés.'),
  ('Peut-on l’utiliser avec un plancher radiant?', 'Oui, avec un appareil conçu pour chauffer de l’eau. Le plancher radiant demande une eau peu chaude, ce qui convient bien à la géothermie.'),
  FINANCEMENT_Q]),

 'guide-purificateur': (
  'Comment choisir le meilleur purificateur d’air?',
  'HEPA, charbon, CADR, bruit, entretien : les critères pour choisir un purificateur d’air efficace pour une pièce ou toute la maison, et les appareils à éviter.',
  'Choisir le meilleur purificateur d’air',
  'Le meilleur appareil est celui qui convient à la taille de la pièce et que vous laisserez fonctionner. Voici comment le trouver.', 'Conseils', [
  ('reponse', 'La réponse courte', 'Le meilleur purificateur, selon votre besoin',
   table(['Votre besoin', 'Ce qu’il faut chercher'], [
    ['Une chambre, une personne allergique', 'Appareil portatif avec <b>vrai filtre HEPA</b>, silencieux à vitesse moyenne'],
    ['Fumée de feux de forêt', 'Filtre HEPA et <b>CADR élevé pour la fumée</b>'],
    ['Odeurs', 'Filtre au <b>charbon actif</b> en plus du HEPA'],
    ['Toute la maison, avec conduits', L('purificateurs-d-air', 'Purificateur central') + ' sur le système à air pulsé'],
    ['Air vicié, buée, humidité', 'Pas un purificateur : un ' + L('echangeurs-d-air', 'échangeur d’air')]])),
  ('filtres', 'Les types de filtres', 'HEPA, charbon ou ionisation?',
   liste(['<b>Préfiltre :</b> arrête la poussière et les poils. Il protège les autres filtres.', '<b>HEPA :</b> capte au moins 99,97 % des particules de 0,3 micron, une taille particulièrement difficile à retenir. C’est la référence pour le pollen, la poussière et la fumée. Méfiez-vous des mots « type HEPA » ou « style HEPA ».', '<b>Charbon actif :</b> retient une partie des odeurs et des gaz. Un filtre mince se sature vite.', '<b>Ionisation, photocatalyse et ozone :</b> prudence. Certains de ces appareils produisent de l’ozone, un gaz irritant.'])
   + P(EXT(SC_OZONE, 'Santé Canada déconseille fortement') + ' les appareils conçus pour libérer de l’ozone dans la maison.')),
  ('cadr', 'Le CADR', 'Le CADR : le chiffre qui compte',
   P('Le CADR indique la quantité d’air propre que l’appareil fournit. Il tient compte à la fois du filtre et du débit. Un excellent filtre avec un petit ventilateur nettoie mal une grande pièce.')
   + P('La règle de ' + EXT(SC_PURIF, 'Santé Canada') + ' : le CADR pour la fumée doit égaler au moins les deux tiers de la superficie de la pièce, en pieds carrés.')
   + table(['Pièce', 'CADR minimal pour la fumée'], [['120 pi² (chambre)', '80'], ['200 pi²', 'environ 135'], ['300 pi² (salon)', '200'], ['450 pi² (aire ouverte)', '300']])
   + P('Votre plafond dépasse 8 pieds? Prenez plus puissant.')),
  ('autres', 'Bruit et entretien', 'Le bruit, l’entretien et l’emplacement',
   liste(['<b>Le bruit :</b> le CADR affiché est mesuré à la vitesse maximale, la plus bruyante. Prenez un appareil un peu trop gros et faites-le rouler à vitesse moyenne.', '<b>Le coût des filtres :</b> vérifiez leur prix et leur durée avant d’acheter. C’est la vraie dépense à long terme.', '<b>L’emplacement :</b> laissez de l’espace autour et fermez la porte de la pièce.', '<b>Les gadgets :</b> parfum, éclairage et application mobile ne nettoient pas l’air.'])),
  ('central', 'Portatif ou central', 'Purificateur portatif ou central?',
   table(['', 'Portatif', 'Central'], [['Couvre', 'Une pièce', 'Toute la maison'], ['Conduits', 'Non requis', 'Requis'], ['Installation', 'Aucune', 'Par un spécialiste'], ['Bruit', 'Dans la pièce', 'Près de la fournaise'], ['Fonctionne', 'Dès qu’on l’allume', 'Quand le ventilateur du système tourne']])
   + P('Le central est pratique si vous avez déjà des conduits. Pour une seule personne allergique, un bon portatif dans la chambre coûte moins cher et suffit souvent.')),
  ('avant', 'Avant d’acheter', 'Avant d’acheter, réglez la source',
   P('Un purificateur aide, mais il ne remplace pas les gestes de base : ne pas fumer à l’intérieur, utiliser la hotte, passer l’aspirateur régulièrement, contrôler l’humidité et changer le ' + '<a href="boutique.html">filtre de votre système</a>' + ' à temps.')),
  ], [
  ('Un purificateur d’air enlève-t-il l’humidité?', 'Non. Il retient des particules. Pour l’humidité, il faut un déshumidificateur ou une meilleure ventilation.'),
  ('Faut-il le laisser fonctionner tout le temps?', 'Idéalement, oui, quand la pièce est occupée. L’air se recharge en poussière dès que l’appareil s’arrête.'),
  ('Un purificateur d’air soigne-t-il les allergies?', 'Non. Il peut réduire les allergènes en suspension dans l’air, mais pas ceux déposés sur les tapis et la literie. Pour des symptômes persistants, consultez un professionnel de la santé.')]),

 'guide-ventilation': (
  'Quel est le meilleur système de ventilation résidentiel?',
  'VRC, VRE, ventilateur de salle de bain ou système central : le meilleur système de ventilation résidentiel selon votre maison, son étanchéité et ses conduits.',
  'Quel est le meilleur système de ventilation résidentiel?',
  'Pour la plupart des maisons du Québec, c’est un échangeur d’air avec récupération de chaleur. Reste à choisir le bon type.', 'Conseils', [
  ('reponse', 'La réponse courte', 'Le meilleur système, selon votre maison',
   table(['Votre maison', 'Le meilleur choix'], [
    ['Récente ou rénovée, bien étanche', '<b>Échangeur d’air VRC ou VRE</b>'],
    ['Humide l’hiver, buée dans les fenêtres', '<b>VRC</b>, qui évacue l’humidité'],
    ['Trop sèche l’hiver, peu d’occupants', '<b>VRE</b>, qui en conserve une partie'],
    ['Ancienne et peu étanche', 'Ventilateurs de salle de bain et hotte efficaces, puis étanchéité'],
    ['À air pulsé', 'Échangeur d’air raccordé aux conduits existants']])),
  ('confusion', 'Ventiler ou climatiser?', 'Ventiler, chauffer, climatiser : trois choses différentes',
   P('On les confond souvent. <b>Ventiler</b>, c’est remplacer l’air vicié par de l’air de l’extérieur. Une fournaise ou une ' + L('thermopompes-centrales', 'thermopompe centrale') + ' fait circuler l’air dans la maison, mais elle ne le renouvelle pas. Une thermopompe murale non plus.')
   + P('Vous pouvez donc avoir un excellent système de chauffage et un air intérieur vicié.')),
  ('types', 'Les types de systèmes', 'Les principaux systèmes de ventilation',
   table(['Système', 'Renouvelle l’air', 'Récupère la chaleur'], [
    ['Ventilateur de salle de bain et hotte', 'Oui, sur demande', 'Non'], ['VRC', 'Oui, en continu', 'Oui'], ['VRE', 'Oui, en continu', 'Oui, avec une partie de l’humidité']])
   + '<h3>Le VRC, ventilateur récupérateur de chaleur</h3>' + P('L’air vicié qui sort réchauffe l’air neuf qui entre, sans que les deux se mélangent. C’est le choix classique au Québec : il assèche la maison l’hiver.')
   + '<h3>Le VRE, ventilateur récupérateur d’énergie</h3>' + P('Même principe, mais il transfère aussi une partie de l’humidité. L’hiver, la maison reste moins sèche. L’été, il limite l’humidité qui entre, sans remplacer un déshumidificateur.')
   + '<h3>Les ventilateurs d’extraction</h3>' + P('La hotte et le ventilateur de salle de bain évacuent la vapeur là où elle se forme. Ils restent nécessaires, même avec un échangeur d’air.')),
  ('choisir', 'Comment choisir', 'Les critères pour bien choisir',
   liste(['<b>L’étanchéité :</b> plus la maison est étanche, plus la ventilation mécanique est nécessaire.', '<b>Le débit :</b> il se calcule selon la superficie et le nombre de chambres. Trop gros, l’appareil assèche la maison et gaspille de la chaleur.', '<b>L’efficacité de récupération (SRE) :</b> plus elle est élevée, moins vous perdez de chaleur.', '<b>L’équilibrage :</b> l’air qui entre doit égaler l’air qui sort. Un appareil haut de gamme mal équilibré fonctionne mal.'])
   + P('Plus de détails sur le ' + EXT(QC_VENT, 'site du gouvernement du Québec') + ' et chez ' + EXT(RN_VRC, 'Ressources naturelles Canada') + '.')),
  ('suite', 'Nos appareils', 'Faire évaluer votre maison',
   P('Nous installons les ' + L('echangeurs-d-air', 'échangeurs d’air Aldes') + ', en modèles VRC et VRE. Vous en avez déjà un? Lisez ' + L('guide-echangeur-air', 'comment bien l’utiliser hiver comme été') + '.')
   + SOUM('Demander une soumission')),
  ], [
  ('VRC ou VRE : lequel est le meilleur au Québec?', 'Les deux fonctionnent bien ici. Prenez un VRC si votre maison est plutôt humide l’hiver, un VRE si elle est plutôt sèche.'),
  ('Une thermopompe renouvelle-t-elle l’air?', 'Non. Elle chauffe, climatise et filtre l’air déjà présent dans la maison.'),
  ('Peut-on installer un échangeur d’air sans conduits de chauffage?', 'Oui. On installe alors un petit réseau de conduits réservé à la ventilation.')]),

 'purificateurs-d-air': (
  'Purificateur d’air central à Joliette',
  'Purificateurs d’air centraux Aprilaire et Carrier, filtration MERV 10 à 15 : une meilleure filtration pour toute la maison, installée à Joliette et alentour.',
  'Purificateur d’air central',
  'Il filtre l’air de toute la maison, chaque fois que votre système à air pulsé fonctionne.', 'Qualité de l’air', [
  ('role', 'À quoi ça sert', 'À quoi sert un purificateur d’air central?',
   P('Il se raccorde aux conduits, près de la fournaise ou du ventilo-convecteur. L’air de la maison y passe et le filtre retient la poussière, le pollen, les poils d’animaux et une partie des particules fines. Son filtre, plus épais que celui d’une fournaise, offre une grande surface et s’encrasse moins vite.')
   + P('Il ne fait pas entrer d’air neuf. Contre la buée, l’humidité ou l’air vicié, il faut un ' + L('echangeurs-d-air', 'échangeur d’air') + '.')),
  ('modeles', 'Nos modèles', 'Les purificateurs que nous installons',
   table(['Marque', 'Séries', 'Débit', 'Filtration'], [['Aprilaire', '1000 et 2000', '600 à 2 000 PCM', 'MERV 11 à 13'], ['Carrier', 'Comfort et Infinity', '1 200 à 1 750 PCM', 'MERV 10 à 15']])
   + P('PCM signifie « pieds cubes par minute ». L’appareil doit accepter le débit de votre système.')),
  ('merv', 'Comprendre la cote MERV', 'Quelle cote MERV choisir?',
   table(['Cote', 'Ce qu’elle retient bien'], [['MERV 8', 'Poussière, mousse, pollen'], ['MERV 11', 'En plus, une bonne partie des poussières fines et des squames d’animaux'], ['MERV 13 et plus', 'En plus, une bonne partie des particules très fines, comme celles de la fumée']])
   + P('Plus n’est pas toujours mieux. Un filtre très serré freine l’air. Si le ventilateur et les conduits ne sont pas prévus pour, le débit baisse, le confort aussi, et la thermopompe peut en souffrir. Nous mesurons avant de recommander une cote.')),
  ('entretien', 'L’entretien', 'L’entretien',
   P('Il se limite au remplacement du filtre, selon les indications du fabricant et l’état du filtre. Des animaux, un chantier ou de la fumée raccourcissent sa durée. Un filtre plein nuit au système au lieu de l’aider.')
   + '<div class="cta-ligne"><a class="btn btn-m" href="boutique.html">Voir la boutique de filtres</a><a class="btn btn-r" href="soumission.html">Demander une soumission</a></div>'),
  ], [
  ('Peut-on l’installer sans conduits?', 'Non. Avec des plinthes ou une thermopompe murale, choisissez un appareil portatif. Notre ' + L('guide-purificateur', 'guide du purificateur d’air') + ' vous aide à le choisir.'),
  ('Quelle est la différence avec le filtre de ma fournaise?', 'Un filtre mince protège surtout la fournaise. Un purificateur central utilise un filtre plus épais et plus fin, qui retient plus de particules.'),
  ('Enlève-t-il les odeurs?', 'Très peu. Un filtre à particules ne retient pas les gaz. Il faut du charbon actif ou, mieux, éliminer la source et ventiler.')]),

 'conditions-utilisation': (
  'Conditions d’utilisation du site',
  'Conditions d’utilisation du site cbedard.com : exploitant du site, droits d’auteur, marques de commerce, photos, témoins et renseignements personnels.',
  'Conditions d’utilisation',
  'Les règles qui s’appliquent à l’utilisation de ce site.', 'Informations légales', [
  ('exploitant', 'Qui exploite ce site', 'Qui exploite ce site?',
   P('Ce site est exploité par Entreprise de Réfrigération &amp; Climatisation Claude Bédard (1995) Inc, 304, boulevard de l’Industrie, Joliette (Québec) J6E 8V2. Il est publié à partir du Québec, au Canada. Les lois québécoises et canadiennes s’appliquent.')
   + P('En utilisant ce site, vous reconnaissez avoir lu et accepté ces conditions.')),
  ('droits', 'Droits d’auteur', 'Droits d’auteur et marques de commerce',
   P('Le contenu du site (textes, graphiques, images, logos, interfaces, code et mise en page) appartient à l’entreprise, à ses membres ou à ses partenaires. Il est protégé par le droit d’auteur. Vous ne pouvez pas le reproduire, le publier, le rediffuser ou le transmettre sans notre accord écrit.')
   + P('Les marques de commerce et les noms commerciaux appartiennent à l’entreprise ou à leur titulaire respectif, qui en a autorisé l’utilisation.')),
  ('photos', 'Photos et vidéos', 'Photos et vidéos',
   P('Les photos de ce site ne peuvent pas être reproduites ni utilisées. Les vidéos servent uniquement à être visionnées. Toute autre utilisation, complète ou partielle, demande une autorisation écrite.')
   + P('Pour une autorisation, écrivez à <a href="mailto:info@cbedard.com">info@cbedard.com</a>.')),
  ('renseignements', 'Renseignements personnels', 'Renseignements personnels et témoins',
   P('Nous recueillons les renseignements que vous nous donnez, par exemple dans un formulaire de soumission. Le site utilise aussi des témoins (cookies). Vous pouvez les refuser ou les effacer dans les paramètres de votre navigateur.')
   + P('Les détails se trouvent dans notre ' + L('politique-de-confidentialite', 'politique de confidentialité') + '.')
   + P('Vous pouvez demander à consulter, à corriger ou à faire retirer les renseignements que nous avons sur vous. Personne responsable : Jonathan, <a href="tel:+14507539426">450-753-9426</a>, poste 229. Pour connaître vos droits, consultez aussi la ' + EXT('https://www.cai.gouv.qc.ca/', 'Commission d’accès à l’information du Québec') + '.')),
  ], []),

 'climatisation': (
  'Climatisation à Joliette et dans Lanaudière',
  'Climatisation à Joliette et dans Lanaudière : murale, multizone, plafonnier, cassette ou centrale. Comparez les solutions et leurs prix. Soumission gratuite.',
  'Climatisation à Joliette et dans Lanaudière',
  'Vente, installation, entretien et réparation. Trouvez en deux minutes le type d’appareil qui convient à votre maison.', 'Résidentiel', [
  ('choisir', 'Trouver votre solution', 'Avez-vous des conduits?',
   P('C’est la première question. La réponse élimine la moitié des options.')
   + table(['Votre maison', 'La solution', 'Prix installé'], [
    ['Sans conduits, une aire principale', L('thermopompes-murales', 'Thermopompe murale'), '{{P_MUR}}'],
    ['Sans conduits, deux zones', L('thermopompes-multizones', 'Multizone, 2 têtes'), '{{P_MULTI_2}}'],
    ['Avec conduits', L('thermopompes-centrales', 'Thermopompe centrale') + ', 2 tonnes', '{{P_CEN_2}}'],
    ['Climatisation seulement', L('climatiseur-mural-seul', 'Climatiseur mural') + ' ou ' + L('climatiseurs-centraux', 'central'), 'Sur soumission']])
   + P('{{P_COND}}')),
  ('sans-conduits', 'Sans conduits', 'Climatiser sans conduits : murale, plafonnier ou cassette',
   liste(['<b>Murale :</b> installée en hauteur sur un mur. La plus courante et la moins chère.', '<b>Plafonnier :</b> fixé sous le plafond. Pratique quand les murs sont occupés, dans un local commercial par exemple.', '<b>Cassette :</b> encastrée dans le plafond, avec seulement la grille visible. Il faut l’espace nécessaire au-dessus.'])
   + P('Une seule murale rafraîchit bien une aire ouverte, mais mal des chambres fermées. ' + L('climatiseur-mural-thermopompe', 'Tout savoir sur le climatiseur mural') + '.')),
  ('avec-conduits', 'Avec conduits', 'Climatiser avec des conduits',
   P('Un ' + L('climatiseurs-centraux', 'climatiseur central') + ' ou une thermopompe centrale utilise vos conduits pour rafraîchir toutes les pièces desservies. L’unité extérieure est dehors, le serpentin est dans le système à air pulsé, et rien ne paraît dans les pièces.')),
  ('thermopompe', 'Climatiseur ou thermopompe', 'Climatiseur seul ou thermopompe?',
   P('Les deux climatisent de la même façon. La thermopompe chauffe en plus, au printemps, à l’automne et une bonne partie de l’hiver. C’est ce que nous installons le plus souvent, parce que l’appareil travaille toute l’année au lieu de quelques semaines.')),
  ('service', 'Entretien et réparation', 'Votre climatiseur a besoin de soins?',
   tuiles([('entretien-nettoyage-thermopompe-climatiseur-joliette', 'Entretien et nettoyage', 'Filtres, serpentins et vérification.'), ('reparation-thermopompe-climatiseur-joliette', 'Réparation', 'Il ne refroidit plus, il coule ou il gèle.'),
           ('thermopompe-installation', 'Installation', 'Le déroulement, de la visite à la mise en marche.'), ('prix-climatiseur-mural', 'Les prix en détail', 'Ce qui fait varier le prix d’un appareil mural.')])),
  ], [
  ('Quand faire installer une climatisation?', 'Au printemps ou à l’automne. Pendant une canicule, tout le monde appelle en même temps et les délais s’allongent.'),
  ('Quelle puissance me faut-il?', 'Elle dépend de la superficie, des fenêtres, de l’isolation et du nombre d’occupants. Un appareil trop puissant refroidit vite, mais déshumidifie mal.'),
  GARANTIE_Q]),

 'climatiseurs-centraux': (
  'Climatiseur central à Joliette : achat et installation',
  'Climatiseur central à Joliette : capacité en tonnes, raccordement à votre fournaise, marques offertes et comparaison avec la thermopompe. Soumission gratuite.',
  'Climatiseur central à Joliette',
  'Toute la maison au frais, sans appareil visible dans les pièces. Il vous faut des conduits en bon état.', 'Climatisation', [
  ('fonctionnement', 'Comment ça fonctionne', 'Comment fonctionne un climatiseur central?',
   P('Une unité extérieure est reliée à un serpentin installé dans votre système à air pulsé. Le ventilateur de la fournaise pousse l’air sur ce serpentin froid, puis dans les conduits. L’air est rafraîchi, déshumidifié et filtré au passage.')),
  ('thermopompe', 'Climatiseur ou thermopompe', 'Climatiseur central ou thermopompe centrale?',
   table(['', 'Climatiseur central', 'Thermopompe centrale'], [
    ['Climatise', 'Oui', 'Oui'], ['Chauffe', 'Non', 'Oui, avec un appoint par grand froid'], ['Utilisation', 'L’été', 'Presque toute l’année'], ['Conduits', 'Requis', 'Requis']])
   + P('Avant de remplacer un vieux climatiseur central, demandez aussi le prix d’une ' + L('thermopompes-centrales', 'thermopompe centrale') + '. L’installation se ressemble beaucoup, et vous réduisez aussi le chauffage. Le climatiseur seul reste logique si vous chauffez au gaz ou au bois et que vous voulez garder votre système tel quel.')),
  ('capacite', 'Quelle capacité', 'Quelle capacité choisir?',
   P('La capacité d’un climatiseur central se donne en tonnes. Une tonne égale 12 000 BTU/h.')
   + table(['Tonnes', 'BTU/h'], [['1,5', '18 000'], ['2', '24 000'], ['3', '36 000'], ['4', '48 000'], ['5', '60 000']])
   + P('Ne vous fiez pas à une règle du pouce au pied carré. L’orientation, les fenêtres, l’isolation et les conduits changent la réponse. Un appareil trop gros démarre et arrête sans cesse, et laisse la maison humide.')),
  ('marques', 'Les marques', 'Les marques que nous proposons',
   P('Nous travaillons avec Carrier, Daikin et Mitsubishi. Chez Mitsubishi, le système central Zuba est une thermopompe. Le bon modèle dépend surtout de sa compatibilité avec votre fournaise et votre serpentin.')
   + P('Comparez les appareils avec la cote <b>SEER2</b>, la norme d’essai actuelle. Un ancien chiffre SEER paraît plus élevé pour un même appareil : on ne peut pas comparer les deux.')),
  ('prix', 'Ce qui fait le prix', 'Ce qui fait varier le prix',
   liste(['La capacité et l’efficacité de l’appareil.', 'Le serpentin : à conserver ou à remplacer.', 'L’état et la dimension des conduits.', 'L’alimentation électrique et l’emplacement de l’unité extérieure.'])
   + P('Pour vous situer, une thermopompe centrale de 2 tonnes coûte {{P_CEN_2}} et une de 3 tonnes, {{P_CEN_3}}. {{P_COND}} Pour un climatiseur seul, nous vous remettons un prix après la visite.')
   + SOUM('Demander une soumission')),
  ], [
  ('Peut-on ajouter un climatiseur central à une fournaise existante?', 'Souvent, oui. Il faut l’espace pour le serpentin, un ventilateur assez puissant et des conduits de bonne dimension. Nous vérifions les trois.'),
  ('Et si je n’ai pas de conduits?', 'En ajouter dans une maison finie coûte cher. Un système mural ou multizone est presque toujours plus logique. ' + L('climatisation', 'Comparer les solutions de climatisation') + '.'),
  GARANTIE_Q, FINANCEMENT_Q]),

 'guide-echangeur-air': (
  'Échangeur d’air au Québec : utilisation et entretien',
  'Comment utiliser votre échangeur d’air au Québec : réglages d’hiver et d’été, taux d’humidité à viser, entretien des filtres et signes d’un problème.',
  'Échangeur d’air au Québec : utilisation et entretien',
  'Fenêtres embuées en janvier, maison humide en juillet, odeurs qui persistent : voici comment tirer le meilleur de votre appareil.', 'Conseils', [
  ('reponse', 'La réponse courte', 'Les bons réglages en bref',
   table(['Saison', 'Le réglage', 'À surveiller'], [
    ['Automne et hiver', 'En marche, avec un humidistat entre 30 % et 40 %', 'Buée : ventilez plus. Air trop sec : ventilez moins.'],
    ['Grand froid', 'Visez un taux un peu plus bas', 'Condensation au bas des fenêtres'],
    ['Été', 'En marche, à basse vitesse', 'Sous-sol humide : ajoutez un déshumidificateur']])
   + P('Les commandes varient d’un appareil à l’autre. Le manuel du vôtre a toujours le dernier mot.')),
  ('role', 'À quoi il sert', 'À quoi sert un échangeur d’air?',
   P('Il évacue une partie de l’air intérieur et le remplace par de l’air de l’extérieur. Ce renouvellement aide à éliminer les odeurs, certains polluants et, quand les conditions s’y prêtent, l’excès d’humidité. Il est surtout utile dans les maisons étanches, où l’air se renouvelle peu. Il complète la hotte de cuisine, sans la remplacer. ' + EXT(QC_VENT, 'Source : gouvernement du Québec') + '.')
   + liste(['<b>VRC :</b> récupère une partie de la chaleur de l’air évacué pour préchauffer l’air entrant l’hiver.', '<b>VRE :</b> transfère aussi une partie de l’humidité. Il en garde plus à l’intérieur l’hiver et en laisse entrer moins l’été.'])
   + P('Vous n’avez pas encore d’appareil? ' + L('guide-ventilation', 'Voyez quel système de ventilation convient à votre maison') + '.')),
  ('hiver', 'L’hiver', 'Comment utiliser son échangeur d’air en hiver?',
   P('Les fenêtres restent fermées, mais les douches et la cuisson continuent de produire de l’humidité. L’objectif est l’équilibre : pas assez de ventilation, et l’humidité s’accumule; trop, et l’air devient sec et le chauffage travaille plus.')
   + P('Servez-vous d’un hygromètre. ' + EXT(SC + 'maison-saine/guide.html', 'Santé Canada') + ' recommande généralement une humidité entre 30 % et 50 %. L’hiver, partez d’une plage de 30 % à 40 %. Par grand froid, il faut parfois descendre plus bas pour éviter la ' + EXT(RN_S9, 'condensation sur les fenêtres') + '.')),
  ('ete', 'L’été', 'Faut-il arrêter son échangeur d’air en été?',
   P('Non. La maison a besoin d’air neuf même quand le chauffage est arrêté. ' + EXT(RN_VRC, 'Ressources naturelles Canada') + ' recommande de laisser fonctionner les VRC et les VRE en permanence, sauf pendant l’entretien. Cela ne veut pas dire à la vitesse maximale.')
   + P('Par temps chaud et humide, ventiler plus n’assèche pas la maison, puisque l’air extérieur apporte lui-même de l’humidité. Si le sous-sol reste humide, un ' + L('humidificateurs', 'déshumidificateur') + ' ou la climatisation complète la ventilation.')),
  ('economies', 'Les économies', 'Un échangeur d’air fait-il baisser la facture?',
   P('Pas nécessairement. Il limite les pertes de chaleur liées au renouvellement de l’air, mais il consomme de l’électricité et l’air neuf doit encore être chauffé. Son intérêt est de ventiler la maison en perdant le moins de chaleur possible. ' + EXT('https://www.hydroquebec.com/residentiel/mieux-consommer/conseils/fenetres-chauffage-climatisation/echangeur-air-energy-star.html', 'Source : Hydro-Québec') + '.')),
  ('entretien', 'L’entretien', 'L’entretien de votre échangeur d’air',
   table(['Quand', 'Quoi faire'], [
    ['Tous les 1 à 3 mois', 'Vérifier les filtres, puis les nettoyer ou les remplacer selon le fabricant'],
    ['Au changement de saison', 'Dégager les prises et les sorties d’air extérieures : feuilles, neige, nids'],
    ['Selon le manuel', 'Nettoyer le noyau avec la méthode permise pour votre modèle'],
    ['Une fois par an', 'Vérifier le drain et faire l’entretien complet']])
   + P('Coupez toujours l’alimentation avant d’ouvrir l’appareil. ' + EXT(RN + 'sites/nrcan/files/oee/files/pdf/publications/HRV_FR.pdf', 'Le guide de Ressources naturelles Canada') + ' explique chaque étape. Besoin de filtres? ' + '<a href="boutique.html">Voyez notre boutique</a>.')),
  ('professionnel', 'Quand appeler', 'Quand demander l’avis d’un professionnel?',
   liste(['La condensation persiste malgré les ajustements.', 'L’air reste trop sec ou vicié.', 'L’appareil est bruyant, coule ou givre.', 'Vous avez rénové, et la maison est plus étanche qu’avant.'])
   + P('Le problème vient souvent de l’équilibrage, c’est-à-dire de la différence entre l’air qui entre et l’air qui sort. En présence d’infiltrations d’eau ou de moisissures, corrigez aussi la source. La ventilation seule ne suffit pas.')
   + '<div class="cta-ligne"><a class="btn btn-r" href="demande-service.html">Demander un service</a></div>'),
  ], [
  ('Peut-on éteindre l’échangeur d’air pendant les vacances?', 'Mieux vaut le laisser à basse vitesse, avec l’humidistat réglé. Une maison fermée accumule quand même de l’humidité.'),
  ('Pourquoi l’air qui entre est-il froid l’hiver?', 'L’appareil récupère une partie de la chaleur, pas la totalité. Un air un peu frais est normal. Un air glacial mérite une vérification.')]),
}
