<?php
/** Données structurées : la fiche HVACBusiness remplace l'organisation générique de Yoast; FAQ et services s'ajoutent. */
if (!defined('ABSPATH')) exit;

function bpt_entreprise() {
    $u = home_url('/');
    return array('@type' => array('Organization', 'HVACBusiness'), '@id' => $u . '#organization', 'name' => 'Bédard Performance thermique',
        'alternateName' => array('Bédard', 'Climatisation Bédard', 'Claude Bédard'), 'legalName' => 'Entreprise De Réfrigération & Climatisation Claude Bédard (1995) Inc.',
        'url' => $u, 'telephone' => '+1-450-753-9426', 'email' => 'info@cbedard.com', 'foundingDate' => '1983',
        'address' => array('@type' => 'PostalAddress', 'streetAddress' => '304, boulevard de l\'Industrie', 'addressLocality' => 'Joliette', 'addressRegion' => 'QC', 'postalCode' => 'J6E 8V2', 'addressCountry' => 'CA'),
        'areaServed' => array('Joliette', 'Lanaudière', 'Est de Montréal'),
        'openingHoursSpecification' => array(array('@type' => 'OpeningHoursSpecification', 'dayOfWeek' => array('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'), 'opens' => '08:00', 'closes' => '17:00')));
}
/** Complète le nœud « organization » de Yoast (logo, réseaux sociaux), ou l'ajoute si Yoast n'est pas réglé pour en produire un. */
add_filter('wpseo_schema_graph', function ($g) {
    $e = bpt_entreprise();
    foreach ($g as $i => $n) if (($n['@id'] ?? '') === $e['@id']) { $g[$i] = array_merge($n, $e); return $g; }
    $g[] = $e;
    foreach ($g as $i => $n) if (($n['@type'] ?? '') === 'WebSite') $g[$i]['publisher'] = array('@id' => $e['@id']);
    return $g;
}, 15);

/** Questions fréquentes lues dans le texte de la page : toujours identiques à ce que voit le visiteur. Ne pas passer par the_content : les formulaires seraient produits deux fois. */
function bpt_faq($html) {
    $i = strpos($html, 'id="faq"'); if ($i === false) return array();
    preg_match_all('~<details\b[^>]*>\s*<summary\b[^>]*>(.*?)</summary>(.*?)</details>~s', substr($html, $i), $m, PREG_SET_ORDER);
    $texte = fn($h) => trim(preg_replace('~\s+~u', ' ', html_entity_decode(wp_strip_all_tags(do_shortcode($h)), ENT_QUOTES, 'UTF-8')));
    return array_map(fn($q) => array('@type' => 'Question', 'name' => $texte($q[1]), 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $texte($q[2]))), $m);
}
function bpt_noeuds() {
    if (!is_singular() || post_password_required()) return array();
    $brut = str_replace('%%ACCUEIL%%', untrailingslashit(home_url()), (string) get_post_meta(get_the_ID(), '_bpt_jsonld', true));
    $n = json_decode($brut, true) ?: array();
    $faq = bpt_faq(get_post_field('post_content', get_the_ID()));
    if ($faq) $n[] = array('@type' => 'FAQPage', '@id' => get_permalink() . '#faq', 'mainEntity' => $faq);
    return $n;
}
add_filter('wpseo_schema_graph', fn($g) => array_merge($g, bpt_noeuds()), 20);
add_action('wp_head', function () {   // sans Yoast
    if (defined('WPSEO_VERSION')) return;
    echo '<script type="application/ld+json">' . wp_json_encode(array('@context' => 'https://schema.org', '@graph' => array_merge(array(bpt_entreprise()), bpt_noeuds())), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "</script>\n";
}, 40);

/** Anciennes adresses vers la page équivalente (301), une par une. */
add_action('template_redirect', function () {
    $ici = trailingslashit('/' . trim((string) wp_parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/'));
    $base = untrailingslashit((string) wp_parse_url(home_url(), PHP_URL_PATH));
    if ($base && str_starts_with($ici, $base)) $ici = substr($ici, strlen($base));
    $r = json_decode((string) file_get_contents(get_theme_file_path('inc/redirections.json')), true) ?: array();
    if (isset($r[$ici])) { wp_safe_redirect(home_url($r[$ici]), 301); exit; }
}, 1);
