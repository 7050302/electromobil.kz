<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
?>
<section class="ev-page-head">
  <div class="ev-container">
    <h1><?= I18n::t('guides_title', $lang) ?></h1>
    <p class="ev-muted"><?= htmlspecialchars($description, ENT_QUOTES, 'UTF-8') ?></p>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-guides-grid">
      <?php foreach ($guides as $g): ?>
        <a class="ev-guide-card" href="<?= htmlspecialchars(I18n::url('/gidy/' . $g['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <span class="ev-guide-time"><?= (int) $g['read_min'] ?> <?= I18n::t('min', $lang) ?></span>
          <h2><?= htmlspecialchars($isKk ? $g['title_kk'] : $g['title_ru'], ENT_QUOTES, 'UTF-8') ?></h2>
          <p><?= htmlspecialchars($isKk ? $g['summary_kk'] : $g['summary_ru'], ENT_QUOTES, 'UTF-8') ?></p>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>
