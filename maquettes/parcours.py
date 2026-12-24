"""Pages de conseil et de parcours : choix du système, prix, financement, entretien commercial, demande de service, entreprise.

Idées de pages proposées par ChatGPT, développées ici pour qu'elles répondent vraiment à la question du visiteur.
Les prix viennent de prix.py. Les faits sur l'entreprise viennent du site actuel et des confirmations de Bédard (décembre 2026).
"""
import json, re
import prix

URLS = {
 'choisir': '/thermopompe-murale-ou-centrale/', 'guide-remplacer-thermopompe': '/remplacer-thermopompe-a-quel-prix/',
 'financement': '/financement/', 'contrats': '/entretien-preventif-commercial/', 'demande-service': '/demande-service/',
 'bedard': '/entreprise/', 'qualite-de-l-air': '/produits/qualite-de-lair/',
}
CSS = '''
.bp-grid{display:grid;grid-template-columns:1.15fr 1fr;gap:1.1rem;margin:1.6rem 0 1.4rem}
.bp-card{background:#fff;border:1px solid #dbe6ea;border-radius:1.4rem;overflow:hidden}
.bp-large{grid-row:span 2}
.bp-card>a,.prose .bp-card>a{display:flex;justify-content:space-between;padding:1rem 1.5rem;background:var(--marine);color:#fff;font-weight:700;font-size:1.12rem;text-decoration:none}
.bp-card>a span{color:var(--cyan)}
.bp-card dl{margin:0;padding:.3rem 1.5rem}
.bp-card dl div{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:.95rem 0;border-bottom:1px solid #e5ecee}
.bp-card dl div:last-child{border-bottom:0}
.bp-large dl div{padding:1.32rem 0}
.bp-card dt{color:var(--doux)}
.bp-card dd{margin:0;font-weight:700;color:var(--marine);white-space:nowrap}
.prose .cta-ligne{display:flex;flex-wrap:wrap;gap:.8rem;margin:1.8rem 0}
.prose .cta-ligne a.btn{color:#fff}
.prose .cta-ligne a.btn-m{color:#fff}
.prose .frise-c{display:grid;gap:0;margin:1.4rem 0 2rem;padding:0;list-style:none}
.prose .frise-c li{display:grid;grid-template-columns:5.2rem 1fr;gap:1.2rem;padding:1.05rem 0;border-top:1px solid #dbe6ea}
.prose .frise-c li>b{font-family:var(--font-titre);font-size:1.7rem;line-height:1.1;color:var(--bleu)}
@media (max-width:820px){.bp-grid{grid-template-columns:1fr}.bp-large dl div{padding:.95rem 0}}
@media (max-width:1100px){.art-layout .cote{order:1}}
@media (max-width:640px){.prose .compar{table-layout:fixed}.prose .compar th,.prose .compar td{padding:.75rem .5rem;font-size:.82rem;line-height:1.35;overflow-wrap:break-word;hyphens:auto}.prose h2{overflow-wrap:break-word}}
@media (max-width:420px){.bp-card dl{padding:.3rem 1.1rem}.bp-card dd{font-size:.95rem}}
'''
L = lambda page, texte: f'<a href="{page}.html">{texte}</a>'
P = '<p>{}</p>'.format

def table(entete, lignes):
    return ('<table class="compar"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in entete) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<{"th" if i == 0 else "td"}>{c}</{"th" if i == 0 else "td"}>' for i, c in enumerate(l)) + '</tr>' for l in lignes) + '</tbody></table>')
def liste(items): return '<ul class="liste-check">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

GARANTIE_Q = ('Quelle garantie couvre la main-d’œuvre?', '{{G_MO}} Votre soumission précise les durées, pièces et main-d’œuvre, pour le modèle choisi.')
FINANCEMENT_Q = ('Puis-je financer mon installation?', 'Oui. Nous offrons du financement avec Financeit, sous réserve d’approbation. Mentionnez-le au moment de la soumission.')

