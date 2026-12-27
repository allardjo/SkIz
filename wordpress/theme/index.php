<?php
/** Listes : catégories, recherche, archives. */
get_header();
bpt_entete_page(is_search() ? 'Résultats de recherche' : (wp_strip_all_tags(get_the_archive_title()) ?: 'Conseils'), '', '');
echo '<section><div class="wrap">' . bpt_liste_articles($GLOBALS['wp_query']) . get_the_posts_pagination(array('prev_text' => 'Précédent', 'next_text' => 'Suivant')) . '</div></section>';
bpt_appel_final();
get_footer();
