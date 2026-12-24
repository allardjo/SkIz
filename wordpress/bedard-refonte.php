<?php
/**
 * Plugin Name: Bédard : indexation et provenance
 * Description: Bloque l'indexation partout sauf sur cbedard.com et ajoute la provenance marketing aux formulaires Contact Form 7.
 * Installation : copier ce fichier et provenance.js dans wp-content/mu-plugins/ (préproduction et production).
 */
if (!defined('ABSPATH')) exit;

/** Vrai seulement sur le domaine public. Le noindex tombe donc tout seul au lancement, sans réglage à penser. */
function bpt_site_public() {
    $hote = strtolower((string) parse_url(home_url(), PHP_URL_HOST));
    return in_array($hote, array('cbedard.com', 'www.cbedard.com'), true);
}

add_action('send_headers', function () {
    if (!bpt_site_public()) header('X-Robots-Tag: noindex, nofollow', true);
});

/** Alerte si la case « Demander aux moteurs de recherche de ne pas indexer ce site » est restée cochée au lancement. */
add_action('admin_notices', function () {
    if (bpt_site_public() && !get_option('blog_public')) {
        echo '<div class="notice notice-error"><p><strong>Le site public est caché de Google.</strong> Réglages &gt; Lecture : décochez « Demander aux moteurs de recherche de ne pas indexer ce site ».</p></div>';
    }
});

function bpt_champs_provenance() {
    return array('utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'page_arrivee', 'referent', 'page_formulaire');
}

/** Champs cachés ajoutés à tous les formulaires Contact Form 7; provenance.js les remplit selon le consentement. */
add_filter('wpcf7_form_hidden_fields', function ($champs) {
    foreach (bpt_champs_provenance() as $c) $champs[$c] = '';
    return $champs;
});

add_action('wp_enqueue_scripts', function () {
    wp_enqueue_script('bpt-provenance', plugins_url('provenance.js', __FILE__), array(), '1.0', true);
});
