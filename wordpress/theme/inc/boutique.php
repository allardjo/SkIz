<?php
/** WooCommerce chargé seulement dans la boutique. */
if (!defined('ABSPATH')) exit;
add_action('wp_enqueue_scripts', function () {
    if (!function_exists('is_woocommerce') || is_woocommerce() || is_cart() || is_checkout() || is_account_page() || is_page('boutique-web')) return;
    foreach (array('woocommerce-general', 'woocommerce-layout', 'woocommerce-smallscreen', 'woocommerce-inline', 'wc-blocks-style', 'brands-styles') as $s) wp_dequeue_style($s);
    foreach (array('woocommerce', 'wc-cart-fragments', 'wc-add-to-cart', 'wc-order-attribution', 'sourcebuster-js', 'wc-jquery-blockui', 'jquery-blockui', 'js-cookie', 'wc-js-cookie') as $s) wp_dequeue_script($s);
}, 100);
// Le thème affiche déjà le titre de la page (un seul H1).
add_filter('woocommerce_show_page_title', '__return_false');
add_action('init', function () { remove_action('woocommerce_single_product_summary', 'woocommerce_template_single_title', 5); });
