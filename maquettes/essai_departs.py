"""Ébauches D à G du haut de l'accueil épuré (aperçu seulement). Même texte, même symbole, compositions différentes."""
import re
CIEL, PALE, MARINE, BEIGE = '#bbe4eb', '#eef4f6', '#003650', '#e9e7dc'
CSS = """<style>
/* D : panorama */
.ep.dD .hero{padding:8.8rem 0 4.2rem}.ep.dD .hero .wrap{display:block}
.dD .haut{display:grid;grid-template-columns:1.15fr .85fr;gap:4rem;align-items:end;margin-bottom:3rem}.ep.dD .hero h1{margin:0;font-size:clamp(2.4rem,4.3vw,3.9rem);max-width:11em}
.ep.dD .hero p.lead{margin-bottom:1.6rem}.ep.dD .hero .fine{margin-top:1.3rem}
.dD .hd{display:flex;gap:1.1rem;height:23rem;margin-right:calc(-1*max(var(--gut),(100vw - var(--max))/2))}
.ep .hero .hd .ico{position:static;animation:none}
.ep.dD .hd svg{position:static;height:100%;width:23rem;flex:none}.dD .hd .cadre{flex:1;overflow:hidden}.dD .hd img{width:100%;height:100%;object-position:0 42%}
/* E : maison et bâtiment */
.ep.dE .hero{padding:8.4rem 0 4.2rem}.ep.dE .hero .wrap{grid-template-columns:.95fr 1.05fr;gap:4rem}
.dE .hd{display:grid;grid-template-columns:1fr 1fr;gap:1.4rem;align-items:start}.dE .hd a{text-decoration:none;display:block}.dE .hd a+a{margin-top:3.6rem}
.dE .hd .c{display:block;height:27rem;overflow:hidden;border-radius:0 0 11rem 0;background:var(--pale)}.dE .hd img{width:100%;height:100%;transition:transform .8s}.dE .hd a:hover img{transform:scale(1.04)}
.dE .hd .va{margin-top:1.1rem;font-size:1.12rem}.dE .hd a:first-child img{object-position:74% 50%}
.dE .hd .g1{width:13rem;height:13rem;right:-3.4rem;top:-5.6rem;z-index:-1}.dE .hd{isolation:isolate}
/* F : mosaïque */
.ep.dF .hero{padding:5.75rem 0 0;margin-bottom:3.4rem}.ep.dF .hero .wrap{grid-template-columns:.92fr 1.08fr;gap:3.5rem}
.dF .hd{--c:12.4rem;display:grid;grid-template-columns:repeat(4,var(--c));grid-auto-rows:var(--c);gap:.75rem;padding-top:.75rem}
.dF .hd>*{position:relative!important;width:100%;height:100%}.dF .hd .c{overflow:hidden;border-radius:0 0 100% 0}.dF .hd img{width:100%;height:100%}
.dF .hd .gr{grid-area:1/2/3/4}.dF .hd .gr img{object-position:12% 50%}.dF .hd .p2 img{object-position:80% 50%}
/* G : au frais l'été, au chaud l'hiver */
.ep.dG .hero{padding:5.75rem 0 0;background:#e6f4f7;margin-bottom:3.4rem}.ep.dG .hero .wrap{grid-template-columns:1fr 1fr;gap:4rem}
.dG .hd{display:grid;grid-template-columns:1fr 1fr;margin:2.6rem 0;max-width:42rem;width:100%;justify-self:end}
.dG .hd .c{aspect-ratio:1;overflow:hidden;border-radius:0 0 100% 0}.dG .hd img{width:100%;height:100%}.dG .hd .c.un img{object-position:8% 50%}.dG .hd .c.de img{object-position:30% 50%}
.dG .hd a{text-decoration:none;color:var(--marine);display:flex;flex-direction:column;justify-content:flex-end;padding:0 0 1.6rem 1.8rem;font-size:1.55rem;letter-spacing:-.02em;line-height:1.2}.dG .hd a.b{justify-content:flex-start;align-items:flex-end;text-align:right;padding:1.8rem 1.8rem 0 0}
.dG .hd a .ico{color:var(--bleu);margin-top:.7rem;transition:transform .2s}.dG .hd a:hover .ico{transform:translateX(.3rem)}
.ep.dG .hero .btn-m{background:var(--marine)}.ep.dG .hero p.lead,.ep.dG .hero .fine{color:#466270}
@media(min-width:1001px) and (max-width:1250px){.dF .hd{--c:9.4rem}.ep.dF .hero .wrap{gap:2.5rem}.ep.dF .hero h1{font-size:2.3rem}}
@media(max-width:1000px){
.ep.dD .hero,.ep.dE .hero,.ep.dF .hero,.ep.dG .hero{padding:7.4rem 0 2.6rem;margin-bottom:0}.ep.dG .hero{margin-bottom:2.4rem}
.dD .haut,.ep.dE .hero .wrap,.ep.dF .hero .wrap,.ep.dG .hero .wrap{grid-template-columns:1fr;gap:1.6rem}.ep.dE .hero .wrap,.ep.dF .hero .wrap,.ep.dG .hero .wrap{gap:2.6rem}
.dD .haut{margin-bottom:2.4rem}.dD .hd{height:15rem;gap:.6rem}.ep.dD .hd svg{width:9rem;height:9rem;align-self:flex-end}
.dE .hd .c{height:16rem;border-radius:0 0 6rem 0}.dE .hd a+a{margin-top:1.8rem}.dE .hd .va{font-size:1rem}.dE .hd .g1{display:none}
.dF .hd{--c:calc((100vw - 2*var(--gut) - 1rem)/3);grid-template-columns:repeat(3,var(--c));gap:.5rem;padding:0}.dF .hd .x{display:none}
.dG .hd{margin:0;justify-self:start;max-width:30rem}.dG .hd a{font-size:1.25rem;padding:0 0 .9rem 1rem}.dG .hd a.b{padding:1rem 1rem 0 0}
}
</style>"""

