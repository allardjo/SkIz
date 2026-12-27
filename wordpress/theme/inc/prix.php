<?php
/** Prix et garantie : une seule source, modifiable dans WordPress (menu « Prix Bédard »). */
if (!defined('ABSPATH')) exit;

function bpt_prix_defaut() { static $d; return $d ??= json_decode(file_get_contents(get_theme_file_path('inc/prix.json')), true); }
function bpt_prix() { return array_replace_recursive(bpt_prix_defaut(), (array) get_option('bpt_prix', array())); }
function bpt_argent($n) { return number_format((int) $n, 0, '', "\u{00a0}") . "\u{00a0}$"; }
function bpt_fourchette($l) { return bpt_argent($l['min']) . ' à ' . bpt_argent($l['max']); }
function bpt_format($l) { return str_replace(' ', "\u{00a0}", $l['format']); }

/** [bpt_prix cle="mur"] : mur, mur_9 à mur_24, mur_liste, mur_tableau, multi_2, cen_2, cen_3, conditions, garantie, grille */
add_shortcode('bpt_prix', function ($a) {
    $p = bpt_prix(); $c = $a['cle'] ?? ''; $m = $p['murales'];
    switch ($c) {
        case 'mur': return bpt_fourchette(array('min' => min(array_column($m, 'min')), 'max' => max(array_column($m, 'max'))));
        case 'mur_liste': return implode('; ', array_map(fn($l) => bpt_format($l) . ', ' . bpt_fourchette($l), $m));
        case 'mur_tableau': return implode('', array_map(fn($l) => '<tr><th>' . bpt_format($l) . '</th><td>' . bpt_fourchette($l) . '</td></tr>', $m));
        case 'multi_2': return bpt_fourchette($p['multizones'][0]);
        case 'cen_2': return bpt_fourchette($p['centrales'][0]);
        case 'cen_3': return bpt_fourchette($p['centrales'][1]);
        case 'conditions': return esc_html($p['conditions']);
        case 'garantie': return esc_html($p['garantie']);
        case 'grille':
            $carte = fn($t, $u, $lignes, $grand = '') => '<div class="bp-card' . $grand . '"><a href="' . bpt_url($u) . '">' . $t . ' <span aria-hidden="true">→</span></a><dl>'
                . implode('', array_map(fn($l) => '<div><dt>' . bpt_format($l) . '</dt><dd>' . bpt_fourchette($l) . '</dd></div>', $lignes)) . '</dl></div>';
            return '<div class="bp-grid">' . $carte('Thermopompe murale', '/produits/chauffage/thermopompes-murales/', $m, ' bp-large')
                . $carte('Multizone', '/produits/chauffage/thermopompes-multizones/', $p['multizones']) . $carte('Centrale', '/produits/chauffage/thermopompes-centrales/', $p['centrales']) . '</div>';
    }
    if (preg_match('~^mur_(\d+)$~', $c, $x)) foreach ($m as $l) if ((int) $l['format'] === (int) $x[1]) return bpt_fourchette($l);
    return '';
});

add_action('admin_menu', fn() => add_menu_page('Prix Bédard', 'Prix Bédard', 'edit_pages', 'bpt-prix', 'bpt_page_prix', 'dashicons-money-alt', 21));
function bpt_page_prix() {
    if (!current_user_can('edit_pages')) return;
    $p = bpt_prix();
    if (isset($_POST['bpt_prix']) && check_admin_referer('bpt_prix')) {
        $n = wp_unslash($_POST['bpt_prix']); $neuf = array(); $erreur = false;
        foreach (array('murales', 'multizones', 'centrales') as $g) foreach ($p[$g] as $i => $l) {
            $min = absint(preg_replace('~\D~', '', $n[$g][$i]['min'] ?? '')); $max = absint(preg_replace('~\D~', '', $n[$g][$i]['max'] ?? ''));
            if (!$min || $max < $min) { $erreur = true; $min = $l['min']; $max = $l['max']; }
            $neuf[$g][$i] = array('format' => $l['format'], 'min' => $min, 'max' => $max);
        }
        foreach (array('conditions', 'garantie') as $c) $neuf[$c] = sanitize_textarea_field($n[$c] ?? '') ?: $p[$c];
        update_option('bpt_prix', $neuf); $p = bpt_prix();
        do_action('litespeed_purge_all');
        echo '<div class="notice notice-' . ($erreur ? 'error' : 'success') . '"><p>' . ($erreur ? 'Une fourchette était vide ou inversée : elle n’a pas été changée.' : 'Prix enregistrés. Ils sont à jour partout sur le site.') . '</p></div>';
    }
    echo '<div class="wrap"><h1>Prix et garantie</h1><p>Un changement ici s’applique à toutes les pages, aux questions fréquentes et aux données lues par Google.</p><form method="post">';
    wp_nonce_field('bpt_prix');
    foreach (array('murales' => 'Thermopompes murales', 'multizones' => 'Multizones', 'centrales' => 'Thermopompes centrales') as $g => $t) {
        echo "<h2>$t</h2><table class=\"widefat striped\" style=\"max-width:560px\"><thead><tr><th>Format</th><th>De (\$)</th><th>À (\$)</th></tr></thead><tbody>";
        foreach ($p[$g] as $i => $l) echo '<tr><td>' . esc_html($l['format']) . "</td><td><input type=\"number\" min=\"1\" name=\"bpt_prix[$g][$i][min]\" value=\"" . (int) $l['min'] . "\"></td><td><input type=\"number\" min=\"1\" name=\"bpt_prix[$g][$i][max]\" value=\"" . (int) $l['max'] . '"></td></tr>';
        echo '</tbody></table>';
    }
    echo '<h2>Textes</h2><p><label for="bpt-c"><b>Conditions, affichées près des prix</b></label><br><textarea id="bpt-c" name="bpt_prix[conditions]" rows="3" class="large-text">' . esc_textarea($p['conditions']) . '</textarea><br>La loi demande d’indiquer la durée de la garantie légale près du prix : gardez cette mention.</p>'
        . '<p><label for="bpt-g"><b>Garantie de main-d’œuvre</b></label><br><textarea id="bpt-g" name="bpt_prix[garantie]" rows="4" class="large-text">' . esc_textarea($p['garantie']) . '</textarea></p>';
    submit_button('Enregistrer les prix'); echo '</form></div>';
}
