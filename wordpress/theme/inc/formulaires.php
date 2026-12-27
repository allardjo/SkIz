<?php
/** Formulaires Contact Form 7 aux couleurs du site. */
if (!defined('ABSPATH')) exit;
add_filter('wpcf7_autop_or_not', '__return_false');

/** Retrouve un formulaire par sa clé : l'importation note le numéro, qu'il soit d'origine ou nouveau. */
function bpt_formulaire($cle, $classe, $id = '') {
    $n = (int) (get_option('bpt_formulaires', array())[$cle] ?? 0);
    if (!$n || !function_exists('wpcf7_contact_form') || !wpcf7_contact_form($n))
        return '<div class="' . esc_attr($classe) . '"' . ($id ? ' id="' . esc_attr($id) . '"' : '') . '><h2>Parlez-nous de votre projet</h2><p class="sous">Appelez-nous, un spécialiste vous répond.</p><a class="btn btn-r" href="tel:+14507539426" data-track="call_tracking">' . BPT_TEL . '</a></div>';
    return do_shortcode('[contact-form-7 id="' . $n . '" html_class="' . esc_attr($classe) . '"' . ($id ? ' html_id="' . esc_attr($id) . '"' : '') . ']');
}
/** [bpt_rappel titre="" texte="" question="" choix="A|B|C" nom="Nom" note="Urgence?" classe=""] */
add_shortcode('bpt_rappel', function ($a) {
    $a = shortcode_atts(array('titre' => 'Demande de service', 'texte' => 'Un technicien vous rappelle rapidement.', 'question' => '', 'choix' => '', 'nom' => 'Nom', 'note' => 'Urgence?', 'classe' => 'devis-carte reveal d2'), $a);
    static $rang = 0; $rang++;
    $h = bpt_formulaire('rappel', $a['classe'], $rang === 1 ? 'soumission' : "soumission-$rang");
    $titre = '<h2>' . esc_html($a['titre']) . '</h2><p class="sous">' . esc_html($a['texte']) . '</p>';
    if (str_starts_with($a['classe'], 'devis ')) $titre = '<div class="tt"><h2>' . esc_html($a['titre']) . '</h2><p>' . esc_html($a['texte']) . '</p></div>';
    $besoin = '';
    if ($a['choix']) {
        $besoin = '<div class="champ"><label for="besoin-' . $rang . '">' . esc_html($a['question']) . '</label><select id="besoin-' . $rang . '" name="your-besoin">';
        foreach (explode('|', $a['choix']) as $c) $besoin .= '<option>' . esc_html($c) . '</option>';
        $besoin .= '</select></div>';
    }
    $note = $a['note'] ? '<p class="note">' . esc_html($a['note']) . ' <a href="tel:+14507539426" data-track="call_tracking">Appelez le <span class="nw">' . BPT_TEL . '</span></a></p>' : '';
    return strtr($h, array('<!--titre-->' => $titre, '<!--besoin-->' => $besoin, '<!--note-->' => $note, '>Nom</label>' => '>' . esc_html($a['nom']) . '</label>', 'rappel-nom' => "rappel-nom-$rang", 'rappel-tel' => "rappel-tel-$rang"));
});

/** Choix de projet offerts par défaut, et pages où la carte reste une demande de service (projets.json, partagé avec les maquettes). */
function bpt_projets() { static $p; return $p ??= json_decode(file_get_contents(get_theme_file_path('inc/projets.json')), true); }
/**
 * [bpt_depart titre="" question="" choix="Nom=clé|Nom=clé" note="Une panne?" classe=""]
 * Premier pas de la soumission : projet et ville seulement, puis la page de soumission s'ouvre à l'étape suivante.
 * Un seul formulaire ramasse donc les demandes de prix, avec toutes les informations pour le suivi.
 */