def departs(hero, outils):
    """hero : (h1, lead, cta, urgence, photo). Retourne {lettre: bloc complet}."""
    h1, lead, cta, fine, photo = hero
    img, anneau, F = outils
    P = 'decoding="async"'
    maison = img('photo-62407fa06a', "Thermopompe installée à l'extérieur d'une maison", 1000, 668, P)
    outil = img('photo-3c2b884ea4', 'Technicien avec ses manomètres de réfrigération', 1400, 934, P)
    batiment = img('photo-bb01d62047', "Salle mécanique d'un bâtiment commercial", 900, 1200, P)
    chaleur = img('photo-28ee1dbd68', 'Femme au chaud à la maison avec son chat', 1000, 667, P)
    texte = f'<div>{h1}{lead}{cta}{fine}</div>'
    def bloc(x): return f'<div class="hero"><div class="wrap">{x}</div></div>'
    return {
        'D': bloc(f'<div class="haut">{h1}<div>{lead}{cta}{fine}</div></div><div class="hd">{anneau("", MARINE)}<div class="cadre">{photo}</div></div>'),
        'E': bloc(f'{texte}<div class="hd">{anneau("g1", CIEL)}<a href="residentiel.html"><span class="c">{maison}</span><span class="va">Pour votre maison {F}</span></a><a href="commercial.html"><span class="c">{batiment}</span><span class="va">Pour votre bâtiment {F}</span></a></div>'),
        'F': bloc(f'{texte}<div class="hd">{anneau("", CIEL)}<div class="c gr">{photo}</div>{anneau("x", MARINE)}{anneau("", PALE)}{anneau("x", BEIGE)}<div class="c">{outil}</div>{anneau("", CIEL)}{anneau("", MARINE)}<div class="c p2 x">{maison}</div></div>'),
        'G': bloc(f'{texte}<div class="hd"><div class="c un">{photo}</div><a href="climatisation.html">Au frais l\'été{F}</a><a class="b" href="chauffage.html">Au chaud l\'hiver{F}</a><div class="c de">{chaleur}</div></div>'),
    }


# ---- Variantes de B : symbole plus petit (il suit la hauteur de l'écran), sans la cliente, dégradé de la charte ----
W, H, PW, PH = 82.812, 81.844, 38.496, 38.496
COINS = [(0, 0), (W - PW, 0), (0, H - PH), (W - PW, H - PH)]
def trace(x, y, l=1, h=1):
    a, b = PW / l, PH / h; x, y = x / l, y / h; n = lambda v: f'{v:.5g}'
    return f'M{n(x)} {n(y+b/2)}A{n(a/2)} {n(b/2)} 0 0 0 {n(x+a/2)} {n(y)}H{n(x+a)}A{n(a)} {n(b)} 0 0 1 {n(x)} {n(y+b)}Z'
