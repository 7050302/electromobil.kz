<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
?>
<section class="ev-hero">
  <div class="ev-container ev-hero-grid">
    <div>
      <span class="ev-badge"><?= I18n::t('hero_badge', $lang) ?></span>
      <h1><?= I18n::t('hero_title', $lang) ?></h1>
      <p class="ev-hero-sub"><?= I18n::t('hero_sub', $lang) ?></p>
      <div class="ev-hero-cta">
        <a href="<?= htmlspecialchars(I18n::url('/catalog/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-btn ev-btn-primary"><?= I18n::t('btn_catalog', $lang) ?></a>
        <a href="<?= htmlspecialchars(I18n::url('/kalkulyator/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-btn ev-btn-outline"><?= I18n::t('btn_calc', $lang) ?></a>
      </div>
    </div>
    <div class="ev-hero-stats">
      <div class="ev-stat-box">
        <strong><?= count($models) ?></strong>
        <span><?= $isKk ? 'EV және PHEV моделі' : 'моделей EV и PHEV' ?></span>
      </div>
      <div class="ev-stat-box">
        <strong>−25°C</strong>
        <span><?= $isKk ? 'Қазақстан қысына есеп' : 'реальный зимний расчёт' ?></span>
      </div>
      <div class="ev-stat-box">
        <strong>~6 ₸</strong>
        <span><?= $isKk ? 'үйде 1 км жүру құны' : 'стоимость 1 км дома' ?></span>
      </div>
      <div class="ev-stat-box">
        <strong><?= count($cities) ?></strong>
        <span><?= $isKk ? 'Қазақстан қаласы' : 'город РК по тарифам' ?></span>
      </div>
    </div>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-section-head">
      <h2><?= I18n::t('popular_hubs', $lang) ?></h2>
    </div>
    <div class="ev-chips">
      <?php foreach ($hubs as $h): ?>
        <a class="ev-chip" href="<?= htmlspecialchars(I18n::url('/podborki/' . $h['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <?= htmlspecialchars($isKk ? $h['h1_kk'] : $h['h1_ru'], ENT_QUOTES, 'UTF-8') ?>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-section-head">
      <h2><?= $isKk ? 'Қазақстандағы танымал электромобильдер мен гибридтер' : 'Хиты электромобилей и гибридов в Казахстане' ?></h2>
      <a href="<?= htmlspecialchars(I18n::url('/catalog/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-link-arrow">
        <?= $isKk ? 'Барлық 52 модель' : 'Все 52 модели' ?> →
      </a>
    </div>
    <div class="ev-grid">
      <?php foreach ($featured as $m): ?>
        <?php require __DIR__ . '/_card.php'; ?>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <div class="ev-section-head">
      <h2><?= $isKk ? 'Маркалар бойынша каталог' : 'Каталог по брендам' ?></h2>
    </div>
    <div class="ev-brand-grid">
      <?php foreach ($brands as $b):
        $cnt = count(Data::modelsByBrand($b['slug']));
      ?>
        <a class="ev-brand-card" href="<?= htmlspecialchars(I18n::url('/catalog/' . $b['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <span class="ev-brand-dot" style="background:<?= htmlspecialchars($b['accent'], ENT_QUOTES, 'UTF-8') ?>"></span>
          <div>
            <strong><?= htmlspecialchars($b['name'], ENT_QUOTES, 'UTF-8') ?></strong>
            <small><?= $cnt ?> <?= $isKk ? 'модель' : 'мод.' ?> · <?= htmlspecialchars($isKk ? $b['country_kk'] : $b['country_ru'], ENT_QUOTES, 'UTF-8') ?></small>
          </div>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-section-head">
      <h2><?= I18n::t('guides_title', $lang) ?></h2>
      <a href="<?= htmlspecialchars(I18n::url('/gidy/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-link-arrow"><?= $isKk ? 'Барлық гидтер' : 'Все гиды' ?> →</a>
    </div>
    <div class="ev-guides-grid">
      <?php foreach ($guides as $g): ?>
        <a class="ev-guide-card" href="<?= htmlspecialchars(I18n::url('/gidy/' . $g['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <span class="ev-guide-time"><?= (int) $g['read_min'] ?> <?= I18n::t('min', $lang) ?></span>
          <h3><?= htmlspecialchars($isKk ? $g['title_kk'] : $g['title_ru'], ENT_QUOTES, 'UTF-8') ?></h3>
          <p><?= htmlspecialchars($isKk ? $g['summary_kk'] : $g['summary_ru'], ENT_QUOTES, 'UTF-8') ?></p>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>
