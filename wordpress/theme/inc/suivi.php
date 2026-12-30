<?php
/**
 * Suivi : Google Tag Manager reste où il est, dans l'extension GDPR Cookie Compliance (cookies tiers), et part seulement avec l'accord du visiteur.
 * Le conteneur compte une demande quand le visiteur arrive sur /merci/, et un appel quand le texte cliqué contient le numéro de téléphone.
 */
if (!defined('ABSPATH')) exit;
const BPT_MERCI = '/merci/';

add_action('wp_enqueue_scripts', function () {
    wp_add_inline_script('bpt-site', 'window.bptMerci=' . wp_json_encode(home_url(BPT_MERCI)) . ';', 'before');
}, 21);

/** Copie de test : aucun suivi, sinon les essais compteraient comme de vraies demandes dans Analytics et Google Ads. Pour essayer le suivi : define('BPT_SUIVI_TEST', true) dans wp-config.php. */
function bpt_suivi_coupe() { return !bpt_site_public() && !(defined('BPT_SUIVI_TEST') && BPT_SUIVI_TEST); }
add_filter('gdpr_filter_scripts_before_insert', function ($json) {
    $d = bpt_suivi_coupe() ? json_decode((string) $json, true) : null;
    if (!is_array($d)) return $json;
    array_walk_recursive($d, function (&$v) { if (is_string($v)) $v = ''; });
    return wp_json_encode($d);
}, 99);

/** Ce qui empêcherait le suivi de fonctionner. Liste vide : tout est en place. */
function bpt_suivi_problemes() {
    $p = array();
    if (!class_exists('Moove_GDPR_Content')) return array('L’extension GDPR Cookie Compliance est désactivée : aucun suivi, et pas de bandeau de témoins.');
    $o = (array) get_option((new Moove_GDPR_Content())->moove_gdpr_get_option_name(), array());
    if (empty($o['moove_gdpr_third_party_cookies_enable']) || !str_contains(maybe_serialize($o), 'GTM-')) $p[] = 'Google Tag Manager est absent de GDPR Cookie Compliance (onglet Cookies tiers).';
    $m = get_page_by_path(trim(BPT_MERCI, '/'));
    if (!$m || $m->post_status !== 'publish') $p[] = 'La page /merci/ n’est pas publiée : les demandes ne seraient plus comptées.';
    return $p;
}
add_action('admin_notices', function () {
    if (!current_user_can('manage_options')) return;
    if ($p = bpt_suivi_problemes()) echo '<div class="notice notice-error"><p><b>Suivi des demandes :</b> ' . esc_html(implode(' ', $p)) . '</p></div>';
    elseif (bpt_suivi_coupe()) echo '<div class="notice notice-info"><p>Copie de test : Google Tag Manager est coupé ici pour ne pas fausser vos statistiques. Il repart tout seul sur cbedard.com.</p></div>';
});
