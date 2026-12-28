<!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo('charset'); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="bpt-saut" href="#contenu">Aller au contenu</a>
<header class="site" id="entete">
  <div class="wrap barre">
    <a class="logo" href="<?php echo bpt_url('/'); ?>" aria-label="Bédard — Performance thermique"><img class="on-dark" src="<?php echo esc_url(get_theme_file_uri('img/logo-beige.svg')); ?>" alt="Bédard, performance thermique"><img class="on-light" src="<?php echo esc_url(get_theme_file_uri('img/logo-marine.svg')); ?>" alt=""></a>
    <nav id="bn-nav" aria-label="Navigation principale">
<?php foreach (bpt_arbre_menu('principal') as $rubrique) :
    if (!$rubrique->enfants) { echo '<a class="bn-careers" href="' . esc_url($rubrique->url) . '">' . esc_html($rubrique->title) . "</a>\n"; continue; } ?>
      <details name="categories"><summary><?php echo esc_html($rubrique->title); ?></summary><div class="bn-panel">
<?php   foreach ($rubrique->enfants as $colonne) :
            if (in_array('carte', (array) $colonne->classes, true)) :
                $photo = get_post_meta($colonne->ID, '_bpt_photo', true); ?>
        <a class="bn-card" href="<?php echo esc_url($colonne->url); ?>"><?php if ($photo) : ?><img alt="" loading="lazy" src="<?php echo esc_url(get_theme_file_uri($photo)); ?>"><?php endif; ?><b><?php echo esc_html($colonne->title); ?></b><span><?php echo esc_html($colonne->description); ?></span></a>
<?php       elseif (!$colonne->enfants) : ?>
        <a class="bn-tout" href="<?php echo esc_url($colonne->url); ?>"><?php echo esc_html($colonne->title); ?></a>
<?php       else : ?>
        <div><strong><?php echo esc_html($colonne->title); ?></strong><?php foreach ($colonne->enfants as $lien) echo '<a href="' . esc_url($lien->url) . '">' . esc_html($lien->title) . '</a>'; ?></div>
<?php       endif;
        endforeach; ?>
      </div></details>
<?php endforeach; ?>
      <a class="bn-mobile" href="<?php echo bpt_url('/demande-service/'); ?>">Demander un service</a>
      <a class="bn-mobile" href="<?php echo bpt_url('/contact-climatisation-joliette/'); ?>">Nous joindre</a>
      <a class="bn-mobile" href="tel:+14507539426">Urgence 24 h · <?php echo BPT_TEL; ?></a>
      <a class="bn-mobile btn btn-r" href="<?php echo bpt_url('/soumission/'); ?>">Demander une soumission</a>
    </nav>
    <div class="actions">
      <a class="tel" aria-label="Appeler le <?php echo BPT_TEL; ?>" href="tel:+14507539426" data-track="call_tracking"><?php echo bpt_ico(BPT_ICO_TEL); ?><span><span class="nw"><?php echo BPT_TEL; ?></span></span></a>
      <a class="btn btn-r" href="<?php echo bpt_url('/soumission/'); ?>">Demander une soumission</a>
      <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="bn-nav"><svg class="ico ouvre" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="ico ferme" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    </div>
  </div>
</header>
<main id="contenu">
