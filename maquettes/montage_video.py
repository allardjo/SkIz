"""Boucle vidéo du haut de l'accueil, montée à partir des trois vidéos de l'entreprise.
Usage : python3 -I maquettes/montage_video.py <dossier contenant a.mp4 (chantier), b.mp4 (toit), c.mp4 (équipe et grue)>
Les vidéos et le résultat restent hors du dépôt (maquettes/img/produits/ est ignoré)."""
import subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SRC, DEST = Path(sys.argv[1]), Path(__file__).resolve().parent / 'img/produits/videos'
L, H, FPS, FONDU = 960, 800, 24, .45
# (vidéo, début, fin, haut du cadrage sur 1280, vitesse)
PLANS = [
    ('b', 2.38, 3.64, 185, .5),    # unité de toit levée à la grue
    ('a', 14.78, 16.06, 115, .6),  # travail au plafond
    ('c', 11.80, 14.34, 470, .9),  # grue sur ciel bleu
    ('a', 31.35, 33.75, 120, 1),  # conduit de près
    ('c', 36.80, 38.20, 50, .6),   # toit vu du drone
    ('a', 9.84, 11.10, 150, .6),   # équipe dans les escabeaux
]
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    def plan(k):
        v, d, f, y, vit = PLANS[k]
        ff('-ss', d, '-t', f - d, '-i', SRC / f'{v}.mp4', '-an', '-vf',
           f'crop=720:600:0:{y},setpts=(PTS-STARTPTS)/{vit},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale={L}:{H}:flags=lanczos,unsharp=5:5:.5,setsar=1,format=yuv420p',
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
    ff(*entrees, '-filter_complex', filtre.rstrip(';'), '-map', f'[{avant}]', '-an', '-c:v', 'libx264', '-crf', 26, '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', DEST / 'accueil.mp4')
ff('-i', DEST / 'accueil.mp4', '-frames:v', 1, '-c:v', 'libwebp', '-quality', 82, DEST / 'accueil.webp')
print(DEST / 'accueil.mp4', round((DEST / 'accueil.mp4').stat().st_size / 1e6, 2), 'Mo')
