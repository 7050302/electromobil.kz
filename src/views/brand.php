<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
?>
<section class="ev-page-head">
  <div class="ev-container">
    <nav class="ev-crumbs">
      <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Басты бет' : 'Главная' ?></a> /
      <a href="<?= htmlspecialchars(I18n::url('/catalog/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_catalog', $lang) ?></a> /
      <span><?= htmlspecialchars($brand['name'], ENT_QUOTES, 'UTF-8') ?></span>
    </nav>
    <h1><?= htmlspecialchars($brand['name'], ENT_QUOTES, 'UTF-8') ?> — <?= $isKk ? 'Қазақстандағы электромобильдер' : 'электромобили в Казахстане' ?></h1>
    <p class="ev-muted"><?= htmlspecialchars($isKk ? $brand['desc_kk'] : $brand['desc_ru'], ENT_QUOTES, 'UTF-8') ?></p>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-grid">
      <?php foreach ($models as $m): ?>
        <?php require __DIR__ . '/_card.php'; ?>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <h2><?= $isKk ? 'Басқа электромобиль маркалары' : 'Другие EV-бренды в Казахстане' ?></h2>
    <div class="ev-chips">
      <?php foreach ($brands as $b): ?>
        <a class="ev-chip <?= $b['slug'] === $brand['slug'] ? 'active' : '' ?>" href="<?= htmlspecialchars(I18n::url('/catalog/' . $b['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <?= htmlspecialchars($b['name'], ENT_QUOTES, 'UTF-8') ?>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>
