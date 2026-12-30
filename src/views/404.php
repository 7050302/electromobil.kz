<?php
declare(strict_types=1);
?>
<section class="ev-section">
  <div class="ev-container ev-narrow" style="text-align:center;padding:4rem 0;">
    <span class="ev-badge">404</span>
    <h1><?= I18n::t('not_found_title', $lang) ?></h1>
    <p class="ev-muted"><?= I18n::t('not_found_sub', $lang) ?></p>
    <div class="ev-hero-cta" style="justify-content:center;">
      <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-btn ev-btn-primary"><?= I18n::t('back_home', $lang) ?></a>
      <a href="<?= htmlspecialchars(I18n::url('/catalog/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-btn ev-btn-outline"><?= I18n::t('nav_catalog', $lang) ?></a>
    </div>
  </div>
</section>
