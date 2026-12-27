<?php
/** Page dessinée : le contenu occupe toute la largeur. Autre page : en-tête, sommaire et formulaire ajoutés par le thème. */
get_header();
while (have_posts()) { the_post(); bpt_page_libre() ? the_content() : get_template_part('article'); }
get_footer();
