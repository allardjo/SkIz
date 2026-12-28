#!/bin/sh
# Reconstruit toutes les pages, puis le site de test hors ligne (dist/).
set -e
cd "$(dirname "$0")"
python3 -I make_v21_template.py
python3 -I build_v2.py source-accueil-v21.template.html accueil-v21.html
for s in commercial ventilation refrigeration ferblanterie controle services_pages contact; do python3 -I src/gen_$s.py; done
for s in service pilier article carrieres avis contact produits; do python3 -I build_$s.py; done
python3 -I build_offline.py "$@"
python3 -I verifier_seo.py
