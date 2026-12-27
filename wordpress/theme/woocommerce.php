<?php
get_header();
bpt_entete_page(is_product() ? get_the_title() : woocommerce_page_title(false), '', 'Boutique de filtres');
echo '<section><div class="wrap bpt-boutique">'; woocommerce_content(); echo '</div></section>';
get_footer();
