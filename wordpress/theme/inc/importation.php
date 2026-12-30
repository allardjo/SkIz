<?php
/**
 * Importation du nouveau contenu (menu « Outils > Refonte Bédard » ou « wp bedard »).
 * - Retrouve chaque page par son adresse et la met à jour sur place : même numéro, même URL.
 * - Ne supprime rien. L'ancien contenu est gardé et peut être remis en un clic.
 * - Une page modifiée dans WordPress après l'importation n'est jamais écrasée.
 */
if (!defined('ABSPATH')) exit;
const BPT_METAS = array('_bpt_gabarit', '_bpt_libre', '_bpt_pastille', '_bpt_hero', '_bpt_jsonld');
const BPT_METAS_ORIGINE = array('_wp_page_template', '_elementor_edit_mode', '_yoast_wpseo_title', '_yoast_wpseo_metadesc', '_yoast_wpseo_bctitle', '_yoast_wpseo_canonical', '_yoast_wpseo_meta-robots-noindex');

function bpt_contenu() { return json_decode(file_get_contents(get_theme_file_path('contenu.json')), true); }
function bpt_trouver($chemin, $type) {
    if ($chemin === '/') { $id = (int) get_option('page_on_front'); return get_option('show_on_front') === 'page' && $id ? get_post($id) : null; }
    $p = $type === 'post' ? get_page_by_path(basename($chemin), OBJECT, 'post') : get_page_by_path(trim($chemin, '/'), OBJECT, 'page');
    if ($p) return $p;
    $q = get_posts(array('post_type' => array('page', 'post'), 'post_status' => 'any', 'meta_key' => '_bpt_chemin', 'meta_value' => $chemin, 'numberposts' => 1));
    return $q[0] ?? null;
}
function bpt_empreinte($id) { $p = get_post($id); return md5($p->post_title . '|' . $p->post_excerpt . '|' . $p->post_content); }

