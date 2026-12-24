# Trois directions artistiques (page d'accueil)

Même contenu, même logo, mêmes six couleurs de la marque : seuls l'habillage et la mise en page changent. Assemblage : `python3 -I maquettes/build_da.py` (styles dans `maquettes/da/`), sortie dans `dist/directions-artistiques/`.

| | A · Air clair | B · Le foyer | C · Pleine puissance |
|---|---|---|---|
| Idée | Précis, technique, aéré | Chaleureux, la maison avant la machine | Chef de file, gros joueur |
| Fond | Blanc et bleu glace | Rouille, beige, aplats de couleur | Bleu nuit |
| Titres | Mona Sans large, graisse moyenne | Bricolage Grotesque (libre) | Mona Sans condensée, capitales |
| Formes | Filets fins, angles droits, aucune ombre | Grands arrondis tirés du symbole Bédard | Angles droits, pleine largeur, bande au dégradé thermique |
| Photo du haut | Client sur son canapé, plein bord | Chat et chauffage | Technicien et manomètres, plein écran |
| Titres en Ballinger (licence du client) | Changerait l'idée | Remplacerait Bricolage | Choix naturel |

La direction choisie sera ensuite appliquée à toutes les pages (couleurs, titres, boutons et cartes sont dans des feuilles de style communes).

## Direction D : le mélange (demande du client)

Le client préfère les couleurs de C et les arrondis de B. La D reprend le bleu nuit, le cyan, le dégradé thermique et les titres condensés de C, avec les formes de B : deux coins opposés très arrondis (tirés du symbole Bédard), boutons en pilule, chiffres en aplats de couleur. Styles : `da-c-performance.css` puis `da-d-melange.css`. Photo du haut : le salon, pour adoucir le foncé et éviter de montrer deux fois les manomètres. À valider par le client avant de l'appliquer aux autres pages.

## Direction E : la D en clair

Retour du client sur la D : « trop foncé ». La E garde le haut de page et le menu bleu nuit, les arrondis et les titres condensés; le reste passe sur blanc, bleu glace et beige. Styles : `da-c-performance.css`, `da-d-melange.css`, puis `da-e-jour.css`. Contraste des textes sur fond uni vérifié (4,5:1, ou 3:1 pour les grands titres). Décision du client : fond clair pour les pages longues (blogue, produits, FAQ).
