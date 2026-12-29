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