function bpt_importer($simuler = true) {
    $rapport = array(); $d = bpt_contenu();
    if (!$simuler) kses_remove_filters();
    foreach ($d['pages'] as $p) {
        $c = $p['chemin']; $ex = bpt_trouver($c, $p['type']); $note = '';
        if ($ex && ($e = get_post_meta($ex->ID, '_bpt_empreinte', true)) && $e !== bpt_empreinte($ex->ID)) { $rapport[] = array($c, 'Gardée', 'Modifiée dans WordPress depuis l’importation : non remplacée.'); continue; }
        if ($ex && !in_array($ex->post_status, array('publish', 'draft', 'private'), true)) $note = 'État actuel : ' . $ex->post_status . '. ';
        if ($ex && empty($p['noindex']) && get_post_meta($ex->ID, '_yoast_wpseo_meta-robots-noindex', true) === '1') $note .= 'Était cachée de Google (Yoast) : redevient visible. ';
        if (preg_match('~\[[^\]]*(?:à valider|à confirmer|à compléter|à fournir|à importer|à ajouter)~iu', $p['contenu'])) $note .= 'Contient des éléments « à valider ». ';
        $brouillon = ($p['statut'] ?? '') === 'draft';
        if ($brouillon && $ex && $ex->post_status === 'publish') { $rapport[] = array($c, 'Gardée', 'Déjà publiée : non remplacée.'); continue; }
        if ($brouillon) $note = 'BROUILLON à faire valider, puis à publier. ' . $note;
        $parent = 0;
        if (!$ex && $p['type'] === 'page' && substr_count(trim($c, '/'), '/')) {
            $pp = get_page_by_path(dirname(trim($c, '/')), OBJECT, 'page');
            if (!$pp && !in_array('/' . dirname(trim($c, '/')) . '/', array_column($d['pages'], 'chemin'), true)) { $rapport[] = array($c, 'ERREUR', 'Page parente introuvable : créez-la, puis relancez.'); continue; }
            $parent = $pp ? $pp->ID : 0;
        }
        if ($simuler) { $rapport[] = array($c, $ex ? 'À mettre à jour' : 'À créer', $note . ($ex ? 'Page no ' . $ex->ID : '')); continue; }
        if ($ex && !metadata_exists('post', $ex->ID, '_bpt_avant') && !get_post_meta($ex->ID, '_bpt_cree', true)) {
            $avant = array('title' => $ex->post_title, 'content' => $ex->post_content, 'excerpt' => $ex->post_excerpt, 'status' => $ex->post_status, 'metas' => array());
            foreach (BPT_METAS_ORIGINE as $m) if (metadata_exists('post', $ex->ID, $m)) $avant['metas'][$m] = get_post_meta($ex->ID, $m, true);
            add_post_meta($ex->ID, '_bpt_avant', wp_slash(wp_json_encode($avant, JSON_UNESCAPED_UNICODE)), true);
        }
        $metas = array('_bpt_chemin' => $c, '_bpt_gabarit' => $p['gabarit'], '_bpt_libre' => $p['libre'] ? '1' : '', '_bpt_pastille' => $p['pastille'], '_bpt_hero' => isset($p['hero']) ? wp_json_encode($p['hero']) : '',
            '_bpt_jsonld' => $p['jsonld'] === '[]' ? '' : $p['jsonld'], '_wp_page_template' => 'default', '_yoast_wpseo_title' => $p['seo_titre'], '_yoast_wpseo_metadesc' => $p['seo_desc'], '_yoast_wpseo_bctitle' => $p['court'] ?? '');
        $post = array('post_title' => $p['titre'], 'post_content' => $p['contenu'], 'post_excerpt' => $p['extrait'], 'post_status' => $brouillon ? 'draft' : 'publish', 'post_type' => $p['type'], 'meta_input' => $metas);
        if ($ex) {
            foreach (array('_elementor_edit_mode', '_yoast_wpseo_canonical', '_yoast_wpseo_meta-robots-noindex') as $m) delete_post_meta($ex->ID, $m);
            $id = wp_update_post(wp_slash(array('ID' => $ex->ID, 'post_type' => $ex->post_type) + $post), true);
        } else $id = wp_insert_post(wp_slash($post + array('post_name' => $c === '/' ? 'accueil' : basename($c), 'post_parent' => $parent, 'comment_status' => 'closed')), true);
        if (is_wp_error($id)) { $rapport[] = array($c, 'ERREUR', $id->get_error_message()); continue; }
        if (!empty($p['noindex'])) { update_post_meta($id, '_yoast_wpseo_meta-robots-noindex', '1'); $note = 'Cachée de Google, comme avant. '; }
        if (!$ex) update_post_meta($id, '_bpt_cree', '1');
        update_post_meta($id, '_bpt_empreinte', bpt_empreinte($id));
        if ($c === '/' && !$ex) { update_option('bpt_accueil_avant', array(get_option('show_on_front'), get_option('page_on_front'))); update_option('show_on_front', 'page'); update_option('page_on_front', $id); }
        if ($p['type'] === 'page' && !$brouillon && wp_parse_url(get_permalink($id), PHP_URL_PATH) !== wp_parse_url(home_url($c), PHP_URL_PATH)) $note .= 'ADRESSE DIFFÉRENTE : ' . get_permalink($id);
        $rapport[] = array($c, $ex ? 'Mise à jour' : 'Créée', $note);
    }
    if (!$simuler) kses_init();
    $rapport = array_merge($rapport, bpt_importer_formulaires($simuler), bpt_importer_menus($d['menus'], $simuler));
    if (!$simuler) { flush_rewrite_rules(false); do_action('litespeed_purge_all'); }
    return $rapport;
}

