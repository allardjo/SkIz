"""Boucle vidéo du haut de l'accueil : python3 -I maquettes/montage_video.py <dossier avec p1.mp4 (thermopompe) et p2.mp4 (plancher radiant)>
Peu de plans, longs, à la vitesse et à la cadence d'origine. Les vidéos restent hors du dépôt."""
import subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SRC, DEST = Path(sys.argv[1]), Path(__file__).parent / 'img/produits/videos'
L, H, CADENCE, FONDU = 960, 800, '24000/1001', .6
# (vidéo, début, fin, haut du cadrage 720 x 600)
PLANS = [
    ('p1', 51.12, 54.10, 235),   # travail terminé ; sa première image sert d'image fixe
    ('p2', 26.46, 30.40, 300),   # chantier vu du drone
    ('p2', 21.92, 25.20, 110),   # tuyau du plancher radiant
    ('p1', 12.72, 16.30, 130),   # raccordement
]
IMAGE = "hqdn3d=1.2:1.2:3:3,scale=%d:%d:flags=lanczos,unsharp=5:5:.45,curves=all='0/0 .18/.23 .6/.65 1/1',eq=saturation=.94" % (L, H)
entrees, filtres, n = [], [], len(PLANS)
# stabilisation du premier plan seulement : mesuré, les autres sont déjà stables
tmp = Path(tempfile.mkdtemp())
def stabiliser(k):
    v, d, f, _ = PLANS[k]; ent = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{d:.3f}', '-t', f'{f - d:.3f}', '-i', str(SRC / f'{v}.mp4')]
    if k == 0: subprocess.run([*ent, '-vf', f'vidstabdetect=shakiness=6:accuracy=15:result={tmp}/{k}.trf', '-f', 'null', '-'], check=True)
    subprocess.run([*ent, '-an', '-vf', f'vidstabtransform=input={tmp}/0.trf:smoothing=16:optzoom=1:interpol=bicubic' if k == 0 else 'null', '-c:v', 'libx264', '-qp', '8', '-preset', 'veryfast', f'{tmp}/{k}.mp4'], check=True)
with ThreadPoolExecutor(4) as e: list(e.map(stabiliser, range(n)))
def plan(k, d, f, nom):
    debut, y = PLANS[k][1], PLANS[k][3]; i = len(entrees) // 6
    entrees.extend(['-ss', f'{d - debut:.3f}', '-t', f'{f - d:.3f}', '-i', f'{tmp}/{k}.mp4'])
    filtres.append(f'[{i}:v]crop=720:600:0:{y},{IMAGE},fps={CADENCE},settb=AVTB,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[{nom}]')
# la boucle se referme : elle commence juste après le fondu du premier plan et finit dedans
for k, (v, d, f, y) in enumerate(PLANS): plan(k, d + (FONDU if k == 0 else 0), f, f'p{k}')
plan(0, PLANS[0][1], PLANS[0][1] + FONDU, 'fin')
cours, t = 'p0', PLANS[0][2] - PLANS[0][1] - FONDU
for k in range(1, n + 1):
    nom, duree = (f'p{k}', PLANS[k][2] - PLANS[k][1]) if k < n else ('fin', FONDU)
    filtres.append(f'[{cours}][{nom}]xfade=transition=fade:duration={FONDU - .05}:offset={t - FONDU:.3f}[x{k}]'); cours, t = f'x{k}', t + duree - FONDU
mp4 = DEST / 'accueil-equipe.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *entrees, '-filter_complex', ';'.join(filtres), '-map', f'[{cours}]', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '26', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(mp4)], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(mp4), '-frames:v', '1', '-quality', '82', str(mp4.with_suffix('.webp'))], check=True)
print(mp4, round(mp4.stat().st_size / 1e6, 2), 'Mo')
