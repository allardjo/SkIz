<?php
if (!defined('ABSPATH')) exit;
$bpt_deja = array('refonte' => 'bpt_site_public', 'avis-google' => 'bedard_avis_donnees');   // déjà chargés si copiés dans mu-plugins
foreach (array('refonte', 'avis-google', 'prix', 'contenu', 'seo', 'formulaires', 'boutique', 'importation', 'suivi') as $f)
    if (!isset($bpt_deja[$f]) || !function_exists($bpt_deja[$f])) require_once get_theme_file_path("inc/$f.php");

add_action('after_setup_theme', function () {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('html5', array('search-form', 'gallery', 'caption', 'style', 'script'));
    add_theme_support('woocommerce');
    add_theme_support('editor-styles');
    add_editor_style(array('fonts/mona-sans.css', 'css/editeur.css'));
    add_post_type_support('page', 'excerpt');
    register_nav_menus(array('principal' => 'Menu principal', 'services' => 'Pied de page : Services', 'ressources' => 'Pied de page : Ressources'));
});

/** Gabarit de style de la page. « standard » convient à toute nouvelle page. */
function bpt_gabarit() {
    $g = is_singular() ? get_post_meta(get_the_ID(), '_bpt_gabarit', true) : '';
    return $g && file_exists(get_theme_file_path("css/$g.css")) ? $g : 'standard';
}
/** Page dessinée section par section (l'en-tête de page fait partie du contenu). */
function bpt_page_libre() { return is_singular() && (bool) get_post_meta(get_the_ID(), '_bpt_libre', true); }

function bpt_fichier($chemin) { return get_theme_file_uri($chemin) . '?v=' . filemtime(get_theme_file_path($chemin)); }

add_action('wp_enqueue_scripts', function () {
    $g = bpt_gabarit();
    foreach (array('polices' => 'fonts/mona-sans.css', 'page' => "css/$g.css", 'menu' => 'css/menu.css', 'wordpress' => 'css/wordpress.css') as $nom => $f) wp_enqueue_style("bpt-$nom", bpt_fichier($f), array(), null);
    wp_enqueue_script('bpt-site', bpt_fichier('js/site.js'), array(), null, array('in_footer' => true, 'strategy' => 'defer'));
    wp_dequeue_style('classic-theme-styles');
}, 20);

/** Police et photo du haut de page en priorité : c'est ce que le visiteur voit en premier. */
add_action('wp_head', function () {
    $police = glob(get_theme_file_path('fonts/*.woff2'));
    if ($police) {
        usort($police, fn($a, $b) => filesize($b) <=> filesize($a));
        echo '<link rel="preload" as="font" type="font/woff2" href="' . esc_url(get_theme_file_uri('fonts/' . basename($police[0]))) . '" crossorigin>' . "\n";
    }
    $h = is_singular() ? json_decode((string) get_post_meta(get_the_ID(), '_bpt_hero', true), true) : null;
    if ($h) {
        $d = esc_url(get_theme_file_uri($h['photo'])); $m = esc_url(get_theme_file_uri($h['mobile']));
        echo "<link rel=\"preload\" as=\"image\" href=\"$m\" media=\"(max-width:640px)\" fetchpriority=\"high\">\n<link rel=\"preload\" as=\"image\" href=\"$d\" media=\"(min-width:641px)\" fetchpriority=\"high\">\n";
    }
}, 2);
add_action('wp_head', function () {
    $h = is_singular() ? json_decode((string) get_post_meta(get_the_ID(), '_bpt_hero', true), true) : null;
    if ($h) echo '<style>@media(max-width:640px){:root{--img-' . sanitize_key($h['var']) . ':url(' . esc_url(get_theme_file_uri($h['mobile'])) . ")}}</style>\n";
}, 30);

/** Menu en arbre à partir du menu WordPress : rubrique > colonne > liens. */
function bpt_arbre_menu($emplacement) {
    $ids = get_nav_menu_locations();
    $items = empty($ids[$emplacement]) ? array() : (wp_get_nav_menu_items($ids[$emplacement]) ?: array());
    $par_parent = array();
    foreach ($items as $i) $par_parent[(int) $i->menu_item_parent][] = $i;
    $monter = function ($p) use (&$monter, $par_parent) {
        return array_map(function ($i) use ($monter) { $i->enfants = $monter((int) $i->ID); return $i; }, $par_parent[$p] ?? array());
    };
    return $monter(0);
}
function bpt_url($chemin) { return esc_url(home_url($chemin)); }
function bpt_ico($d) { return '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">' . $d . '</svg>'; }
const BPT_TEL = '450-753-9426';
const BPT_ICO_TEL = '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>';