/** Les formulaires de soumission et de carrières d'origine sont repris tels quels; deux petits formulaires de rappel sont ajoutés. */
function bpt_importer_formulaires($simuler) {
    if (!class_exists('WPCF7_ContactForm')) return array(array('Formulaires', 'ERREUR', 'Contact Form 7 n’est pas actif.'));
    $ids = (array) get_option('bpt_formulaires', array()); $r = array(); $modele = null;
    foreach (WPCF7_ContactForm::find(array('posts_per_page' => -1, 'orderby' => 'ID', 'order' => 'ASC')) as $f) {
        $noms = array_filter(array_map(fn($t) => $t->name, $f->scan_form_tags()));
        if (empty($ids['soumission']) && in_array('your-produit', $noms, true) && in_array('your-construction', $noms, true)) $ids['soumission'] = $f->id();
        if (empty($ids['carrieres']) && in_array('your-cv', $noms, true)) $ids['carrieres'] = $f->id();
    }
    foreach (array('soumission' => 'soumission', 'carrieres' => 'carrières') as $k => $n) $r[] = array("Formulaire $n", empty($ids[$k]) ? 'ERREUR' : 'Repris tel quel', empty($ids[$k]) ? 'Introuvable : la page affichera le numéro de téléphone.' : 'Formulaire no ' . $ids[$k]);
    if (!empty($ids['soumission'])) $modele = wpcf7_contact_form($ids['soumission'])->prop('mail');
    foreach (array('rappel' => 'Nouveau site : rappel', 'contact' => 'Nouveau site : contact') as $k => $titre) {
        if (!empty($ids[$k]) && wpcf7_contact_form($ids[$k])) { $r[] = array($titre, 'Déjà en place', 'Formulaire no ' . $ids[$k]); continue; }
        if ($simuler) { $r[] = array($titre, 'À créer', ''); continue; }
        $f = WPCF7_ContactForm::get_template(array('title' => $titre));
        $dest = $modele['recipient'] ?? get_option('admin_email');
        $corps = "Nom : [your-name]\nTéléphone : [your-tel]\n" . ($k === 'contact' ? "Courriel : [your-email]\n\n[your-commentaires]\n" : "Besoin : [your-besoin]\n") . "\nPage : [page_formulaire]\nPage d’arrivée : [page_arrivee]\nSource : [utm_source] / [utm_medium] / [utm_campaign]";
        $entetes = $k === 'contact' ? 'Reply-To: [your-email]' : '';
        $f->set_properties(array('form' => file_get_contents(get_theme_file_path("formulaires/$k.html")),
            'mail' => array('active' => true, 'subject' => $k === 'contact' ? 'Message du site : [your-name]' : 'Demande de rappel : [your-name], [your-tel]', 'sender' => $modele['sender'] ?? '[_site_title] <wordpress@' . preg_replace('~^www\.~', '', (string) wp_parse_url(home_url(), PHP_URL_HOST)) . '>',
                'recipient' => $dest, 'body' => $corps, 'additional_headers' => $entetes, 'attachments' => '', 'use_html' => false, 'exclude_blank' => false),
            'messages' => array_merge($f->prop('messages'), array('mail_sent_ok' => 'Merci, c’est envoyé! Un spécialiste Bédard vous rappelle sous 24 heures ouvrables.', 'mail_sent_ng' => 'L’envoi a échoué. Appelez-nous au 450-753-9426.', 'validation_error' => 'Vérifiez les champs indiqués.', 'invalid_required' => 'Champ requis.', 'invalid_tel' => 'Entrez un numéro de téléphone valide.', 'invalid_email' => 'Entrez une adresse courriel valide.'))));
        $f->set_locale('fr_CA'); $ids[$k] = $f->save();
        $r[] = array($titre, 'Créé', 'Formulaire no ' . $ids[$k] . ', envoyé à ' . $dest);
    }
    if (!$simuler) update_option('bpt_formulaires', array_map('intval', $ids));
    return $r;
}
/** Le nom de champ your-besoin est ajouté à l'affichage : il faut dire à Contact Form 7 de le garder dans le courriel. */
add_filter('wpcf7_posted_data', function ($d) {
    if (isset($_POST['your-besoin']) && !isset($d['your-besoin'])) $d['your-besoin'] = sanitize_text_field(wp_unslash($_POST['your-besoin']));
    return $d;
});

