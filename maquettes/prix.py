"""Prix publiés sur le site : UNE seule source, reprise partout (pages, FAQ et données structurées).

Fourchettes fournies par Bédard (décembre 2026) : installation standard incluse, avant taxes, sans déduction des subventions.
Pour changer un prix : le modifier ici, puis relancer les scripts de construction.
Dans les textes, écrire {{P_MUR}}, {{P_MUR_12}}, {{P_MULTI_2}}, {{P_CEN_2}}, {{P_CEN_3}}, {{P_COND}}, {{T_MURALES}} ou {{G_MO}} (garantie de main-d'œuvre).
"""
N = '\u00a0'
MURALES = [('9 000 BTU', 3500, 5700), ('12 000 BTU', 3550, 5750), ('18 000 BTU', 3850, 6600), ('24 000 BTU', 4350, 7600)]
MULTIZONES = [('2 têtes', 7200, 9750)]
CENTRALES = [('2 tonnes', 9250, 13600), ('3 tonnes', 10200, 15300)]
CONDITIONS = 'Installation standard incluse, avant taxes et sans déduction des subventions. Garantie légale de bon fonctionnement : 6 ans.'
# Garantie : LPC, art. 38.1 à 38.8 et Règlement d'application, art. 79.21 (en vigueur le 5 octobre 2026) : 6 ans, pièces et
# main-d'œuvre, pour les thermopompes et climatiseurs neufs vendus à un consommateur. L'art. 38.8 demande d'indiquer cette durée
# près du prix annoncé : elle fait donc partie de CONDITIONS. Ne vise pas les ventes commerciales, les fournaises ni les échangeurs d'air.
# Daikin : main-d'œuvre jusqu'à 12 ans (confirmé par Bédard, 2026-12-24).
GARANTIE_MO = ('La loi québécoise garantit 6 ans, pièces et main-d’œuvre, sur les thermopompes et les climatiseurs neufs achetés par un consommateur '
               'depuis le 5 octobre 2026. Sur les produits Daikin, la garantie de main-d’œuvre peut atteindre 12 ans, selon le modèle et les conditions applicables.')

def arg(n): return f'{n:,}'.replace(',', N) + N + '$'
def four(a, b): return f'{arg(a)} à {arg(b)}'
def cap(t): return t.replace(' ', N)

JETONS = {
    'P_MUR': four(min(a for _, a, _ in MURALES), max(b for _, _, b in MURALES)),
    'P_MULTI_2': four(*MULTIZONES[0][1:]),
    'P_CEN_2': four(*CENTRALES[0][1:]), 'P_CEN_3': four(*CENTRALES[1][1:]),
    'P_COND': CONDITIONS, 'G_MO': GARANTIE_MO,
    'T_MURALES': ''.join(f'<tr><th>{cap(t)}</th><td>{four(a, b)}</td></tr>' for t, a, b in MURALES),
    'P_MUR_LISTE': '; '.join(f'{cap(t)}, {four(a, b)}' for t, a, b in MURALES),
    **{f'P_MUR_{t.split()[0]}': four(a, b) for t, a, b in MURALES},
}
def remplir(html):
    for k, v in JETONS.items(): html = html.replace('{{' + k + '}}', v)
    return html

def carte(titre, url, lignes, large=False):
    return (f'<div class="bp-card{" bp-large" if large else ""}"><a href="{url}">{titre} <span aria-hidden="true">→</span></a><dl>'
            + ''.join(f'<div><dt>{cap(t)}</dt><dd>{four(a, b)}</dd></div>' for t, a, b in lignes) + '</dl></div>')
def grille():
    return ('<div class="bp-grid">' + carte('Thermopompe murale', 'thermopompes-murales.html', MURALES, True)
            + carte('Multizone', 'thermopompes-multizones.html', MULTIZONES) + carte('Centrale', 'thermopompes-centrales.html', CENTRALES) + '</div>')
