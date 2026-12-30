</main>
<footer class="pied"><div class="wrap">
  <div class="grille">
    <div><img class="logo" src="<?php echo esc_url(get_theme_file_uri('img/logo-beige.svg')); ?>" alt="Bédard, performance thermique" loading="lazy"><p>Chauffage, climatisation, ventilation et réfrigération à Joliette et dans Lanaudière. RBQ 2163-6048-78.</p></div>
<?php foreach (array('services' => 'Services', 'ressources' => 'Ressources') as $menu => $titre) : ?>
    <div><h4><?php echo $titre; ?></h4><ul><?php foreach (bpt_arbre_menu($menu) as $l) echo '<li><a href="' . esc_url($l->url) . '">' . esc_html($l->title) . '</a></li>'; ?></ul></div>
<?php endforeach; ?>
    <div><h4>Nous joindre</h4><ul><li>304, boulevard de l'Industrie<br>Joliette (Québec) J6E 8V2</li><li><a href="tel:+14507539426" data-track="call_tracking"><span class="nw"><?php echo BPT_TEL; ?></span></a></li><li><a href="tel:+18009530153" data-track="call_tracking"><span class="nw">1-800-953-0153</span></a></li><li><a href="mailto:info@cbedard.com">info@cbedard.com</a></li></ul></div>
  </div>
  <div class="legal"><span>© <?php echo esc_html(wp_date('Y')); ?> Entreprise De Réfrigération &amp; Climatisation Claude Bédard (1995) Inc. Tous droits réservés.</span><span><?php if (($v = get_page_by_path('politique-de-confidentialite')) && $v->post_status === 'publish') echo '<a href="' . esc_url(get_permalink($v)) . '">Confidentialité</a> · '; ?><a href="<?php echo bpt_url('/conditions-dutilisation/'); ?>">Conditions d'utilisation</a></span></div>
</div></footer>
<div class="barre-mobile"><a href="tel:+14507539426" data-track="call_tracking"><?php echo bpt_ico(BPT_ICO_TEL); ?>Appeler<span class="bpt-lu"> le <?php echo BPT_TEL; ?></span></a><a href="#soumission" data-repli="<?php echo bpt_url('/soumission/'); ?>">Soumission</a></div>
<?php wp_footer(); ?>
</body>
</html>
