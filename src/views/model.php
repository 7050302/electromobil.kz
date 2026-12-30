<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
$priceMin = Data::formatPriceMln($model['price_min_kzt'], $lang);
$priceMax = Data::formatPriceMln($model['price_max_kzt'], $lang);
$channelKey = 'channel_' . $model['supply_channel'];
$pros = $isKk ? $model['pros_kk'] : $model['pros_ru'];
$cons = $isKk ? $model['cons_kk'] : $model['cons_ru'];
$highlight = $isKk ? $model['highlight_kk'] : $model['highlight_ru'];
?>
<section class="ev-page-head">
  <div class="ev-container">
    <nav class="ev-crumbs">
      <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Басты бет' : 'Главная' ?></a> /
      <a href="<?= htmlspecialchars(I18n::url('/catalog/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_catalog', $lang) ?></a> /
      <a href="<?= htmlspecialchars(I18n::url('/catalog/' . $brand['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= htmlspecialchars($brand['name'], ENT_QUOTES, 'UTF-8') ?></a> /
      <span><?= htmlspecialchars($model['name'], ENT_QUOTES, 'UTF-8') ?></span>
    </nav>

    <div class="ev-model-hero">
      <div class="ev-model-visual">
        <?= Data::renderModelVisual($model, $brandMap) ?>
      </div>
      <div class="ev-model-summary">
        <div class="ev-card-meta">
          <span class="ev-tag"><?= htmlspecialchars($model['powertrain'], ENT_QUOTES, 'UTF-8') ?></span>
          <span><?= I18n::t('body_' . $model['body'], $lang) ?></span>
          <span><?= I18n::t($channelKey, $lang) ?></span>
        </div>
        <h1><?= htmlspecialchars($model['name'], ENT_QUOTES, 'UTF-8') ?> <span class="ev-year"><?= (int) $model['year'] ?></span></h1>
        <?php if ($highlight !== ''): ?>
          <p class="ev-lead"><?= htmlspecialchars($highlight, ENT_QUOTES, 'UTF-8') ?></p>
        <?php endif; ?>
        <div class="ev-price-box">
          <span class="ev-spec-label"><?= $isKk ? 'Қазақстандағы нарықтық бағдар' : 'Рыночный ориентир в РК' ?></span>
          <div class="ev-price-big"><?= htmlspecialchars($priceMin . ' – ' . $priceMax, ENT_QUOTES, 'UTF-8') ?></div>
        </div>
        <div class="ev-hero-cta">
          <a href="<?= htmlspecialchars(I18n::url('/kalkulyator/', $lang) . '?model=' . urlencode($model['id']), ENT_QUOTES, 'UTF-8') ?>" class="ev-btn ev-btn-primary"><?= I18n::t('compare_gas', $lang) ?></a>
          <a href="#offers" class="ev-btn ev-btn-outline"><?= I18n::t('offers_title', $lang) ?></a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <h2><?= $isKk ? 'Қазақстан климатына арналған EV-паспорт' : 'EV-паспорт для климата Казахстана' ?></h2>
    <div class="ev-passport-grid">
      <div class="ev-pass-card ev-pass-winter">
        <span class="ev-spec-label"><?= I18n::t('winter_range', $lang) ?></span>
        <strong>~<?= (int) $model['range_winter_km'] ?> <?= I18n::t('km', $lang) ?></strong>
        <small><?= $isKk ? 'Астана (−25°C, пешпен)' : 'Астана (−25°C, с печкой)' ?></small>
      </div>
      <div class="ev-pass-card">
        <span class="ev-spec-label"><?= I18n::t('summer_range', $lang) ?></span>
        <strong>~<?= (int) $model['range_summer_km'] ?> <?= I18n::t('km', $lang) ?></strong>
        <small><?= I18n::t('cltc_range', $lang) ?>: <?= (int) $model['range_cltc_km'] ?> <?= I18n::t('km', $lang) ?></small>
      </div>
      <div class="ev-pass-card">
        <span class="ev-spec-label"><?= I18n::t('battery', $lang) ?></span>
        <strong><?= htmlspecialchars((string) $model['battery_kwh'], ENT_QUOTES, 'UTF-8') ?> <?= I18n::t('kwh', $lang) ?></strong>
        <small><?= htmlspecialchars($model['battery_chem'], ENT_QUOTES, 'UTF-8') ?> · <?= (int) $model['voltage_v'] ?>V</small>
      </div>
      <div class="ev-pass-card">
        <span class="ev-spec-label"><?= I18n::t('port', $lang) ?></span>
        <strong><?= htmlspecialchars($model['charge_port'], ENT_QUOTES, 'UTF-8') ?></strong>
        <small>AC <?= htmlspecialchars((string) $model['ac_kw'], ENT_QUOTES, 'UTF-8') ?> <?= I18n::t('kw', $lang) ?> · DC <?= (int) $model['dc_kw'] ?> <?= I18n::t('kw', $lang) ?></small>
      </div>
      <div class="ev-pass-card">
        <span class="ev-spec-label"><?= I18n::t('charge_fast', $lang) ?></span>
        <strong>~<?= (int) $model['charge_20_80_min'] ?> <?= I18n::t('min', $lang) ?></strong>
        <small><?= I18n::t('heat_pump', $lang) ?>: <?= $model['heat_pump'] ? I18n::t('yes', $lang) : I18n::t('no', $lang) ?></small>
      </div>
      <div class="ev-pass-card">
        <span class="ev-spec-label"><?= I18n::t('power', $lang) ?> / <?= I18n::t('drive', $lang) ?></span>
        <strong><?= (int) $model['power_hp'] ?> <?= I18n::t('hp', $lang) ?></strong>
        <small><?= htmlspecialchars($model['drive'], ENT_QUOTES, 'UTF-8') ?> · 0–100: <?= htmlspecialchars((string) $model['accel_0_100'], ENT_QUOTES, 'UTF-8') ?> <?= I18n::t('sec', $lang) ?></small>
      </div>
    </div>
  </div>
