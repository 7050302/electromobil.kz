<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
$h1 = $isKk ? $hub['h1_kk'] : $hub['h1_ru'];
$desc = $isKk ? $hub['desc_kk'] : $hub['desc_ru'];
?>
<section class="ev-page-head">
  <div class="ev-container">
    <nav class="ev-crumbs">
      <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Басты бет' : 'Главная' ?></a> /
      <a href="<?= htmlspecialchars(I18n::url('/catalog/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_catalog', $lang) ?></a> /
      <span><?= htmlspecialchars($h1, ENT_QUOTES, 'UTF-8') ?></span>
    </nav>
    <h1><?= htmlspecialchars($h1, ENT_QUOTES, 'UTF-8') ?></h1>
    <p class="ev-muted"><?= htmlspecialchars($desc, ENT_QUOTES, 'UTF-8') ?></p>
    <div class="ev-filter-count"><?= I18n::t('models_found', $lang) ?>: <strong><?= count($models) ?></strong></div>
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

<?php if (!empty($faq)): ?>
<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <h2><?= I18n::t('faq_title', $lang) ?></h2>
    <div class="ev-faq">
      <?php foreach ($faq as $idx => $item): ?>
        <details <?= $idx === 0 ? 'open' : '' ?>>
          <summary><?= htmlspecialchars($item['q'], ENT_QUOTES, 'UTF-8') ?></summary>
          <p><?= htmlspecialchars($item['a'], ENT_QUOTES, 'UTF-8') ?></p>
        </details>
      <?php endforeach; ?>
    </div>
  </div>
</section>
<?php endif; ?>

<section class="ev-section">
  <div class="ev-container">
    <h2><?= I18n::t('popular_hubs', $lang) ?></h2>
    <div class="ev-chips">
      <?php foreach ($hubs as $h): ?>
        <a class="ev-chip <?= $h['slug'] === $hub['slug'] ? 'active' : '' ?>" href="<?= htmlspecialchars(I18n::url('/podborki/' . $h['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <?= htmlspecialchars($isKk ? $h['h1_kk'] : $h['h1_ru'], ENT_QUOTES, 'UTF-8') ?>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>
