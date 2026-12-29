# Versions du design

| Version | État | Où la trouver |
|---|---|---|
| **Beige** | Retenue le 29 décembre 2026 | `maquettes/essai_epuree.py`, aperçu : bouton « Beige » |
| **Initiale** | À conserver, on pourrait y revenir | Site complet et thème WordPress au commit `df60e3c`, aperçu : bouton « Initiale » |
| Révisée (accueil plus court) | Écartée | `maquettes/essai_epuree.py` au commit `df60e3c` |
| Bleu, Marine, Rouille, Mélange | Écartées | `maquettes/essai_epuree.py` au commit `fd16f2c` |

Pour ravoir la version initiale au complet : `git switch --detach df60e3c`, puis `sh maquettes/construire.sh` (site) et `python3 -I wordpress/exporter.py` (thème).

**Ne pas supprimer la version initiale sans l'accord de la direction**, même quand le nouveau style sera appliqué aux autres pages.