CSS += """<style>
.sy{--s:clamp(17.5rem,calc(100svh - 21.5rem),28rem)}
.ep.sy .hero{padding:8.1rem 0 2.6rem}.ep.sy .hero .wrap{grid-template-columns:1.1fr .9fr;gap:3rem}.ep.sy .hero .wrap>div:first-child{position:relative;z-index:2}
.sy .hd{width:var(--s);aspect-ratio:82.812/81.844;justify-self:end;margin-right:2rem}
.ep.sy .hd svg{animation:none}.sy .hd .vue{inset:0;width:100%;height:100%}.sy .hd .defs{width:0;height:0}
.sy .hd .fen{position:absolute;inset:0;overflow:hidden}.sy .hd .fen.t{clip-path:url(#symb)}.sy .hd .fen.a{clip-path:url(#symb-a)}.sy .hd .fen.d{clip-path:url(#symb-d)}
.ep.sy .hd .fen img{position:absolute;max-width:none;height:auto;animation:none}
.sy .fond{position:absolute;right:0;top:5.75rem;bottom:0;width:59%;overflow:hidden;-webkit-mask:linear-gradient(90deg,#0000 0,#000 34%);mask:linear-gradient(90deg,#0000 0,#000 34%)}.sy .fond img{position:absolute;right:0;top:50%;width:176%;max-width:none;height:auto;transform:translateY(-60%)}
.ep.dB2 .hero{position:relative;margin-bottom:2rem}.dB2 .hero .wrap{position:relative}.dB2 .hd{margin-right:0;width:calc(var(--s)*.86)}
@media(min-width:1001px) and (max-width:1250px){.sy .fond{width:52%}.sy .fond img{width:210%}}
@media(min-width:1001px) and (max-height:720px){.ep.sy .hero{padding:6.9rem 0 1.5rem}.ep.dB2 .hero{margin-bottom:1rem;padding-bottom:.9rem}}
@media(prefers-reduced-motion:no-preference){@keyframes sy-m{from{opacity:0;transform:translate(-1.4rem,-1.4rem)}}.sy .hd{animation:sy-m 1s cubic-bezier(.2,.7,.2,1) backwards}}
@media(max-width:1000px){.sy{--s:min(100%,24rem)}.ep.sy .hero{padding:7.4rem 0 2.4rem}.ep.sy .hero .wrap{grid-template-columns:1fr;gap:2.4rem}.sy .hd{justify-self:start;margin:0}
.ep.dB2 .hero{padding-bottom:0;margin-bottom:2rem}.ep.dB2 .hero .wrap{gap:4.6rem}.dB2 .fond{width:100%;top:auto;height:19rem;-webkit-mask:linear-gradient(#0000,#000 26%);mask:linear-gradient(#0000,#000 26%)}.dB2 .fond img{width:max(190%,46rem);transform:translateY(-58%)}.dB2 .hd{width:11rem;margin:0 0 2.6rem;justify-self:end}}
</style>"""

