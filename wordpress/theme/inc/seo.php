<?php
/** Données structurées : la fiche HVACBusiness remplace l'organisation générique de Yoast; FAQ et services s'ajoutent. */
if (!defined('ABSPATH')) exit;

function bpt_entreprise() {
    $u = home_url('/');
    return array('@type' => array('Organization', 'HVACBusiness'), '@id' => $u . '#organization', 'name' => 'Bédard Performance thermique',
        'alternateName' => array('Bédard', 'Climatisation Bédard', 'Claude Bédard'), 'legalName' => 'Entreprise De Réfrigération & Climatisation Claude Bédard (1995) Inc.',
        'url' => $u, 'telephone' => '+1-450-753-9426', 'email' => 'info@cbedard.com', 'foundingDate' => '1983',
        'address' => array('@type' => 'PostalAddress', 'streetAddress' => '304, boulevard de l\'Industrie', 'addressLocality' => 'Joliette', 'addressRegion' => 'QC', 'postalCode' => 'J6E 8V2', 'addressCountry' => 'CA'),
        'description' => 'Depuis 1983, Bédard est spécialisée en chauffage, climatisation, ventilation et réfrigération commerciale. Basée à Joliette, notre équipe assure la vente, l’installation, l’entretien et la réparation de systèmes CVAC pour les clientèles résidentielle et commerciale dans Lanaudière.',
        'sameAs' => array('https://www.facebook.com/climatisationbedard/', 'https://www.linkedin.com/company/climatisation-claude-bedard/'),
        'identifier' => array('@type' => 'PropertyValue', 'propertyID' => 'Licence RBQ', 'value' => '2163-6048-78'),
        'areaServed' => array(array('@type' => 'City', 'name' => 'Joliette'), array('@type' => 'AdministrativeArea', 'name' => 'Lanaudière, Québec'), array('@type' => 'AdministrativeArea', 'name' => 'Est de Montréal')),
        'openingHoursSpecification' => array(array('@type' => 'OpeningHoursSpecification', 'dayOfWeek' => array('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'), 'opens' => '08:00', 'closes' => '17:00')));
}
/** Complète le nœud « organization » de Yoast (logo, réseaux sociaux), ou l'ajoute si Yoast n'est pas réglé pour en produire un. */
add_filter('wpseo_schema_graph', function ($g) {
    $e = bpt_entreprise();
    $logo = array('@type' => 'ImageObject', '@id' => $e['@id'] . '-logo', 'url' => get_theme_file_uri('img/logo-schema.png'), 'contentUrl' => get_theme_file_uri('img/logo-schema.png'), 'width' => 1200, 'height' => 1200, 'caption' => 'Bédard Performance thermique');
    $e += array('logo' => $logo, 'image' => array('@id' => $logo['@id']));   // le nouveau logo remplace l'ancien réglé dans Yoast
    foreach ($g as $i => $n) if (($n['@id'] ?? '') === $e['@id']) {
        $g[$i] = array('sameAs' => array_values(array_unique(array_merge((array) ($n['sameAs'] ?? array()), $e['sameAs'])))) + array_merge($n, $e); return $g;
    }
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
    // Fiche « Service » que ces pages avaient déjà sur l'ancien site.
    $s = json_decode(str_replace('%%ACCUEIL%%', untrailingslashit(home_url()), (string) file_get_contents(get_theme_file_path('inc/services.json'))), true)[bpt_chemin_page()] ?? null;
    if (isset($s['@type'])) $n[] = $s;
    elseif ($s && !in_array('Service', array_column($n, '@type'), true)) $n[] = array_filter(array('@type' => 'Service', '@id' => get_permalink() . '#service', 'name' => $s[0], 'serviceType' => $s[1],
        'description' => (string) get_post_meta(get_the_ID(), '_yoast_wpseo_metadesc', true), 'url' => get_permalink(), 'provider' => array('@id' => home_url('/') . '#organization'),
        'areaServed' => array(array('@type' => 'City', 'name' => 'Joliette'), array('@type' => 'AdministrativeArea', 'name' => 'Lanaudière, Québec'))));
    $faq = bpt_faq(get_post_field('post_content', get_the_ID()));
    if ($faq) $n[] = array('@type' => 'FAQPage', '@id' => get_permalink() . '#faq', 'mainEntity' => $faq);
    return $n;
}
/** Un seul nœud par identifiant : un extrait de code de l'ancien site peut déjà ajouter la même fiche. */
add_filter('wpseo_schema_graph', function ($g) {
    $vus = array_filter(array_column($g, '@id'));
    // Type de page, comme sur l'ancien site.
    $type = is_page() ? array('/contact-climatisation-joliette/' => 'ContactPage', '/entreprise/' => 'AboutPage', '/produits/chauffage/' => 'CollectionPage', '/produits/climatisation-lanaudiere/' => 'CollectionPage', '/produits/qualite-de-lair/' => 'CollectionPage')[bpt_chemin_page()] ?? '' : '';
    if ($type) foreach ($g as $i => $n) if (in_array('WebPage', (array) ($n['@type'] ?? array()), true)) $g[$i]['@type'] = array_values(array_unique(array_merge((array) $n['@type'], array($type))));
    foreach (bpt_noeuds() as $n) if (empty($n['@id']) || !in_array($n['@id'], $vus, true)) $g[] = $n;
    return $g;
}, 9999);
add_action('wp_head', function () {   // sans Yoast
    if (defined('WPSEO_VERSION')) return;
    echo '<script type="application/ld+json">' . wp_json_encode(array('@context' => 'https://schema.org', '@graph' => array_merge(array(bpt_entreprise()), bpt_noeuds())), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "</script>\n";
}, 40);

/** Image de partage (Facebook, LinkedIn). Page : la photo du haut, sauf si une image est choisie dans Yoast. Article et produit : leur propre photo passe d'abord. */
function bpt_image_partage($images) {
    $h = is_singular() ? json_decode((string) get_post_meta(get_the_ID(), '_bpt_hero', true), true) : null;
    $f = $h ? 'img/partage-' . basename($h['photo'], '.webp') . '.jpg' : ''; if (!$f || !file_exists(get_theme_file_path($f))) $f = 'img/partage.jpg';
    $images->add_image(array('url' => get_theme_file_uri($f), 'width' => 1200, 'height' => 630, 'type' => 'image/jpeg'));
}
add_action('wpseo_add_opengraph_images', function ($images) { if (is_page() && !get_post_meta(get_the_ID(), '_yoast_wpseo_opengraph-image', true)) bpt_image_partage($images); });
add_action('wpseo_add_opengraph_additional_images', function ($images) { if (!$images->has_images()) bpt_image_partage($images); });

/** Anciennes adresses vers la page équivalente (301), une par une. */
add_action('template_redirect', function () {
    $ici = trailingslashit('/' . trim((string) wp_parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/'));
    $base = untrailingslashit((string) wp_parse_url(home_url(), PHP_URL_PATH));
    if ($base && str_starts_with($ici, $base)) $ici = substr($ici, strlen($base));
    $r = json_decode((string) file_get_contents(get_theme_file_path('inc/redirections.json')), true) ?: array();
    if (isset($r[$ici])) { wp_safe_redirect(home_url($r[$ici]), 301); exit; }
}, 1);
