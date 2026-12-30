# 15. Consignes SEO de la refonte (reçues le 2026-12-24)

Ces 14 consignes font autorité. En cas de conflit avec une note plus ancienne, c'est cette page qui gagne.

| # | Consigne | Où c'est réglé | État |
|---|---|---|---|
| 1 | Conserver les URL qui génèrent du trafic | `data/table-urls.csv` | Fait : aucune page active ne change d'adresse |
| 2 | Tableau de correspondance complet | `data/table-urls.csv` (81 anciennes, 16 nouvelles) | Fait, régénéré par `verifier_seo.py` |
| 3 | Redirections 301 individuelles | `wordpress/redirections.csv` (importation dans l'extension Redirection) | Prêt : 7, en un seul saut |
| 4 | Garder et actualiser les articles | `data/contenu-actuel/` | 3 articles réécrits; 4 à actualiser |
| 5 | Pages distinctes installation, réparation, entretien | `/services/installation-…`, `/reparation-…`, `/entretien-…` | Fait |
| 6 | Référencement local par municipalité | Section « Pages par municipalité » ci-dessous | Architecture prévue, aucune page créée |
| 7 | Titre, description, canonique, H1 par page | Yoast dans WordPress; valeurs de départ dans le tableau | Fait pour les 30 pages maquettées |
| 8 | Données structurées | HVACBusiness partout, BreadcrumbList partout sauf l'accueil, Article sur les guides | Fait |
| 9 | Vitesse mobile | Section « Vitesse » | Seuils respectés sur les maquettes; à reprendre dans WordPress |
| 10 | Sitemap XML et robots.txt | Yoast (`/sitemap_index.xml`) et `wordpress/robots.txt` | Prêt |
| 11 | Développement non indexé | `wordpress/bedard-refonte.php` | Prêt : se lève seul sur cbedard.com |
| 12 | Garder Search Console, Analytics, conversions | Conteneur Tag Manager actuel, voir `18-suivi-et-seo-repris.md` | Essayé au complet en local. À revérifier le jour du lancement |
| 13 | Provenance vers le CRM | `wordpress/provenance.js` | Site prêt; petite modification du CRM à appliquer |
| 14 | Aucune suppression sans validation | Règle ci-dessous | En vigueur |

## Règle de suppression
Aucune page n'est supprimée, fusionnée, redirigée ou mise en `noindex` sans que l'historique (clics, affichages, liens externes du tableau) ait été montré au propriétaire **et approuvé par écrit**. Cela vaut aussi pour le regroupement des fiches de filtres proposé dans `10-fiches-filtres.md` : ce n'est qu'une proposition.

## Pages existantes sans nouvelle version (bloquant pour le lancement)
13 pages, 184 clics sur 4 936 en 16 mois (4 %). Au départ, le 2026-12-24 : 16 pages et 613 clics. Les « ébauches » du site de test sont vides : les publier effacerait du contenu qui se classe. Au lancement, chacune a sa nouvelle version **ou** garde son texte actuel dans le nouveau gabarit.

Fait le 2026-12-27 : humidificateur, services, chauffage.
Ordre de travail pour la suite, par clics : types de chauffage (34), planchers radiants (33), humidificateurs (27), fournaises (26), géothermie (23), purificateur (article, 18), ventilation (13), purificateurs (5), conditions (3), climatisation (2), climatiseur central, échangeur d'air (article) et blogue.

**À corriger sur le site en ligne sans attendre la refonte** : l'article `/tout-savoir-sur-differents-types-systemes-chauffage/` contient deux notes internes publiées par erreur (« J'ajoute une section unité murale ci-dessous », « donc je crois qu'il faudrait l'enlever »).

Le texte actuel de chaque page (relevé du 2026-12-24) est dans `data/contenu-actuel/`. La page Avis n'y est pas : elle contient des noms de clients et ce dépôt est public.

## Pages par municipalité
- Adresse : `/secteurs-desservis/` (page mère), puis `/secteurs-desservis/<ville>/`.
- Joliette n'a pas de page de secteur : les pages de services la visent déjà.
- Une page n'est créée que si elle contient au moins trois éléments propres à la ville : réalisation avec photo, avis d'un client du secteur, type de maisons ou de chauffage courant, délai de déplacement, question reçue de clients du coin. Changer seulement le nom de la ville est interdit : Google traite ces pages comme des pages satellites.
- Premières candidates selon la Search Console (affichages sur 16 mois, export limité à 1 000 requêtes) : Mascouche (2 970), Notre-Dame-des-Prairies (2 582), Lanoraie (1 738), Lavaltrie (1 644), Saint-Félix-de-Valois (655).
- Commencer après le contrôle à 90 jours, deux ou trois pages à la fois.

## Vitesse (téléphone simulé, 1,6 Mbit/s, processeur ralenti 4 fois)
Seuils de Google : LCP 2,5 s ou moins, CLS 0,1 ou moins. Mesures sur les maquettes, pas sur WordPress.

| Page | LCP avant | LCP après | CLS avant | CLS après |
|---|---|---|---|---|
| Accueil | 1,7 s | 1,7 s | 0,004 | 0,009 |
| Soumission | 4,2 s | 1,5 s | 0,030 | 0,000 |
| Contact | 3,0 s | 0,8 s | 0,002 | 0,001 |
| Thermopompes murales | 0,9 s | 0,7 s | 0,113 | 0,000 |
| Article prix | 1,6 s | 1,6 s | 0,016 | 0,002 |

À reprendre dans WordPress : photos du menu en `loading="lazy"`, photo d'en-tête allégée sous 640 px, polices de secours de même largeur (« Repli titre », « Repli texte », à remesurer avec Ballinger), police auto-hébergée et préchargée, WooCommerce chargé seulement dans la boutique. L'INP se mesure sur le vrai site.

## Développement et lancement
- Copier `bedard-refonte.php` et `provenance.js` dans `wp-content/mu-plugins/`. Tout domaine autre que cbedard.com envoie `X-Robots-Tag: noindex, nofollow`.
- Protéger aussi la préproduction par mot de passe. Ne pas la bloquer dans robots.txt : Google ne verrait pas le `noindex`.
- Au lancement : vider le cache LiteSpeed, puis vérifier l'en-tête de l'accueil. Une alerte rouge s'affiche dans WordPress si la case « ne pas indexer » est restée cochée.
- Le robots.txt actuel bloque `/wp-content/` avec des exceptions pour des outils disparus (NitroPack). Le nouveau ne bloque que `/wp-admin/`. Panier, commande et compte restent en `noindex` et hors sitemap, sans blocage robots.txt.

## Provenance des demandes
- Champs : `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`, `gclid`, `page_arrivee`, `referent` (domaine seulement), `page_formulaire`.
- Sans accord « Cookies tiers » : seule `page_formulaire` est transmise, rien n'est gardé dans le navigateur. Accord retiré : tout est effacé.
- Accord donné en cours de visite : page d'arrivée laissée vide plutôt que fausse.
- À mentionner dans la politique de confidentialité et à faire valider par le responsable de la protection des renseignements personnels.
- **Ne pas recréer le formulaire de soumission** : le lien avec le CRM dépend de son numéro et des noms de ses champs. Garder le même formulaire Contact Form 7, ou adapter le lien et refaire un essai complet.
- Les formulaires rapides des autres pages doivent aussi atteindre le CRM; aujourd'hui, seul le formulaire de soumission y est branché.

## Contrôle automatique
`sh maquettes/construire.sh` finit par `verifier_seo.py` : titres, descriptions, H1, canoniques, doublons, données structurées, liens internes, redirections. Il arrête avec une erreur si une règle est brisée.