function bpt_importer_menus($menus, $simuler) {
    $noms = array('principal' => 'Bédard : principal', 'services' => 'Bédard : pied, services', 'ressources' => 'Bédard : pied, ressources'); $r = array(); $lieux = (array) get_theme_mod('nav_menu_locations', array());
    foreach ($menus as $lieu => $entrees) {
        if (wp_get_nav_menu_object($noms[$lieu])) { $r[] = array('Menu « ' . $noms[$lieu] . ' »', 'Déjà en place', 'Vos modifications sont gardées.'); continue; }
        if ($simuler) { $r[] = array('Menu « ' . $noms[$lieu] . ' »', 'À créer', ''); continue; }
        $menu = wp_create_nav_menu($noms[$lieu]); $lieux[$lieu] = $menu; $n = 0;
        $ajouter = function ($e, $parent) use (&$ajouter, $menu, &$n) {
            $a = array('menu-item-title' => $e['titre'], 'menu-item-parent-id' => $parent, 'menu-item-status' => 'publish', 'menu-item-position' => ++$n, 'menu-item-description' => $e['texte'] ?? '', 'menu-item-classes' => isset($e['photo']) ? 'carte' : '');
            $p = $e['url'][0] === '/' && !str_contains($e['url'], '#') ? (bpt_trouver($e['url'], 'page') ?: bpt_trouver($e['url'], 'post')) : null;
            $a += $p ? array('menu-item-type' => 'post_type', 'menu-item-object' => $p->post_type, 'menu-item-object-id' => $p->ID) : array('menu-item-type' => 'custom', 'menu-item-url' => $e['url'][0] === '/' ? home_url($e['url']) : $e['url']);
            $id = wp_update_nav_menu_item($menu, 0, wp_slash($a));
            if (!is_wp_error($id)) { if (isset($e['photo'])) update_post_meta($id, '_bpt_photo', $e['photo']); foreach ($e['enfants'] ?? array() as $x) $ajouter($x, $id); }
        };
        foreach ($entrees as $e) $ajouter($e, 0);
        $r[] = array('Menu « ' . $noms[$lieu] . ' »', 'Créé', "$n éléments");
    }
    if (!$simuler) set_theme_mod('nav_menu_locations', $lieux);
    return $r;
}

/** Remet l'ancien contenu de chaque page; les pages créées passent en brouillon (rien n'est supprimé). */
function bpt_retablir() {
    $r = array(); kses_remove_filters();
    foreach (get_posts(array('post_type' => array('page', 'post'), 'post_status' => 'any', 'meta_key' => '_bpt_chemin', 'numberposts' => -1)) as $p) {
        $c = get_post_meta($p->ID, '_bpt_chemin', true); $a = json_decode((string) get_post_meta($p->ID, '_bpt_avant', true), true);
        if (!$a && !get_post_meta($p->ID, '_bpt_cree', true)) continue;
        if ($a) {
            wp_update_post(wp_slash(array('ID' => $p->ID, 'post_title' => $a['title'], 'post_content' => $a['content'], 'post_excerpt' => $a['excerpt'], 'post_status' => $a['status'])));
            foreach (BPT_METAS_ORIGINE as $m) isset($a['metas'][$m]) ? update_post_meta($p->ID, $m, wp_slash($a['metas'][$m])) : delete_post_meta($p->ID, $m);
        } else wp_update_post(array('ID' => $p->ID, 'post_status' => 'draft'));
        foreach (array_merge(BPT_METAS, array('_bpt_empreinte', '_bpt_avant')) as $m) delete_post_meta($p->ID, $m);
        $r[] = array($c, $a ? 'Ancien contenu remis' : 'Mise en brouillon', '');
    }
    kses_init();
    if ($o = get_option('bpt_accueil_avant')) { update_option('show_on_front', $o[0]); update_option('page_on_front', $o[1]); delete_option('bpt_accueil_avant'); }
    do_action('litespeed_purge_all');
    return $r;
}