# clé : titre SEO, description, h1, chapeau, pastille, sections [(ancre, titre court, titre, html)], FAQ
# guides balisés Article : (date de publication d'origine, dernière mise à jour)
ARTICLES = {'guide-remplacer-thermopompe': ('2022-11-15', '2026-12-24'), 'choisir': (None, '2026-12-24')}
PAGES = {
 'guide-remplacer-thermopompe': (
  'Remplacer une thermopompe : à quel prix? Murale et centrale',
  'Prix pour remplacer une thermopompe murale, multizone ou centrale, installation standard incluse. Facteurs de coût et signes qu’il est temps de remplacer.',
  'Remplacer sa thermopompe : à quel prix?',
  'Nos fourchettes de prix par capacité, ce qui les fait varier et les signes qu’il est temps de remplacer votre appareil.', 'Guide de prix', [
  ('prix', 'Les prix', 'Combien coûte le remplacement d’une thermopompe?',
   '<p>Le prix d’un remplacement est en général le même que celui d’une première installation. Voici nos fourchettes, selon le type d’appareil et sa capacité.</p>@@PRIX@@<p><b>{{P_COND}}</b> Le modèle choisi, la distance entre les unités et les travaux électriques font varier le prix à l’intérieur de chaque fourchette.</p>'),
  ('signes', 'Les signes à surveiller', 'Est-il temps de remplacer votre thermopompe?',
   P('Une panne ne veut pas toujours dire qu’il faut changer d’appareil. Le remplacement devient une option sérieuse quand plusieurs de ces signes s’accumulent :')
   + liste(['Votre maison se réchauffe ou se refroidit moins bien qu’avant.', 'Les réparations reviennent d’une saison à l’autre.', 'La facture d’électricité monte sans que vos habitudes aient changé.', 'L’appareil fait plus de bruit ou s’arrête et redémarre souvent.', 'Les pièces de rechange sont difficiles à trouver pour votre modèle.'])
   + P('Vous hésitez? Faites d’abord évaluer l’appareil par notre ' + L('reparation-thermopompe-climatiseur-joliette', 'service de réparation') + '. Si une réparation simple suffit, c’est souvent le meilleur choix.')),
  ('facteurs', 'Ce qui fait varier le prix', 'Les facteurs qui influencent le prix du remplacement',
   '<h3>1. Le type de thermopompe</h3>' + P('C’est le facteur qui pèse le plus. Une ' + L('thermopompes-murales', 'thermopompe murale') + ' (climatiseur mural) n’utilise pas de conduits. Une ' + L('thermopompes-multizones', 'multizone') + ' relie plusieurs unités intérieures à une seule unité extérieure. Une ' + L('thermopompes-centrales', 'thermopompe centrale') + ' se raccorde aux conduits de la maison. La ' + L('geothermie', 'géothermie') + ' puise la chaleur dans le sol et demande un investissement plus élevé.')
   + '<h3>2. La superficie et l’isolation</h3>' + P('Plus l’espace à chauffer et à climatiser est grand, plus la capacité nécessaire augmente, et le prix avec elle. L’isolation, les fenêtres et la hauteur des plafonds comptent aussi. Reprendre la même capacité que l’ancien appareil n’est pas toujours le bon choix : nous refaisons le calcul.')
   + '<h3>3. L’installation</h3>' + P('Des conduits à ajouter ou à modifier, un panneau électrique à mettre à jour, un mur à percer ou une longue distance entre les unités ajoutent du temps et du matériel.')
   + '<h3>4. L’efficacité énergétique</h3>' + P('Les cotes SEER2 (climatisation) et HSPF2 (chauffage) mesurent le rendement sur une saison. Un appareil plus efficace coûte plus cher à l’achat, mais consomme moins. Au Québec, regardez surtout le rendement en chauffage par temps froid.')
   + '<h3>5. Les options</h3>' + P('Contrôle par Wi-Fi, thermostat intelligent ou filtration améliorée : ces ajouts font monter le prix de départ.')),
  ('reutiliser', 'Ce qu’on peut garder', 'Que peut-on réutiliser de l’ancien système?',
   P('<b>Pour une murale</b>, nous vérifions l’emplacement des unités, le circuit électrique et l’état de la tuyauterie. Le réfrigérant des nouveaux modèles peut être différent de celui de votre appareil actuel, ce qui décide souvent si la tuyauterie peut rester.')
   + P('<b>Pour une centrale</b>, nous évaluons aussi les conduits, le serpentin et la compatibilité de la fournaise. Garder une fournaise en bon état peut réduire la facture. Demandez que la soumission précise ce qui est conservé et ce qui est remplacé.')),
  ('budget', 'Financement et subventions', 'Financement, garantie et subventions',
   P('Nous offrons du ' + L('financement', 'financement avec Financeit') + ', sous réserve d’approbation. {{G_MO}}')
   + P('Des programmes d’aide peuvent aussi s’appliquer. Leurs conditions changent souvent : nous vérifions avec vous ceux qui concernent votre projet avant que vous signiez.')),
  ], [
  ('Combien coûte le remplacement d’une thermopompe murale?', 'Comptez {{P_MUR}}, selon la capacité ({{P_MUR_LISTE}}). {{P_COND}}'),
  ('Combien coûte le remplacement d’une thermopompe centrale?', 'Comptez {{P_CEN_2}} pour 2 tonnes et {{P_CEN_3}} pour 3 tonnes. {{P_COND}}'),
  ('Vaut-il mieux réparer ou remplacer?', 'Cela dépend de l’âge de l’appareil, du coût de la réparation et de la disponibilité des pièces. Un technicien évalue l’appareil, puis nous vous présentons les deux options.'),
  ('Peut-on remplacer un climatiseur central par une thermopompe?', 'Souvent, oui, si les conduits et la fournaise sont compatibles. Vous gardez la climatisation et vous ajoutez un chauffage efficace pour une bonne partie de l’année.')]),

 'choisir': (
  'Thermopompe murale ou centrale : laquelle choisir?',
  'Murale, multizone ou centrale? Comparez les thermopompes selon vos conduits, vos pièces et votre budget, avec les prix installés à Joliette.',
  'Thermopompe murale, multizone ou centrale?',
  'La réponse dépend surtout d’une chose : votre maison a-t-elle des conduits de ventilation?', 'Bien choisir', [
  ('comparer', 'Comparer en un coup d’œil', 'Les trois systèmes en un coup d’œil',
   table(['', 'Murale', 'Multizone', 'Centrale'], [
    ['Conduits', 'Non requis', 'Non requis', 'Requis'],
    ['Idéale pour', 'Une aire ouverte', 'Plusieurs pièces fermées ou étages', 'Toute la maison'],
    ['Contrôle', 'Une zone', 'Une température par zone', 'Un thermostat central'],
    ['Prix installé', '{{P_MUR}}', 'À partir de 2 têtes : {{P_MULTI_2}}', '2 tonnes : {{P_CEN_2}}']])
   + P('{{P_COND}} ' + L('guide-remplacer-thermopompe', 'Voir les prix par capacité') + '.')),
  ('sans-conduits', 'Maison sans conduits', 'Vous chauffez avec des plinthes électriques',
   P('Une ' + L('thermopompes-murales', 'thermopompe murale') + ', qu’on appelle aussi climatiseur mural, s’installe sans conduits. Elle convient bien à une aire ouverte : cuisine, salle à manger et salon. Vos plinthes restent en place et prennent le relais dans les pièces fermées ou par grand froid.')
   + P('L’air circule mal quand les portes des chambres sont fermées. Pour des chambres ou un sous-sol aménagé, regardez plutôt un ' + L('thermopompes-multizones', 'système multizone') + ' : une unité extérieure, plusieurs unités intérieures et une température réglée dans chaque zone.')),
  ('avec-conduits', 'Maison avec conduits', 'Votre maison est chauffée à air pulsé',
   P('Une ' + L('thermopompes-centrales', 'thermopompe centrale') + ' utilise les conduits déjà en place pour chauffer et climatiser toutes les pièces. Elle travaille avec votre fournaise, qui prend le relais quand il fait très froid.')
   + P('Avant de choisir, il faut vérifier le débit d’air des conduits et la compatibilité de la fournaise. C’est ce que notre conseiller regarde pendant la visite.')),
  ('visite', 'Préparer la visite', 'Quoi noter avant votre soumission',
   liste(['Les pièces difficiles à chauffer l’hiver ou trop chaudes l’été.', 'Votre système actuel et son âge.', 'L’endroit où vous aimeriez placer l’unité intérieure et l’unité extérieure.', 'Une photo de votre panneau électrique.'])
   + P('Ces informations accélèrent la soumission. ' + L('thermopompe-installation', 'Voir comment se déroule l’installation') + '.')),
  ], [
  ('Une thermopompe murale suffit-elle pour toute la maison?', 'Dans un plain-pied à aire ouverte, elle peut couvrir une bonne partie de l’espace. Les pièces fermées demandent souvent une deuxième zone ou un chauffage d’appoint.'),
  ('Peut-on installer une centrale sans conduits existants?', 'Oui, mais il faut ajouter un réseau de conduits, ce qui augmente le coût et les travaux. Dans ce cas, comparez aussi un système multizone.'),
  FINANCEMENT_Q]),

 'financement': (
  'Financement et garanties d’une thermopompe',
  'Financement avec Financeit, garanties pièces et main-d’œuvre, subventions : ce qu’il faut vérifier avant de choisir votre thermopompe à Joliette.',
  'Financement et garanties',
  'Répartissez le coût de votre installation et sachez exactement ce qui est couvert.', 'Votre budget', [
  ('financeit', 'Financement', 'Financement avec Financeit',
   P('Vous préférez étaler le coût de votre thermopompe? Nous offrons du financement avec Financeit, sous réserve d’approbation.')
   + liste(['Dites à votre conseiller que le financement vous intéresse.', 'Il prépare votre soumission et vous présente les options offertes.', 'Vous remplissez la demande, puis Financeit vous donne sa réponse.', 'Une fois la demande approuvée, nous planifions l’installation.'])
   + P('Avant d’accepter, comparez la durée, le taux et le coût total. Pour estimer votre budget, consultez nos ' + L('guide-remplacer-thermopompe', 'prix par type de thermopompe') + '.')),
  ('garantie', 'Garanties', 'Pièces et main-d’œuvre : deux garanties différentes',
   P('La garantie sur les <b>pièces</b> vient du fabricant. Elle couvre le remplacement d’un composant défectueux. La garantie sur la <b>main-d’œuvre</b> couvre le travail du technicien qui fait la réparation.')
   + P('{{G_MO}}. Avant de signer, vérifiez ces points :')
   + liste(['La durée pour les pièces, pour le compresseur et pour la main-d’œuvre.', 'Si l’appareil doit être enregistré, et par qui.', 'L’entretien exigé pour garder la garantie en vigueur.', 'Si la garantie suit la maison quand vous la vendez.'])),
  ('aide', 'Subventions', 'Subventions pour une thermopompe',
   P('L’admissibilité dépend du bâtiment, du modèle exact et de la date des travaux. Les programmes changent souvent, alors nous vérifions avec vous ceux qui sont en vigueur au moment de la soumission.')
   + P('Un conseil : demandez les numéros de modèle exacts des unités intérieure et extérieure, et attendez la confirmation du programme avant de compter sur le montant.')),
  ], [FINANCEMENT_Q, GARANTIE_Q,
  ('Les prix affichés tiennent-ils compte des subventions?', 'Non. Nos fourchettes sont avant taxes et sans déduction des subventions. Une aide financière vient donc réduire le montant final.')]),

 'contrats': (
  'Entretien préventif commercial à Joliette (CVC)',
  'Entretien préventif de vos systèmes de ventilation, climatisation et réfrigération commerciales à Joliette et dans Lanaudière. Demandez une soumission.',
  'Entretien préventif commercial',
  'Des visites planifiées selon vos équipements et vos heures d’activité, pour éviter les pannes au pire moment.', 'Commerces et bâtiments', [
  ('pourquoi', 'Pourquoi un contrat', 'Pourquoi planifier l’entretien?',
   P('Un filtre encrassé ou une courroie usée ne coûte pas cher à changer. La même négligence peut arrêter un système de ventilation ou une chambre froide en pleine journée. L’entretien préventif sert à trouver ces problèmes avant qu’ils arrêtent vos activités.')
   + liste(['Moins d’arrêts imprévus.', 'Une consommation d’énergie mieux contrôlée.', 'Des équipements qui durent plus longtemps.', 'Des dépenses plus faciles à prévoir.'])),
  ('equipements', 'Équipements', 'Quels équipements faut-il suivre?',
   P('Nous établissons d’abord la liste de vos appareils, avec leur emplacement, leur modèle et les problèmes récurrents :')
   + liste([L('ventilation-commerciale-joliette', 'Ventilation') + ' et unités de toit', 'Climatisation et chauffage', L('refrigeration-commerciale-joliette', 'Réfrigération commerciale'), 'Conduits et composants de ' + L('ferblanterie-joliette', 'ferblanterie')])),
  ('calendrier', 'Calendrier', 'Un calendrier adapté à votre bâtiment',
   P('Une épicerie, une école et un immeuble de bureaux n’ont pas les mêmes contraintes. Nous tenons compte de vos heures d’accès, de vos périodes de pointe et des appareils qui ne peuvent pas s’arrêter pour fixer la fréquence des visites.')),
  ('demande', 'Votre demande', 'Ce qu’il nous faut pour préparer votre soumission',
   liste(['L’adresse et le type de bâtiment.', 'Le nombre d’appareils et, si possible, leurs modèles.', 'Les heures où nous pouvons intervenir.', 'Le nom de la personne responsable sur place.'])
   + '<div class="cta-ligne"><a class="btn btn-r" href="commercial.html#soumission">Demander une soumission commerciale</a></div>'),
  ], [
  ('À quelle fréquence faut-il entretenir un système commercial?', 'Cela dépend de l’équipement, de son utilisation et de l’environnement. Nous proposons un calendrier après avoir vu votre installation.'),
  ('Entretenez-vous des appareils que vous n’avez pas installés?', 'Nous évaluons chaque demande. Envoyez-nous la liste de vos appareils avec leur marque et leur modèle.'),
  ('Que faire en cas de panne entre deux visites?', 'Appelez-nous au 450-753-9426. Le service d’urgence est offert 24 heures sur 24.')]),

 'demande-service': (
  'Demander un service : réparation ou entretien',
  'Thermopompe en panne, entretien à planifier ou question sur votre appareil? Joignez la bonne équipe chez Bédard, à Joliette. Urgence 24 h.',
  'Demander un service',
  'Votre appareil est déjà installé? Voici comment joindre la bonne équipe du premier coup.', 'Service à la clientèle', [
  ('urgence', 'Panne urgente', 'Panne urgente : appelez-nous',
   P('Plus de chauffage en plein hiver ou un équipement commercial arrêté? N’écrivez pas, appelez. Le service d’urgence répond 24 heures sur 24, 7 jours sur 7.')
   + '<div class="cta-ligne"><a class="btn btn-r" href="tel:+14507539426">450-753-9426</a></div>'),
  ('verifier', 'À vérifier d’abord', 'Trois choses à vérifier avant d’appeler',
   liste(['Le disjoncteur de l’appareil dans votre panneau électrique.', 'Le mode et la température choisis sur la télécommande ou le thermostat, et l’état des piles.', 'Le filtre : un filtre très sale peut empêcher l’air de circuler.'])
   + P('Si l’unité extérieure est couverte de neige ou de glace, dégagez la neige autour sans frapper la glace, puis appelez-nous. N’ouvrez pas l’appareil.')),
  ('reparation', 'Réparation ou entretien', 'Réparation ou entretien à planifier',
   P('Pour que nous puissions vous répondre plus vite, ayez en main :')
   + liste(['La marque et le modèle de l’appareil.', 'Le code d’erreur affiché, s’il y en a un.', 'Votre municipalité.', 'Une description du problème et le moment où il a commencé.'])
   + P('Voyez aussi nos services de ' + L('reparation-thermopompe-climatiseur-joliette', 'réparation') + ' et d’' + L('entretien-nettoyage-thermopompe-climatiseur-joliette', 'entretien et nettoyage') + '.')
   + '<div class="cta-ligne"><a class="btn btn-m" href="contact-climatisation-joliette.html">Écrire au service</a></div>'),
  ('commerce', 'Commerces et immeubles', 'Vous gérez un commerce ou un immeuble?',
   P('Pour plusieurs appareils, un ' + L('contrats', 'contrat d’entretien préventif') + ' est souvent plus simple que des appels à la pièce.')),
  ], []),

 'bedard': (
  'Bédard Performance thermique : à Joliette depuis 1983',
  'Plus de 65 employés, de la vente à l’entretien, sans sous-traitance. L’histoire, les licences et les marques de Bédard, à Joliette depuis 1983.',
  'Bédard, à Joliette depuis 1983',
  'Plus de 65 employés au service des maisons, des commerces et des institutions de Lanaudière.', 'Notre entreprise', [
  ('equipe', 'Notre équipe', 'Une seule équipe, du premier appel à l’entretien',
   P('Frigoristes, ferblantiers, dessinateurs, chargés de projets, magasiniers et personnel administratif : plus de 65 personnes travaillent chez Bédard. <b>Nos propres employés réalisent les installations, sans sous-traitance.</b> Vous savez donc qui entre chez vous et qui appeler après les travaux.')
   + P('Vous aimeriez vous joindre à nous? ' + L('carrieres', 'Voir les postes ouverts') + '.')),
  ('histoire', 'Notre histoire', 'Plus de 40 ans dans Lanaudière',
   '<ul class="frise-c"><li><b>1983</b><span>L’entreprise devient concessionnaire exclusif des produits Carrier pour Lanaudière.</span></li><li><b>2005</b><span>Elle est recommandée par CAA-Québec.</span></li><li><b>2006</b><span>Acquisition de Service de chauffage Harnois.</span></li><li><b>2009</b><span>Elle devient concessionnaire agréé des produits Mitsubishi.</span></li><li><b>2012</b><span>Déménagement au 304, boulevard de l’Industrie, dans des locaux construits pour l’entreprise.</span></li><li><b>2026</b><span>Plus de 65 employés, et une nouvelle image : Bédard Performance thermique.</span></li></ul>'),
  ('licences', 'Licences et affiliations', 'Licences et affiliations',
   liste(['Licence RBQ 2163-6048-78', 'Partenaire CAA-Québec', 'Accréditation Novoclimat'])),
  ('marques', 'Nos marques', 'Les marques que nous installons',
   P('Nous installons des thermopompes Mitsubishi Electric, Daikin et Carrier, des échangeurs d’air Aldes et des produits de chauffage Stelpro. Travailler avec plusieurs fabricants nous permet de choisir l’appareil selon votre maison, et non l’inverse.')
   + P(L('choisir', 'Comparer les types de thermopompes') + ' ou ' + L('avis', 'lire les avis de nos clients') + '.')),
  ], []),

 'qualite-de-l-air': (
  'Qualité de l’air et ventilation résidentielle à Joliette',
  'Échangeur d’air, purificateur, humidificateur ou filtre? Trouvez la bonne solution pour la qualité de l’air de votre maison dans Lanaudière.',
  'Ventilation et qualité de l’air',
  'Air vicié, trop sec, trop humide ou poussiéreux : chaque problème a sa solution.', 'Résidentiel', [
  ('solutions', 'Quelle solution choisir', 'Partez du problème, pas de l’appareil',
   table(['Ce que vous remarquez', 'La solution à regarder'], [
    ['Buée dans les fenêtres l’hiver, odeurs qui restent', L('echangeurs-d-air', 'Échangeur d’air')],
    ['Poussière, pollen, particules', L('purificateurs-d-air', 'Purificateur d’air') + ' ou meilleur filtre'],
    ['Air sec, peau et gorge irritées l’hiver', L('guide-humidificateur', 'Humidificateur')],
    ['Sous-sol humide l’été', 'Déshumidificateur']])),
  ('renouveler', 'Renouveler l’air', 'Renouveler l’air avec un échangeur d’air',
   P('Une maison bien isolée garde sa chaleur, mais aussi son air vicié. L’échangeur d’air évacue cet air et le remplace par de l’air extérieur, en récupérant une partie de la chaleur. Nous installons les ' + L('echangeurs-d-air', 'échangeurs d’air Aldes') + ', en modèles VRC et VRE.')),
  ('filtrer', 'Filtrer l’air', 'Filtrer l’air qui circule déjà',
   P('Un filtre ou un ' + L('purificateurs-d-air', 'purificateur') + ' retient les particules, mais n’apporte pas d’air neuf. Les deux solutions se complètent. Pour commander le bon filtre, relevez les dimensions inscrites sur le cadre du filtre actuel et le modèle de votre appareil.')
   + '<div class="cta-ligne"><a class="btn btn-m" href="boutique.html">Voir la boutique de filtres</a></div>'),
  ('humidite', 'Contrôler l’humidité', 'Garder un bon taux d’humidité',
   P('Trop sec, l’air irrite la gorge et fait craquer le bois. Trop humide, il favorise la condensation et la moisissure. Un humidificateur central se raccorde à un système à air pulsé; un appareil portatif traite une seule pièce. ' + L('guide-humidificateur', 'Lire notre guide sur les humidificateurs') + '.')),
  ], []),
}

