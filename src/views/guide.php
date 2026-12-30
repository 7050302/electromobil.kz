<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
$sections = $isKk ? $guide['sections_kk'] : $guide['sections_ru'];
?>
<article class="ev-article">
  <section class="ev-page-head">
    <div class="ev-container ev-narrow">
      <nav class="ev-crumbs">
        <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Басты бет' : 'Главная' ?></a> /
        <a href="<?= htmlspecialchars(I18n::url('/gidy/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_guides', $lang) ?></a>
      </nav>
      <span class="ev-badge"><?= (int) $guide['read_min'] ?> <?= I18n::t('min', $lang) ?></span>
      <h1><?= htmlspecialchars($isKk ? $guide['title_kk'] : $guide['title_ru'], ENT_QUOTES, 'UTF-8') ?></h1>
      <p class="ev-lead"><?= htmlspecialchars($isKk ? $guide['summary_kk'] : $guide['summary_ru'], ENT_QUOTES, 'UTF-8') ?></p>
    </div>
  </section>

  <section class="ev-section">
    <div class="ev-container ev-narrow">
      <?php foreach ($sections as $sec): ?>
        <div class="ev-article-block">
          <h2><?= htmlspecialchars($sec['h'], ENT_QUOTES, 'UTF-8') ?></h2>
          <p><?= htmlspecialchars($sec['p'], ENT_QUOTES, 'UTF-8') ?></p>
        </div>
      <?php endforeach; ?>

      <div class="ev-partner-banner ev-mt">
        <div>
          <h3><?= $isKk ? 'Өз қалаңыз үшін үнемді есептеңіз' : 'Посчитайте выгоду для вашего города' ?></h3>
          <p class="ev-muted"><?= $isKk ? '21 қала тарифі, АИ-95 және 5 жылдық TCO.' : 'Тарифы 21 города РК, АИ-95 и окупаемость за 5 лет.' ?></p>
        </div>
        <a href="<?= htmlspecialchars(I18n::url('/kalkulyator/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-btn ev-btn-primary"><?= I18n::t('nav_calc', $lang) ?></a>
      </div>
    </div>
  </section>
</article>
