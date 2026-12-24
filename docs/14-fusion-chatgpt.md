# 14. Fusion avec la version de ChatGPT (décembre 2026)

Branche examinée : `ChatGPT/bedard-seo-joliette` (toujours disponible, y compris ses 42 pages générées dans `site/`).
Décision de Bédard : le meilleur des deux, **avec le visuel d'origine** (photo arrondie, cartes, couleurs), en moins chargé.

## Repris de ChatGPT
- Menu déroulant à 5 rubriques, resserré : `maquettes/navigation.py`, `src/navigation.css`, `src/navigation.js`, `src/navigation.entete.html`.
- Titre et H1 de l'accueil centrés sur thermopompes et climatisation; FAQ et données structurées tirées du même texte; vrais liens.
- Prix par capacité, financement Financeit, aucune sous-traitance, Novoclimat, CAA (confirmés par Bédard le 2026-12-24).
- Idées de pages (choisir, financement, entretien préventif, demande de service, entreprise), réécrites dans `maquettes/parcours.py`.

## Corrigé
- « Climatiseur mural » remis sur l'accueil, dans le menu et sur la page des murales (739 clics dans la Search Console).
- Géothermie, planchers radiants, fournaises, purificateurs et boutique remis dans le menu.
- Guide « Remplacer sa thermopompe » : environ 900 mots (224 dans la version de ChatGPT, 785 sur le site actuel).
- 65 employés remis comme preuve; photos de produits remises.

## Prix et garantie : une seule source, `maquettes/prix.py`
- Garantie légale de bon fonctionnement : 6 ans, pièces et main-d'œuvre, depuis le 5 octobre 2026, pour les thermopompes et climatiseurs neufs vendus à un consommateur (LPC, art. 38.1 à 38.8; Règlement d'application, art. 79.21; décret 1459-2025).
- L'art. 38.8 demande au commerçant d'indiquer cette durée près du prix annoncé : la mention suit donc chaque prix du site.
- Ne vise pas : ventes commerciales, fournaises, échangeurs d'air.
- Daikin : jusqu'à 12 ans pièces et main-d'œuvre, selon le modèle (confirmé par Bédard le 2026-12-24). Le catalogue du portail montre 12 ans sur les pièces seulement : à corriger dans le portail.
- Le portail vendeur est à mettre à jour (listes `GARANTIES` : 1 an et 5 ans de main-d'œuvre; Carrier : aucune main-d'œuvre).

## Reconstruire
`sh maquettes/construire.sh` refait toutes les pages et le zip dans `dist/`.