FORM = '''<form class="devis-carte mini reveal d1" id="soumission" action="#" onsubmit="return false"><h2>Soumission rapide</h2><p class="sous">Un spécialiste vous rappelle rapidement.</p>
<div class="champ"><label for="nom">Nom</label><input id="nom" autocomplete="name" placeholder="Votre nom"></div><div class="champ"><label for="tel">Téléphone</label><input id="tel" type="tel" autocomplete="tel" placeholder="450 000-0000"></div>
<button class="btn btn-r" type="submit">Être rappelé</button><p class="note">Urgence? <a href="tel:+14507539426">Appelez le 450-753-9426</a></p></form>'''

def generer(shell, hero, final):
    """Renvoie (nom de fichier, html) pour chaque page."""
    for cle, (titre, desc, h1, chapeau, badge, sections, faq) in PAGES.items():
        assert len(titre) <= 60 and len(desc) <= 160, (cle, len(titre), len(desc))
        art = ''.join(f'<h2 id="{a}"' + (' style="margin-top:0"' if i == 0 else '') + f'>{t}</h2>{c}' for i, (a, _, t, c) in enumerate(sections))
        toc = ''.join(f'<a href="#{a}">{c}</a>' for a, c, _, _ in sections)
        if faq:
            art += '<div class="faq-art" id="faq"><h2>Questions fréquentes</h2>' + ''.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q, r in faq) + '</div>'
            toc += '<a href="#faq">Questions fréquentes</a>'
        body = (hero(h1, chapeau, badge, h1) + f'<section class="art-section"><div class="wrap art-layout"><article class="prose">{art}</article>'
                f'<aside class="cote"><nav class="toc" aria-label="Dans cette page"><b>Dans cette page</b>{toc}</nav>{FORM}</aside></div></section>\n' + final)
        html = shell('@@TITRE@@', desc, body.replace('@@PRIX@@', prix.grille()))
        canon = 'https://cbedard.com' + URLS[cle]
        graphe = [{'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Accueil', 'item': 'https://cbedard.com/'}, {'@type': 'ListItem', 'position': 2, 'name': h1}]}]
        if cle in ARTICLES:
            pub, maj = ARTICLES[cle]
            graphe.append({'@type': 'Article', '@id': canon + '#article', 'headline': h1, 'description': desc, **({'datePublished': pub} if pub else {}), 'dateModified': maj, 'inLanguage': 'fr-CA',
                           'author': {'@id': 'https://cbedard.com/#entreprise'}, 'publisher': {'@id': 'https://cbedard.com/#entreprise'}, 'mainEntityOfPage': canon})
        if faq: graphe.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', prix.remplir(r))}} for q, r in faq]})
        ld = json.dumps({'@context': 'https://schema.org', '@graph': graphe}, ensure_ascii=False)
        for a, b in [('<title>@@TITRE@@ | Bédard</title>', f'<title>{titre + " | Bédard" if len(titre) <= 51 and "Bédard" not in titre else titre}</title>'),
                     ('<meta name="robots" content="noindex">', f'<link rel="canonical" href="{canon}">'),
                     ('</head>', f'<style>{CSS}</style><script type="application/ld+json">{ld}</script></head>')]:
            assert a in html, (cle, a); html = html.replace(a, b, 1)
        yield cle + '.html', html
