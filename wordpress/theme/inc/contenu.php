<?php
if (!defined('ABSPATH')) exit;

function bpt_titre_court($id) { return get_post_meta($id, '_yoast_wpseo_bctitle', true) ?: get_the_title($id); }
add_filter('wpseo_breadcrumb_links', function ($l) {
    if (isset($l[0]['url']) && untrailingslashit($l[0]['url']) === untrailingslashit(home_url())) $l[0]['text'] = 'Accueil';
    return array_values(array_filter($l, fn($x) => !str_ends_with(untrailingslashit($x['url'] ?? ''), '/produits')));
});

/** En-tête de page commun : fil d'Ariane, pastille, H1 et introduction. */
function bpt_entete_page($titre, $intro, $pastille) {
    $fil = '<a href="' . bpt_url('/') . '">Accueil</a><span>›</span>';
    if (is_page()) foreach (array_reverse(get_post_ancestors(get_the_ID())) as $p)
        if (get_post_status($p) === 'publish' && get_post_field('post_name', $p) !== 'produits') $fil .= '<a href="' . esc_url(get_permalink($p)) . '">' . esc_html(bpt_titre_court($p)) . '</a><span>›</span>';
    if (is_single() && get_post_type() === 'post') $fil .= '<a href="' . bpt_url('/blogue/') . '">Blogue</a><span>›</span>';
    echo '<div class="hero hero-service hero-court hero-stub"><div class="bg"></div><div class="wrap"><div>'
        . '<nav class="fil" aria-label="Fil d\'Ariane">' . $fil . '<b>' . esc_html(is_singular() ? bpt_titre_court(get_the_ID()) : $titre) . '</b></nav>'
        . ($pastille ? '<div class="pastille reveal"><b>' . bpt_ico('<polyline points="20 6 9 17 4 12"/>') . '</b>' . esc_html($pastille) . '</div>' : '')
        . '<h1 class="reveal d1">' . bpt_typo(esc_html($titre)) . '</h1>'
        . ($intro ? '<p class="lead reveal d2">' . bpt_typo(esc_html($intro)) . '</p>' : '') . '</div></div></div>';
}
function bpt_appel_final() {
    echo '<div class="final"><div class="wrap"><h2 class="reveal">Un projet? Parlons-en.</h2><p class="reveal d1">Un spécialiste Bédard vous rappelle sous 24 heures ouvrables.</p>'
        . '<div class="cta reveal d2"><a class="btn btn-b" href="' . bpt_url('/soumission/') . '">Demander une soumission ' . bpt_ico('<path d="M5 12h14M13 6l6 6-6 6"/>') . '</a></div>'
        . '<a class="grosphone reveal d3" href="tel:+14507539426" data-track="call_tracking"><span class="nw">' . BPT_TEL . '</span></a></div></div>';
}

/** Typographie française : espaces insécables et numéros de téléphone jamais coupés. */
function bpt_typo($html) {
    $morceaux = preg_split('~(<script.*?</script>|<style.*?</style>|<!--.*?-->|<[^>]+>)~s', $html, -1, PREG_SPLIT_DELIM_CAPTURE);
    foreach ($morceaux as $i => $t) {
        if ($i % 2 || $t === '') continue;
        $t = preg_replace('~ ([:;?!»])~u', "\u{00a0}$1", $t);
        $t = str_replace('« ', "«\u{00a0}", $t);
        if (!str_contains($morceaux[$i - 1] ?? '', 'class="nw"')) $t = preg_replace('~(?<![\d-])(1-\d{3}-\d{3}-\d{4}|\d{3}-\d{3}-\d{4})(?![\d-])~', '<span class="nw">$1</span>', $t);
        $morceaux[$i] = $t;
    }
    return implode('', $morceaux);
}
add_filter('the_content', fn($h) => is_admin() ? $h : bpt_typo($h), 99);

/** Un tableau ou une liste inséré dans l'éditeur prend l'allure du site. */
add_filter('render_block_core/table', fn($h) => preg_match('~<table[^>]*>(.*)</table>~s', $h, $m) ? '<table class="compar">' . $m[1] . '</table>' : $h);
add_filter('render_block_core/heading', function ($h, $bloc) {
    if (($bloc['attrs']['level'] ?? 2) !== 2 || preg_match('~<h2[^>]*\bid=~', $h)) return $h;
    return preg_replace('~<h2~', '<h2 id="' . esc_attr(sanitize_title(wp_strip_all_tags($h))) . '"', $h, 1);
}, 10, 2);

function bpt_liste_articles($requete) {
    if (!$requete->have_posts()) return '<p>Aucun article pour le moment.</p>';
    $h = '<div class="lies">';
    foreach ($requete->posts as $p) $h .= '<a class="lie reveal" href="' . esc_url(get_permalink($p)) . '"><b>' . bpt_typo(esc_html(get_the_title($p))) . '</b><span>' . bpt_typo(esc_html(has_excerpt($p) ? get_the_excerpt($p) : (get_post_meta($p->ID, '_yoast_wpseo_metadesc', true) ?: wp_trim_words(wp_strip_all_tags(strip_shortcodes(excerpt_remove_blocks($p->post_content))), 18)))) . '</span><i>' . bpt_ico('<path d="M5 12h14M13 6l6 6-6 6"/>') . '</i></a>';
    return $h . '</div>';
}
add_shortcode('bpt_articles', fn() => bpt_liste_articles(new WP_Query(array('post_type' => 'post', 'posts_per_page' => 50, 'orderby' => 'modified', 'no_found_rows' => true))));

/** Adresses écrites « /page/ » dans les textes : valides en préproduction comme en production. Un lien vers une page non publiée redevient du texte. */
function bpt_chemins_brouillon() {
    static $c; if ($c !== null) return $c;
    $c = array();
    foreach (get_posts(array('post_type' => array('page', 'post'), 'post_status' => 'draft', 'meta_key' => '_bpt_chemin', 'numberposts' => 100)) as $p) $c[] = get_post_meta($p->ID, '_bpt_chemin', true);
    return $c;
}
function bpt_adresses($h) {
    foreach (bpt_chemins_brouillon() as $c) $h = preg_replace('~<a\b[^>]*href="' . preg_quote($c, '~') . '(?:#[^"]*)?"[^>]*>(.*?)</a>~s', '$1', $h);
    $h = str_replace('/wp-content/themes/bedard-performance/', trailingslashit(get_theme_file_uri()), $h);
    return preg_replace_callback('~(\s(?:href|action)=")(/(?!/|wp-)[^"]*)"~', fn($m) => $m[1] . esc_url(home_url($m[2])) . '"', $h);
}
add_filter('the_content', fn($h) => is_admin() ? $h : bpt_adresses($h), 98);
add_filter('run_wptexturize', '__return_false');   // la typographie française est faite par bpt_typo
