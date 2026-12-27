<?php
get_header();
bpt_entete_page('Cette page n’existe pas', 'L’adresse a peut-être changé. Voici où trouver ce que vous cherchez.', '');
echo '<section><div class="wrap"><div class="lies">';
foreach (array('/services/' => array('Nos services', 'Installation, réparation et entretien.'), '/soumission/' => array('Soumission gratuite', 'Un spécialiste vous rappelle.'), '/contact-climatisation-joliette/' => array('Nous joindre', 'Téléphone, courriel et adresse.')) as $u => $t)
    echo '<a class="lie" href="' . bpt_url($u) . '"><b>' . $t[0] . '</b><span>' . $t[1] . '</span></a>';
echo '</div></div></section>';
get_footer();
