"""Aperçu cliquable du site (page privée dans Claude) : une barre de navigation autour des pages.
À lancer après construire.sh. Sortie : dist/apercu/ (jamais dans le dépôt : photos des fabricants)."""
import json, re, shutil
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import essai_epuree
R = Path(__file__).resolve().parent.parent
SRC, OUT = R / 'dist/site-bedard-offline', R / 'dist/apercu'
GROUPES = [
 ['À comparer', [['accueil-epuree', 'Accueil : version épurée'], ['accueil-epuree-a', 'Accueil épuré, haut de page A : la découpe'], ['accueil-epuree-b', 'Accueil épuré, haut de page B : le symbole'], ['accueil-epuree-b1', 'Accueil épuré, haut de page B1 : deux photos et dégradé'], ['accueil-epuree-b2', 'Accueil épuré, haut de page B2 : photo de fond'], ['accueil-epuree-b3', 'Accueil épuré, haut de page B3 : une photo dans le symbole'], ['accueil-epuree-c', 'Accueil épuré, haut de page C : pleine largeur'], ['accueil-epuree-video', 'Accueil épuré, haut de page C : vidéo 1, équipe'], ['accueil-epuree-maison', 'Accueil épuré, haut de page C : vidéo 2, maison et équipe'], ['accueil-epuree-toit', 'Accueil épuré, haut de page C : unité de toit'], ['accueil-epuree-chantier', 'Accueil épuré, haut de page C : chantier'], ['accueil-epuree-c1', 'Accueil épuré, haut de page C1 : thermopompe et maison'], ['accueil-epuree-c2', 'Accueil épuré, haut de page C2 : technicien'], ['accueil-epuree-c3', 'Accueil épuré, haut de page C3 : au chaud avec le chat'], ['accueil-epuree-c4', 'Accueil épuré, haut de page C4 : thermopompe en gros plan'], ['accueil-epuree-c5', 'Accueil épuré, haut de page C5 : bâtiment commercial'], ['accueil-epuree-d', 'Accueil épuré, haut de page D : le panorama'], ['accueil-epuree-e', 'Accueil épuré, haut de page E : maison et bâtiment'], ['accueil-epuree-f', 'Accueil épuré, haut de page F : la mosaïque'], ['accueil-epuree-g', 'Accueil épuré, haut de page G : été et hiver'], ['controle-epuree', 'Contrôle de bâtiment : version épurée']]],
 ['Départ', [['accueil', 'Accueil'], ['residentiel', 'Résidentiel'], ['commercial', 'Commercial'], ['services', 'Tous les services'], ['soumission', 'Demander une soumission'], ['demande-service', 'Demander un service'], ['contact-climatisation-joliette', 'Contact']]],
 ['Thermopompes et climatisation', [['climatisation', 'Climatisation'], ['climatiseur-mural-thermopompe', 'Climatiseur mural et thermopompe'], ['thermopompes-murales', 'Thermopompes murales'], ['thermopompes-multizones', 'Thermopompes multizones'], ['thermopompes-centrales', 'Thermopompes centrales'], ['climatiseur-mural-seul', 'Climatiseur mural seul'], ['climatiseurs-centraux', 'Climatiseurs centraux'], ['choisir', 'Murale, multizone ou centrale?']]],
 ['Chauffage', [['chauffage', 'Chauffage'], ['fournaises-electriques', 'Fournaises'], ['geothermie', 'Géothermie'], ['planchers-radiants', 'Planchers radiants'], ['chauffage-auxiliaire-joliette', "Chauffage d'appoint"]]],
 ["Qualité de l'air", [['qualite-de-l-air', "Ventilation et qualité de l'air"], ['echangeurs-d-air', "Échangeurs d'air"], ['humidificateurs', 'Humidificateurs'], ['purificateurs-d-air', "Purificateurs d'air"]]],
 ['Installation, entretien, réparation', [['thermopompe-installation', 'Installation de thermopompe'], ['entretien-nettoyage-thermopompe-climatiseur-joliette', 'Entretien et nettoyage'], ['reparation-thermopompe-climatiseur-joliette', 'Réparation et dépannage']]],
 ['Commercial', [['ventilation-commerciale-joliette', 'Ventilation commerciale'], ['refrigeration-commerciale-joliette', 'Réfrigération commerciale'], ['controle-de-batiment-joliette', 'Contrôle de bâtiment'], ['ferblanterie-joliette', 'Ferblanterie'], ['contrats', 'Entretien préventif commercial']]],
 ['Conseils et prix', [['blogue', 'Blogue'], ['prix-climatiseur-mural', "Prix d'un climatiseur mural"], ['guide-remplacer-thermopompe', 'Remplacer sa thermopompe : prix'], ['types-chauffage', 'Types de chauffage'], ['guide-ventilation', 'Systèmes de ventilation'], ['guide-echangeur-air', "Guide : échangeur d'air"], ['guide-humidificateur', 'Guide : humidificateur'], ['guide-purificateur', "Guide : purificateur d'air"]]],
 ['Bédard', [['bedard', 'Notre entreprise'], ['avis', 'Avis clients'], ['carrieres', 'Carrières'], ['financement', 'Financement et garanties'], ['boutique', 'Boutique de filtres (à venir)'], ['politique-de-confidentialite', 'Confidentialité (à valider)'], ['conditions-utilisation', "Conditions d'utilisation"]]],
]
# Dans l'aperçu : un formulaire ne peut pas être envoyé et un numéro ne peut pas être composé.
PONT = '''<script>(function(){
parent.postMessage({bedard:location.pathname.split('/').pop().replace('.html','')},'*');
function mot(t){var d=document.getElementById('apercu-mot')||document.body.appendChild(Object.assign(document.createElement('div'),{id:'apercu-mot'}));d.setAttribute('role','status');d.style.cssText='position:fixed;left:50%;bottom:90px;transform:translateX(-50%);z-index:99999;background:#000014;color:#fff;font:600 15px/1.4 system-ui,sans-serif;padding:14px 20px;border-radius:12px;width:max-content;max-width:88vw';d.textContent=t;clearTimeout(d.m);d.m=setTimeout(function(){d.remove()},4000)}
function depart(f){try{sessionStorage.setItem('bedard-depart',new URLSearchParams(new FormData(f)).toString())}catch(e){}location.href='soumission.html#soum'}
document.addEventListener('click',function(e){
var a=e.target.closest('a[href^="tel:"],a[href^="mailto:"]');if(a){e.preventDefault();var h=a.getAttribute('href');mot(h[0]=='t'?'Sur le vrai site, ce lien appelle le '+h.replace(/\\D/g,'').replace(/^1?(\\d{3})(\\d{3})(\\d{4})$/,'$1-$2-$3')+'.':'Sur le vrai site, ce lien écrit à '+h.slice(7)+'.');return}
var b=e.target.closest('form button,form [type=submit]');if(!b||b.type!='submit'||b.hasAttribute('data-envoyer'))return;var f=b.form;
if(f.hasAttribute('data-depart')){e.preventDefault();depart(f)}else if(f.id!='soum'){e.preventDefault();if(f.reportValidity())mot('Aperçu seulement : rien n’a été envoyé.')}});
document.addEventListener('submit',function(e){if(e.target.hasAttribute('data-depart')){e.preventDefault();depart(e.target)}});
})()</script>'''

