# Installer le nouveau site WordPress

À faire d'abord sur une **copie de test** du site, jamais directement sur cbedard.com. Durée : environ 30 minutes.

## 1. Avoir une copie de test
Demander à l'hébergeur : « Créez une copie complète (staging) de cbedard.com, avec la base de données. Ne changez rien au site public. » Lui demander aussi une sauvegarde complète.

## 2. Désactiver l'envoi réel pendant les essais
Sur la copie seulement :
- Contact > formulaire de soumission > Courriel : mettre votre propre adresse comme destinataire.
- Désactiver l'extrait qui envoie les demandes au CRM, sinon les essais y créeront de fausses demandes.

## 3. Installer le thème
Apparence > Thèmes > Ajouter > Téléverser : choisir `bedard-performance.zip`, puis **Activer**. Garder pour l'instant Elementor, WooCommerce, Contact Form 7 et Yoast actifs.

## 4. Importer le contenu
Outils > **Refonte Bédard**. Lire l'aperçu : aucune ligne « ERREUR » ne doit apparaître. Cliquer **Importer le nouveau contenu**.
- Les pages existantes gardent leur numéro et leur adresse. Rien n'est supprimé.
- Le bouton **Remettre l'ancien contenu** annule tout. Réactiver ensuite l'ancien thème.
- Une page modifiée à la main après l'importation n'est pas écrasée si on relance.

## 5. Vérifier
- Ouvrir les pages du menu sur ordinateur et sur téléphone.
- Envoyer une demande par chacun des quatre formulaires : rappel, soumission (avec une photo), contact, carrières (avec un CV).
- Ouvrir la boutique, ajouter un filtre au panier, aller jusqu'au paiement.
- Vérifier que Google Tag Manager et le bandeau de témoins s'affichent encore.
- Régler les éléments « à valider » listés en haut de l'administration.

## Ce qui se modifie où
| Quoi | Où |
|---|---|
| Prix, conditions et garantie | Prix Bédard (s'applique partout d'un coup) |
| Menus et pied de page | Apparence > Menus |
| Textes des pages de conseils et articles | Pages ou Articles, blocs normaux |
| Pages dessinées (accueil, services, commercial, produits) | Pages, blocs HTML : le texte se change, la mise en page demande plus de prudence |
| Titre et description Google | Encadré Yoast de chaque page |
| Destinataire des courriels | Contact > formulaires |

## À savoir
- Versions essayées ensemble le 27 décembre 2026 (essai local) : WordPress 7.0.9, WooCommerce 11.2.3, Stripe 11.2.0, Contact Form 7 6.1.7, Yoast 29.1, Elementor 4.4.4, Jupiter X Core 4.65.0, ACF 6.8.13.1, Code Snippets 4.2.0. Importation, liens, formulaires, panier et commande par chèque : aucun problème. Le paiement Stripe, WPML et LiteSpeed restent à essayer sur la copie de test.
- LiteSpeed : garder « Load JS Deferred » à OFF (il bloquait le menu mobile de l'ancien thème), ou revérifier le menu si on le rallume.
- Garder Stripe et WooCommerce compatibles : Stripe 11.2.0 demande WooCommerce 11.0 ou plus, Stripe 11.3.0 demande 11.1 ou plus.
- La copie de test est cachée de Google automatiquement. Le blocage tombe seul sur cbedard.com.
- Le thème inclut déjà les modules `bedard-refonte.php` et `bedard-avis-google.php` : ne pas les copier dans `mu-plugins`.
- Les 7 redirections 301 sont incluses. L'extension Redirection n'est pas nécessaire.
- Les petits formulaires de rappel et de contact envoient un courriel, mais **ne créent pas encore de demande dans le CRM**. Le formulaire de soumission garde son lien actuel.
- La politique de confidentialité est créée en brouillon : la faire valider, puis la publier. Son lien apparaîtra partout.
- Toutes les pages publiques ont leur nouveau texte. Il reste la boutique et ses fiches de filtres, qui gardent leur contenu actuel dans le nouvel habillage.
- À confirmer avant le lancement : le nom à utiliser pour Hydron Module (son fabricant, Enertech, a regroupé la marque sous Enertech et GeoComfort en 2025), et les composantes des pages Planchers radiants, Humidificateurs et Purificateurs, qui viennent du site actuel (2022 à 2024).
- La « limite de froid » des thermopompes est la température où l'appareil cesse de chauffer (vérifié sur les fiches Mitsubishi : -36,7 °C pour le GX), pas celle où le chauffage est garanti.
- Les sections « Projets de référence » des pages commerciales sont retirées. Elles reviendront avec 3 à 6 vrais projets autorisés par les clients.

## Reconstruire le zip
`sh maquettes/construire.sh`, puis `python3 -I wordpress/exporter.py` : écrit `dist/bedard-performance.zip`.

## Un seul formulaire pour les demandes de prix

- Sur les pages de vente, la carte « Votre soumission gratuite » (`[bpt_depart]`) demande seulement le projet et la ville. Elle ouvre `/soumission/` à l'étape 2, déjà remplie. Le courriel, la ville, le produit et la provenance sont donc toujours ramassés.
- Le rappel rapide (`[bpt_rappel]`, nom et téléphone) reste seulement sur Réparation, Entretien, Demander un service et Entretien préventif commercial. Il arrive par courriel, pas dans le CRM.
- « Où avez-vous entendu parler de nous? » est à l'étape 2 : l'envoi sans détails ne le saute plus.
- Les choix de la carte sont dans `inc/projets.json`.
- Mesure : comparer les événements `soumission_debut` et `form_submit` (form_name `soumission`) dans Google Tag Manager.
- LiteSpeed Cache : ajouter `bp_projet` et `bp_ville` aux paramètres d'adresse ignorés (« Drop Query String »).
