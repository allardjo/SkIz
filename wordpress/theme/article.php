<?php
// Ancienne page pas encore réécrite : son titre H1 devient un H2, le thème affiche déjà le H1.
$contenu = preg_replace('~<(/?)h1\b~i', '<$1h2', apply_filters('the_content', get_the_content()));
$large = is_page('boutique-web') || (function_exists('is_cart') && (is_cart() || is_checkout() || is_account_page()));
$pastille = get_post_meta(get_the_ID(), '_bpt_pastille', true) ?: (is_single() ? 'Conseils' : '');
preg_match_all('~<h2\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</h2>~s', $contenu, $titres, PREG_SET_ORDER);
bpt_entete_page(get_the_title(), has_excerpt() ? get_the_excerpt() : '', $pastille);
if ($large) { echo '<section><div class="wrap bpt-boutique">' . $contenu . '</div></section>'; return; }
?>
<section class="art-section"><div class="wrap art-layout">
  <article class="prose"><?php echo $contenu; ?></article>
  <aside class="cote">
<?php if (count($titres) > 1) : ?>
    <nav class="toc" aria-label="Dans cette page"><b>Dans cette page</b><?php foreach ($titres as $t) echo '<a href="#' . esc_attr($t[1]) . '">' . esc_html(wp_strip_all_tags($t[2])) . '</a>'; ?></nav>
<?php endif; ?>
    <?php echo do_shortcode('[bpt_rappel classe="devis-carte mini reveal d1"]'); ?>
  </aside>
</div></section>
<?php bpt_appel_final();
