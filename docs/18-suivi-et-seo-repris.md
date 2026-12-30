# Suivi et référencement repris de l'ancien site

Relevé du site en ligne et essai complet du nouveau thème dans un WordPress local : 30 décembre 2026. Pendant l'essai, le vrai conteneur Tag Manager roulait, mais aucun envoi n'est parti vers Google.

## 1. Où est le suivi
Un seul endroit : l'extension **GDPR Cookie Compliance** (témoins « tiers ») charge Google Tag Manager `GTM-WBRNDF7` après l'accord du visiteur. Tag Manager charge tout le reste. Rien n'était dans l'ancien thème : changer de thème n'enlève donc aucun code, **si l'extension reste active avec ses réglages**.

| Outil | Identifiant | État le 30 décembre 2026 |
|---|---|---|
| Google Tag Manager | `GTM-WBRNDF7` | Fonctionne |
| Google Analytics 4 | `G-W6VHEMGHS1` | Fonctionne |
| Google Analytics 4 | `G-Z8DXJE4D6X` | Mort (erreur 404) : à retirer de Tag Manager |
| Google Ads | `AW-868743737`, 2 conversions | Fonctionne |
| Floodlight | `DC-14233151`, 3 activités | Fonctionne |
| Suivi d'appels web-2-tel.com | script | Se charge. À confirmer : sert-il encore? |
| Suivi d'appels Marchex | script | Mort (erreur 410) : à retirer de Tag Manager |

## 2. Ce qui est compté
| Geste | Analytics | Google Ads | Floodlight | Ancien site | Nouveau site |
|---|---|---|---|---|---|
| Voir une page | `page_view` | – | `clima0` | Oui | Oui |
| Envoyer une soumission | `form_submit` | conversion | `clima00` | Oui | Oui |
| Envoyer une candidature | `form_submit` | conversion | `clima00` | Oui | Oui (décision à prendre) |
| Envoyer un message ou un rappel | `form_submit` | conversion | `clima00` | – | Oui (nouveaux formulaires) |
| Cliquer le numéro | `call_tracking` | – | `clima000` | Oui | Oui |
| Cliquer l'icône de téléphone de l'en-tête | `call_tracking` | – | `clima000` | Floodlight seulement | Oui |
| Cliquer « Appeler » (téléphone) | `call_tracking` | – | `clima000` | – | Oui |
| Cliquer le courriel | `email_click` | conversion | – | Oui | Oui |
| Acheter dans la boutique | rien | rien | rien | Non | Non (à ajouter dans Tag Manager) |

Les demandes sont comptées quand la page **`/merci/`** s'ouvre. Ne pas la supprimer ni changer son adresse. Le script qui y menait était écrit dans le formulaire ; le thème s'en charge maintenant (`js/site.js`).

## 3. Protections dans le thème (`inc/suivi.php`)
- Alerte rouge dans l'administration si l'extension est arrêtée, si Tag Manager n'y est plus ou si `/merci/` n'est pas publiée.
- Copie de test : le suivi est coupé pour ne pas créer de fausses conversions. Il revient seul sur cbedard.com. Pour l'essayer sur la copie : `define('BPT_SUIVI_TEST', true);` dans `wp-config.php`, puis l'enlever.

## 4. Référencement comparé page par page
| Élément | Résultat |
|---|---|
| Titre, description, adresse canonique, un seul H1 | Présents sur toutes les pages réécrites |
| Fiche d'entreprise | Reprise : adresse, téléphone, licence RBQ, Facebook, LinkedIn, territoire. Nouveau nom et nouveau logo |
| Fiches « Service » (10 pages) et listes (4 pages) | Reprises, sans doublon si l'extrait de code actuel les ajoute déjà |
| Article, auteur, fil d'Ariane, produit | Repris (Yoast et WooCommerce) |
| Questions et réponses (FAQ) | Ajoutées |
| Image de partage | Photo de la page en 1200 x 630. Avant : souvent un logo de fabricant pris au hasard. Les articles et produits gardent leur photo |
| Plan de site Yoast | Même adresse. `/merci/` n'y est pas |
| Panier, commande, compte, `/merci/` | Cachés de Google |
| Fiche « À propos » | Déplacée sur `/entreprise/` |
| `/404-2/` | Page technique : ne pas la supprimer, la retirer de l'index |

Les 39 fiches de produits gardent leur titre et leur description : le thème n'y touche pas.

## 5. Le jour du lancement
1. Garder actives : GDPR Cookie Compliance, Yoast, Code Snippets, WooCommerce, Contact Form 7.
2. Administration : aucune alerte de suivi en haut de page.
3. Vider le cache LiteSpeed.
4. Accepter les témoins, puis ouvrir Analytics > Temps réel : la visite doit apparaître.
5. Envoyer une demande, cliquer le numéro et le courriel : `form_submit`, `call_tracking` et `email_click` doivent apparaître.
6. Refuser les témoins dans une fenêtre privée : rien ne doit apparaître.
7. Search Console : la propriété est toujours validée, le plan de site est lu.
8. Le lendemain : comparer les conversions Google Ads à une journée normale.

## 6. À confirmer
- Accès administrateur à Tag Manager, Analytics et Google Ads : à l'interne, chez Bédard (réponse du 30 décembre 2026).
- Comment Search Console est validée. Aucune balise dans les pages : probablement par le DNS, un fichier ou Tag Manager. Ne pas supprimer un fichier `google….html` à la racine du site.
- Si web-2-tel.com sert encore : inconnu pour l'instant. Garder le script en attendant.
- Si les candidatures doivent rester comptées comme des demandes de clients : Bédard vérifie. En attendant, comptées comme avant.