def variantes_b(hero, outils):
    h1, lead, cta, fine, _ = hero
    img, anneau, F = outils
    texte = f'<div>{h1}{lead}{cta}{fine}</div>'
    def bloc(x, avant=''): return f'<div class="hero">{avant}<div class="wrap">{texte}<div class="hd">{x}</div></div></div>'
    def clip(i, quels): return f'<clipPath id="{i}" clipPathUnits="objectBoundingBox"><path d="{"".join(trace(*COINS[q], W, H) for q in quels)}"/></clipPath>'
    # dégradés le long de la courbe : (couleur, opacité) au départ et à l'arrivée ; jamais à zéro, sinon la forme du logo se perd
    def deg(i, a, b): return f'<linearGradient id="{i}" x1="0" y1="1" x2="1" y2="0"><stop stop-color="{a[0]}" stop-opacity="{a[1]}"/><stop offset="1" stop-color="{b[0]}" stop-opacity="{b[1]}"/></linearGradient>'
    def vue(coul): return ('<svg class="vue" viewBox="0 0 82.812 81.844" aria-hidden="true"><defs>' + ''.join(deg(f'dg{k}', *c) for k, c in enumerate(coul) if c) + '</defs>'
                           + ''.join(f'<path d="{trace(*COINS[k])}" fill="url(#dg{k})"/>' for k, c in enumerate(coul) if c) + '</svg>')
    def defs(*c): return '<svg class="defs" aria-hidden="true">' + ''.join(c) + '</svg>'
    def cadre(cl, photo, l, bx, by, c, quel=None):
        """photo de largeur l ; (bx, by) coin et c largeur du carré gardé, pour le symbole entier ou pour un seul morceau"""
        if quel is not None:
            e = c / PW; bx, by, c = bx - COINS[quel][0] * e, by - COINS[quel][1] * e, W * e
        return f'<div class="fen {cl}">' + photo.replace('<img ', f'<img style="width:{l/c:.2%};left:{-bx/c:.2%};top:{-by/(c*H/W):.2%}" ', 1) + '</div>'
    P = 'fetchpriority="high" decoding="async"'
    maison = img('depart-maison', "Thermopompe installée à l'extérieur d'une maison", 1200, 801, P)
    brique = img('photo-d1f8c845b3', 'Unité extérieure de thermopompe sur une dalle de béton', 1000, 750, P)
    outil = img('photo-3c2b884ea4', 'Technicien avec ses manomètres de réfrigération', 1400, 934, 'decoding="async"')
    marine, bleu, ciel, pale = '#003650', '#0974a1', '#28b0d8', '#bbe4eb'
    return {
        'B1': bloc(cadre('a', brique, 1000, 130, 0, 700, 0) + cadre('d', outil, 1400, 366, 353, 580, 3)
                   + vue([None, ((ciel, .95), (pale, .75)), ((marine, 1), (bleu, .85)), None]) + defs(clip('symb-a', [0]), clip('symb-d', [3]))),
        'B2': bloc(vue([((marine, .92), (bleu, .5)), ((bleu, .75), (pale, .45)), ((marine, .95), (marine, .6)), ((ciel, .8), (pale, .35))]), f'<div class="fond">{maison}</div>'),
        'B3': bloc(cadre('t', brique, 1000, 118, 0, 755) + vue([None, ((ciel, .9), (pale, .5)), ((marine, .96), (bleu, .55)), None]) + defs(clip('symb', range(4)))),
    }


# ---- C avec la vidéo : l'image s'affiche d'abord ; la vidéo se charge ensuite, sur grand écran seulement ----
CSS += """<style>
@media(min-width:1001px){.ep.dC .hd .cadre,.ep.dC .hd::before,.ep.dC .hd::after{top:-.6rem}}
.dC .cadre{isolation:isolate}.dC .cadre picture{display:contents}.dC .cadre video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s}.dC .cadre video.joue{opacity:1}
.dC .cadre .pause{position:absolute;right:max(var(--gut),(100vw - var(--max))/2);bottom:1.1rem;z-index:2;width:2.75rem;height:2.75rem;border:0;border-radius:50%;background:rgba(0,54,80,.72);color:#fff;display:grid;place-items:center;cursor:pointer}
.dC .cadre .pause:hover{background:#003650}.dC .cadre .pause:focus-visible{outline:3px solid #fff;outline-offset:2px}.dC .cadre .pause[hidden]{display:none}.ep .hero .hd .pause svg{position:static;width:1.1rem;height:1.1rem;animation:none}
</style>"""
def video(photo, fichier='video-accueil'):
    return photo + """<video muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" data-src="img/video-accueil.mp4"></video><button class="pause" type="button" hidden aria-label="Mettre la vidéo en pause"><svg viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M5 3h3.5v14H5zM11.5 3H15v14h-3.5z"/></svg></button>
<script>(function(){var v=document.querySelector('.cadre video'),b=document.querySelector('.cadre .pause'),c=navigator.connection||{};
if(!matchMedia('(min-width:1001px)').matches||matchMedia('(prefers-reduced-motion:reduce)').matches||c.saveData)return;
var P='M5 3h3.5v14H5zM11.5 3H15v14h-3.5z',J='M5.5 3v14l11-7z',arret=false;
function maj(){var p=v.paused;b.setAttribute('aria-label',p?'Lire la vidéo':'Mettre la vidéo en pause');b.querySelector('path').setAttribute('d',p?J:P)}
v.addEventListener('playing',function(){v.classList.add('joue');b.hidden=false;maj()});v.addEventListener('pause',maj);
b.addEventListener('click',function(){if(v.paused){arret=false;v.play()}else{arret=true;v.pause()}});
function go(){v.src=v.dataset.src;v.muted=true;var r=v.play();if(r)r.catch(function(){});
if('IntersectionObserver' in window)new IntersectionObserver(function(e){if(!e[0].isIntersecting)v.pause();else if(!arret){var r=v.play();if(r)r.catch(function(){})}}).observe(v)}
if(document.readyState==='complete')go();else addEventListener('load',go)})()</script>""".replace('video-accueil.mp4', fichier + '.mp4')