</section>

<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <h2><?= I18n::t('trims_title', $lang) ?></h2>
    <div class="ev-table-wrap">
      <table class="ev-table">
        <thead>
          <tr>
            <th><?= $isKk ? 'Жинақтама' : 'Комплектация' ?></th>
            <th><?= I18n::t('battery', $lang) ?></th>
            <th><?= I18n::t('drive', $lang) ?></th>
            <th><?= I18n::t('power', $lang) ?></th>
            <th><?= $isKk ? 'Бағдарлы баға' : 'Ориентир цены' ?></th>
          </tr>
        </thead>
        <tbody>
          <?php foreach ($model['trims'] as $tr): ?>
            <tr>
              <td><strong><?= htmlspecialchars($tr['name'], ENT_QUOTES, 'UTF-8') ?></strong></td>
              <td><?= htmlspecialchars((string) $tr['battery_kwh'], ENT_QUOTES, 'UTF-8') ?> <?= I18n::t('kwh', $lang) ?></td>
              <td><?= htmlspecialchars($tr['drive'], ENT_QUOTES, 'UTF-8') ?></td>
              <td><?= (int) $tr['power_hp'] ?> <?= I18n::t('hp', $lang) ?></td>
              <td><strong><?= htmlspecialchars(Data::formatKzt((int) $tr['price_kzt']), ENT_QUOTES, 'UTF-8') ?></strong></td>
            </tr>
          <?php endforeach; ?>
        </tbody>
      </table>
    </div>

    <div class="ev-pros-cons">
      <div class="ev-box">
        <h3>✓ <?= I18n::t('pros_title', $lang) ?></h3>
        <ul>
          <?php foreach ($pros as $p): ?>
            <li><?= htmlspecialchars($p, ENT_QUOTES, 'UTF-8') ?></li>
          <?php endforeach; ?>
        </ul>
      </div>
      <div class="ev-box">
        <h3>! <?= I18n::t('cons_title', $lang) ?></h3>
        <ul>
          <?php foreach ($cons as $c): ?>
            <li><?= htmlspecialchars($c, ENT_QUOTES, 'UTF-8') ?></li>
          <?php endforeach; ?>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="ev-section" id="offers">
  <div class="ev-container">
    <div class="ev-partner-banner">
      <div>
        <h2><?= I18n::t('offers_title', $lang) ?></h2>
        <p class="ev-muted"><?= I18n::t('offers_sub', $lang) ?></p>
      </div>
      <a href="<?= htmlspecialchars(I18n::url('/partneram/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-btn ev-btn-primary"><?= I18n::t('offers_cta', $lang) ?></a>
    </div>
  </div>
</section>

<?php if (!empty($related)): ?>
<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <h2><?= $isKk ? 'Ұқсас электромобильдер' : 'Похожие модели для сравнения' ?></h2>
    <div class="ev-grid">
      <?php foreach ($related as $m): ?>
        <?php require __DIR__ . '/_card.php'; ?>
      <?php endforeach; ?>
    </div>
  </div>
</section>
<?php endif; ?>