add_shortcode('bpt_depart', function ($a) {
    $a = shortcode_atts(array('titre' => 'Votre soumission gratuite', 'texte' => 'Sans engagement, environ 2 minutes.', 'question' => 'Votre projet', 'choix' => '', 'note' => 'Une panne?', 'classe' => 'devis-carte reveal d2'), $a);
    static $rang = 0; $rang++; $n = $rang === 1 ? '' : "-$rang";
    if ($a['choix']) $choix = array_map(fn($c) => array_reverse(explode('=', $c, 2) + array('', '')), explode('|', $a['choix']));
    else {
        $choix = bpt_projets()['choix']; $premier = bpt_projets()['premier'][bpt_chemin_page()] ?? '';
        if ($premier) { $choix = array_values(array_filter($choix, fn($c) => $c[1] !== 'Choisir')); usort($choix, fn($x, $y) => ($x[1] !== $premier) <=> ($y[1] !== $premier)); }
    }
    $o = '';
    foreach ($choix as [$cle, $nom]) $o .= '<option value="' . esc_attr(in_array($nom, array('Choisir', 'Je ne sais pas encore'), true) ? $cle : "$cle|$nom") . '">' . esc_html($nom) . '</option>';
    $t = '<h2>' . esc_html($a['titre']) . '</h2>';
    $t = str_starts_with($a['classe'], 'devis ') ? '<div class="tt">' . $t . '<p>' . esc_html($a['texte']) . '</p></div>' : $t . '<p class="sous">' . esc_html($a['texte']) . '</p>';
    return '<form class="' . esc_attr($a['classe']) . '" id="depart' . $n . '" action="' . esc_url(home_url('/soumission/#soum')) . '" method="get" data-depart>' . $t
        . '<div class="champ"><label for="depart-projet' . $n . '">' . esc_html($a['question']) . '</label><select id="depart-projet' . $n . '" name="bp_projet">' . $o . '</select></div>'
        . '<div class="champ"><label for="depart-ville' . $n . '">Ville du projet</label><input id="depart-ville' . $n . '" name="bp_ville" autocomplete="address-level2" maxlength="80" placeholder="Joliette"></div>'
        . '<button class="btn btn-r" type="submit">Commencer <svg class="ico fl" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>'
        . ($a['note'] ? '<p class="note">' . esc_html($a['note']) . ' <a href="tel:+14507539426" data-track="call_tracking">Appelez le <span class="nw">' . BPT_TEL . '</span></a></p>' : '') . '</form>';
});
function bpt_chemin_page() { return (string) wp_parse_url((string) get_permalink(get_queried_object_id()), PHP_URL_PATH); }
/** Colonne de droite des pages de texte et des articles. */
function bpt_carte_cote() {
    $service = bpt_projets()['service'][bpt_chemin_page()] ?? null; $classe = 'devis-carte mini reveal d1';
    return do_shortcode($service ? '[bpt_rappel titre="Demande de service" texte="Un technicien vous rappelle rapidement." question="Votre besoin" choix="' . implode('|', $service) . "\" classe=\"$classe\"]" : "[bpt_depart classe=\"$classe\"]");
}
add_shortcode('bpt_formulaire', fn($a) => bpt_formulaire(sanitize_key($a['cle'] ?? ''), $a['classe'] ?? '', $a['id'] ?? ''));

/**
 * Soumission et carrières : les formulaires d'origine (même numéro, mêmes champs, mêmes courriels, même lien avec le CRM)
 * s'affichent dans la nouvelle mise en page. Tout champ ajouté plus tard au formulaire apparaît à l'endroit {{reste}}.
 */
add_filter('wpcf7_form_elements', function ($html) {
    $f = wpcf7_get_current_contact_form(); if (!$f) return $html;
    $cle = array_search($f->id(), array_map('intval', get_option('bpt_formulaires', array())), true);
    if (!in_array($cle, array('soumission', 'carrieres'), true)) return $html;
    $brut = array(); preg_match_all('~\[([a-z][\w*]*)\s+([\w-]+)[^\]]*\]~i', $f->prop('form'), $m, PREG_SET_ORDER);
    foreach ($m as $t) if (rtrim($t[1], '*') !== 'submit') $brut[$t[2]] = $t;
    $rendu = function ($nom) use (&$brut) { if (!isset($brut[$nom])) return ''; $h = WPCF7_FormTagsManager::get_instance()->replace_all($brut[$nom][0]); unset($brut[$nom]); return $h; };
    $valeurs = function ($nom) use ($f, &$brut) { unset($brut[$nom]); $t = $f->scan_form_tags(array('name' => $nom)); return $t ? $t[0]->values : array(); };
    $multiple = fn($nom) => ($t = $f->scan_form_tags(array('name' => $nom))) && $t[0]->basetype === 'checkbox' && !$t[0]->has_option('exclusive');
    $h = preg_replace_callback('~\{\{(champ|cartes|liste):([\w-]+)(?::([\w-]+))?(?::([^}]+))?\}\}~u', function ($x) use ($rendu, $valeurs, $multiple) {
        [, $genre, $nom] = $x; $opt = $x[3] ?? '';
        if ($genre === 'champ') return preg_replace('~<(input|textarea|select)\b(?![^>]*\sid=)~', '<$1 id="' . esc_attr($opt) . '"', $rendu($nom), 1);
        $plusieurs = $multiple($nom) ? '[]' : ''; $h = '';
        if ($genre === 'liste') {
            foreach ($valeurs($nom) as $v) $h .= '<option value="' . esc_attr($v) . '">' . esc_html($v) . '</option>';
            return '<span class="wpcf7-form-control-wrap" data-name="' . esc_attr($nom) . '"><select id="' . esc_attr($opt) . '" name="' . esc_attr($nom . $plusieurs) . '"><option value="">' . esc_html($x[4] ?? 'Choisir') . '</option>' . $h . '</select></span>';
        }
        foreach ($valeurs($nom) as $i => $v) $h .= '<div class="cr"><input type="radio" id="' . esc_attr("$nom-$i") . '" name="' . esc_attr($nom) . '" value="' . esc_attr($v) . '"' . ($opt === '1' && !$i ? ' checked' : '') . '><label for="' . esc_attr("$nom-$i") . '">' . esc_html($v) . '</label></div>';
        return $h;
    }, file_get_contents(get_theme_file_path("formulaires/$cle.html")));
    $fichiers = ''; foreach ($brut as $nom => $t) if (preg_match('~file~', $t[1])) $fichiers .= $rendu($nom);
    $h = str_replace('{{fichiers}}', $fichiers, $h);
    $reste = ''; foreach (array_keys($brut) as $nom) $reste .= $rendu($nom);
    return str_replace('{{reste}}', $reste, $h);
}, 5);