add_action('admin_menu', fn() => add_management_page('Refonte Bédard', 'Refonte Bédard', 'manage_options', 'bpt-refonte', 'bpt_page_refonte'));
function bpt_page_refonte() {
    if (!current_user_can('manage_options')) return;
    $faire = isset($_POST['bpt_action']) && check_admin_referer('bpt_refonte') ? sanitize_key($_POST['bpt_action']) : '';
    if ($faire && function_exists('set_time_limit')) set_time_limit(300);
    $r = $faire === 'importer' ? bpt_importer(false) : ($faire === 'retablir' ? bpt_retablir() : bpt_importer(true));
    echo '<div class="wrap"><h1>Refonte Bédard</h1><p>L’importation met à jour vos pages existantes sans changer leur adresse et sans rien supprimer. L’ancien contenu reste en réserve.</p>'
        . ($faire ? '<div class="notice notice-success"><p>Terminé. Voyez le détail plus bas.</p></div>' : '<p><b>Aperçu de ce qui sera fait. Rien n’est encore changé.</b></p>')
        . '<table class="widefat striped"><thead><tr><th>Élément</th><th>Action</th><th>Note</th></tr></thead><tbody>';
    foreach ($r as $l) echo '<tr><td>' . esc_html($l[0]) . '</td><td' . ($l[1] === 'ERREUR' ? ' style="color:#b32d2e;font-weight:700"' : '') . '>' . esc_html($l[1]) . '</td><td>' . esc_html($l[2]) . '</td></tr>';
    echo '</tbody></table>';
    foreach (array('importer' => array('Importer le nouveau contenu', 'primary', 'Lancer l’importation?'), 'retablir' => array('Remettre l’ancien contenu', 'secondary', 'Remettre l’ancien contenu de toutes les pages importées?')) as $a => $b) {
        echo '<form method="post" style="display:inline-block;margin:1.2em 1em 0 0" onsubmit="return confirm(\'' . esc_js($b[2]) . '\')">'; wp_nonce_field('bpt_refonte');
        echo '<input type="hidden" name="bpt_action" value="' . $a . '"><button class="button button-' . $b[1] . '">' . $b[0] . '</button></form>';
    }
    echo '</div>';
}
/** Rappel tant que des pages publiées contiennent un élément à valider. */
add_action('admin_notices', function () {
    if (!current_user_can('edit_pages')) return;
    global $wpdb;
    $l = $wpdb->get_results("SELECT ID, post_title FROM {$wpdb->posts} WHERE post_status='publish' AND post_type IN ('page','post') AND (post_content LIKE '%[À %' OR post_content LIKE '%[à %' OR post_content LIKE '%à valider]%' OR post_content LIKE '%à confirmer%]%')");
    if ($l) echo '<div class="notice notice-warning"><p><b>À régler avant le lancement :</b> ' . implode(', ', array_map(fn($p) => '<a href="' . esc_url(get_edit_post_link($p->ID)) . '">' . esc_html($p->post_title) . '</a>', $l)) . ' (éléments entre crochets « à valider »).</p></div>';
});
if (defined('WP_CLI') && WP_CLI) {
    $afficher = fn($r) => WP_CLI\Utils\format_items('table', array_map(fn($l) => array('element' => $l[0], 'action' => $l[1], 'note' => $l[2]), $r), array('element', 'action', 'note'));
    WP_CLI::add_command('bedard importer', fn($a, $o) => $afficher(bpt_importer(isset($o['simuler']))));
    WP_CLI::add_command('bedard retablir', fn() => $afficher(bpt_retablir()));
}