def un(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:80]); return t.replace(a, b)

if OUT.exists(): shutil.rmtree(OUT)
shutil.copytree(SRC, OUT / 'site', ignore=shutil.ignore_patterns('*.txt', 'plan-du-site.html'))
site = OUT / 'site'; (site / 'index.html').rename(site / 'accueil.html')
for f in sorted(site.glob('*.html')):
    t = f.read_text(encoding='utf-8')
    t, n = re.subn(r'<style>\.offline-plan.*?</style><a class="offline-plan".*?</a>', '', t, flags=re.S); assert n == 1, f.name
    t = re.sub(r'href="index\.html', 'href="accueil.html', t)
    t = un(t, '</head>', '<meta name="robots" content="noindex"></head>') if t.count('</head>') == 1 else t
    if f.stem == 'soumission':
        t = un(t, 'new URLSearchParams(location.search)', "new URLSearchParams((function(){try{var d=sessionStorage.getItem('bedard-depart');sessionStorage.removeItem('bedard-depart');return d||''}catch(e){return ''}})())")
    if f.stem == 'contact-climatisation-joliette':
        t, n = re.subn(r'<iframe title="Carte.*?</iframe>', '<div style="display:grid;place-items:center;text-align:center;min-height:320px;height:100%;background:#e5e4d9;color:#003650;padding:2rem"><p><b>Carte Google</b><br>Elle s’affiche sur le vrai site, pas dans cet aperçu.</p></div>', t, flags=re.S); assert n == 1
    if f.stem == 'politique-de-confidentialite':
        b = (R / 'wordpress/brouillons/politique-de-confidentialite.html').read_text(encoding='utf-8')
        b = re.sub(r'^\s*<!--.*?-->', '', b, flags=re.S)
        t, n = re.subn(r'<section>.*?(?=<div class="final">)', lambda m: '<style>.pol h2{font-size:1.6rem;margin:2.2rem 0 .7rem}.pol p{margin:0 0 1rem}</style><section><div class="wrap pol" style="max-width:860px">' + b + '</div></section>\n', t, count=1, flags=re.S); assert n == 1
        t = un(t, 'Page à venir</div>', 'Brouillon à valider</div>')
        t = un(t, 'Cette page sera maquettée dans une prochaine étape, sur le même modèle que les autres.', 'Ce que nous recueillons, pourquoi, et combien de temps nous le gardons.')
    t = re.sub(r'<a class="lie [^>]*href="plan-du-site\.html">.*?</a>', '', t, flags=re.S); assert 'plan-du-site' not in t, f.name
    i = t.rfind('</body>'); t = t[:i] + PONT + t[i:] if i > 0 else t + PONT
    f.write_text(t, encoding='utf-8')
essai_epuree.creer(site)
pages = {p[0] for g in GROUPES for p in g[1]}
assert pages == {f.stem for f in site.glob('*.html')}, pages ^ {f.stem for f in site.glob('*.html')}
t = (Path(__file__).parent / 'apercu.html').read_text(encoding='utf-8')
(OUT / 'index.html').write_text(un(un(t, '/*GROUPES*/', json.dumps(GROUPES, ensure_ascii=False)), '/*FAMILLES*/', json.dumps(essai_epuree.FAMILLES, ensure_ascii=False)), encoding='utf-8')
fs = [p for p in OUT.rglob('*') if p.is_file()]
print(len(fs), 'fichiers', round(sum(p.stat().st_size for p in fs) / 1e6, 1), 'Mo ;', len(pages), 'pages')