# ---- Variantes de C : même grande photo en courbe, autres photos ; la hauteur suit l'écran pour laisser voir le formulaire ----
CSS += """<style>
.cx{--h:clamp(24rem,calc(100svh - 17.6rem),39rem)}
.ep.cx .hero{padding:5.75rem 0 0;margin-bottom:1.6rem}.ep.cx .hero .wrap{grid-template-columns:.84fr 1.16fr;gap:2.6rem;min-height:var(--h);align-items:center}
.cx .hd{height:var(--h);isolation:isolate;margin-right:calc(-1*max(var(--gut),(100vw - var(--max))/2))}
.cx .hd .b1,.cx .hd .b2,.cx .hd .cadre{position:absolute;border-radius:0 0 0 calc(var(--h)*.62)}
.cx .hd .b1{inset:-.6rem 0 0;background:linear-gradient(200deg,#f6fafb,#dfeef2)}.cx .hd .b2{inset:-.6rem 0 1.5rem 1.5rem;background:linear-gradient(215deg,#bbe4eb 10%,#28b0d8 60%,#0974a1);border-bottom-left-radius:calc(var(--h)*.6)}
.cx .hd .cadre{inset:-.6rem 0 3rem 3rem;overflow:hidden;border-bottom-left-radius:calc(var(--h)*.57)}.cx .hd img{width:100%;height:100%}
@media(min-width:1001px) and (max-width:1400px){.ep.cx .hero .wrap{grid-template-columns:1fr 1.08fr;gap:2rem}}
@media(min-width:1001px) and (max-height:720px){.ep.cx{--h:clamp(22rem,calc(100svh - 16.6rem),39rem)}.ep.cx .hero{margin-bottom:1.2rem}.ep.cx .hero h1{font-size:2.6rem}.ep.cx .hero .fine{margin-top:1.2rem}}
@media(max-width:1000px){.cx{--h:21rem}.ep.cx .hero{padding:7.4rem 0 0;margin-bottom:2.2rem}.ep.cx .hero .wrap{grid-template-columns:1fr;gap:2.2rem}.cx .hd .b2{inset:0 0 .8rem .8rem}.cx .hd .cadre{inset:0 0 1.6rem 1.6rem}}
</style>"""

def variantes_c(hero, outils):
    h1, lead, cta, fine, _ = hero
    img = outils[0]
    # (photo, texte de remplacement, largeur, hauteur, point gardé au cadrage)
    PHOTOS = {
        'C1': ('depart-maison', "Thermopompe installée à l'extérieur d'une maison", 1200, 801, '100% 72%'),
        'C2': ('photo-3c2b884ea4', 'Technicien avec ses manomètres de réfrigération', 1400, 934, '40% 78%'),
        'C3': ('photo-28ee1dbd68', 'Femme au chaud à la maison avec son chat', 1000, 667, '50% 45%'),
        'C4': ('photo-d1f8c845b3', 'Unité extérieure de thermopompe sur une dalle de béton', 1000, 750, '50% 50%'),
        'C5': ('photo-bb01d62047', "Salle mécanique d'un bâtiment commercial", 900, 1200, '50% 38%'),
    }
    def bloc(n, alt, l, h, ou):
        photo = img(n, alt, l, h, 'fetchpriority="high" decoding="async"').replace('<img ', f'<img style="object-position:{ou}" ', 1)
        return f'<div class="hero"><div class="wrap"><div>{h1}{lead}{cta}{fine}</div><div class="hd"><span class="b1"></span><span class="b2"></span><div class="cadre">{photo}</div></div></div></div>'
    return {k: bloc(*v) for k, v in PHOTOS.items()}
