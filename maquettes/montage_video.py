"""Boucle vidéo du haut de l'accueil, montée à partir des trois vidéos de l'entreprise.
Usage : python3 -I maquettes/montage_video.py <dossier contenant a.mp4 (chantier), b.mp4 (toit), c.mp4 (équipe et grue), salon.mp4, neige.mp4> [accueil|accueil-maison]
Les vidéos et le résultat restent hors du dépôt (maquettes/img/produits/ est ignoré)."""
import subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SRC, DEST = Path(sys.argv[1]), Path(__file__).resolve().parent / 'img/produits/videos'
L, H, FPS, FONDU = 960, 800, 24, .45
V = lambda y: f'crop=720:600:0:{y}'   # vidéos verticales de l'entreprise : haut du cadrage
# (vidéo, début, fin, cadrage, vitesse)
GRUE = ('b', 2.38, 3.64, V(185), .5)
PLAFOND = ('a', 14.78, 16.06, V(115), .6)
CIEL = ('c', 11.80, 14.34, V(470), .9)
CONDUIT = ('a', 31.35, 33.75, V(120), 1)
DRONE = ('c', 36.80, 38.20, V(50), .6)
ESCABEAUX = ('a', 9.84, 11.10, V(150), .6)
# banque Pexels ; vitesse calée sur 24 images par seconde, donc sans images inventées
SALON = ('salon', 7.9, 10.9, 'crop=2592:2160:480:0,eq=brightness=.02:saturation=1.05', .96)
NEIGE = ('neige', 4.6, 6.9, 'crop=1296:1080:330:0,eq=brightness=.03:contrast=1.08:saturation=1.2', 24 / 29.97)
VERSIONS = {
    'accueil': [GRUE, PLAFOND, CIEL, CONDUIT, DRONE, ESCABEAUX],
    # la boucle passe de la neige au salon : froid dehors, confort en dedans
    'accueil-maison': [SALON, GRUE, PLAFOND, CIEL, CONDUIT, ESCABEAUX, NEIGE],
}
NOM = sys.argv[2] if len(sys.argv) > 2 else 'accueil'; PLANS = VERSIONS[NOM]
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    def plan(k):
        v, d, f, cadre, vit = PLANS[k]; ralenti = f'minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1' if vit < .95 and len(v) == 1 else f'fps={FPS}'
        ff('-ss', d, '-t', f - d, '-i', SRC / f'{v}.mp4', '-an', '-vf',
           f'{cadre},setpts=(PTS-STARTPTS)/{vit},{ralenti},scale={L}:{H}:flags=lanczos,unsharp=5:5:.5,setsar=1,format=yuv420p',
           '-c:v', 'libx264', '-crf', 12, '-preset', 'veryfast', t / f'{k}.mp4')
        return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', t / f'{k}.mp4'], capture_output=True, text=True).stdout)
    with ThreadPoolExecutor(3) as x: durees = list(x.map(plan, range(len(PLANS))))
    # le premier plan commence après le fondu, et son début sert de fin : la boucle se referme sur la même image
    entrees = ['-ss', FONDU, '-i', t / '0.mp4'] + [a for k in range(1, len(PLANS)) for a in ('-i', t / f'{k}.mp4')] + ['-t', FONDU, '-i', t / '0.mp4']
    durees = [durees[0] - FONDU] + durees[1:]
    n = len(PLANS); filtre = ''.join(f'[{k}]settb=AVTB,fps={FPS}[v{k}];' for k in range(n + 1)); pos, avant = 0, 'v0'
    for k in range(1, n + 1):
        pos += durees[k - 1] - FONDU; filtre += f'[{avant}][v{k}]xfade=duration={FONDU}:offset={pos:.3f}[x{k}];'; avant = f'x{k}'
    DEST.mkdir(parents=True, exist_ok=True)
    ff(*entrees, '-filter_complex', filtre.rstrip(';'), '-map', f'[{avant}]', '-an', '-c:v', 'libx264', '-crf', 26, '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', DEST / f'{NOM}.mp4')
ff('-i', DEST / f'{NOM}.mp4', '-frames:v', 1, '-c:v', 'libwebp', '-quality', 82, DEST / f'{NOM}.webp')
print(DEST / f'{NOM}.mp4', round((DEST / f'{NOM}.mp4').stat().st_size / 1e6, 2), 'Mo')
