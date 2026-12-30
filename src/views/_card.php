<?php
declare(strict_types=1);
/** @var array $m */
/** @var array $brandMap */
/** @var string $lang */
$modelUrl = I18n::url('/catalog/' . $m['brand'] . '/' . $m['slug'] . '/', $lang);
$priceMin = Data::formatPriceMln($m['price_min_kzt'], $lang);
$priceLabel = $lang === 'kk' ? ($priceMin . ' ' . I18n::t('from', $lang)) : (I18n::t('from', $lang) . ' ' . $priceMin);
$bodyLabel = I18n::t('body_' . $m['body'], $lang);
?>
<article class="ev-card"
  data-brand="<?= htmlspecialchars($m['brand'], ENT_QUOTES, 'UTF-8') ?>"
  data-powertrain="<?= htmlspecialchars($m['powertrain'], ENT_QUOTES, 'UTF-8') ?>"
  data-drive="<?= htmlspecialchars($m['drive'], ENT_QUOTES, 'UTF-8') ?>"
  data-port="<?= htmlspecialchars($m['charge_port'], ENT_QUOTES, 'UTF-8') ?>"
  data-body="<?= htmlspecialchars($m['body'], ENT_QUOTES, 'UTF-8') ?>"
  data-price="<?= (int) $m['price_min_kzt'] ?>"
  data-winter="<?= (int) $m['range_winter_km'] ?>"
  data-name="<?= htmlspecialchars(mb_strtolower($m['name']), ENT_QUOTES, 'UTF-8') ?>">
  <a href="<?= htmlspecialchars($modelUrl, ENT_QUOTES, 'UTF-8') ?>" class="ev-card-media">
    <?= Data::renderModelVisual($m, $brandMap) ?>
  </a>
  <div class="ev-card-body">
    <div class="ev-card-meta">
      <span><?= htmlspecialchars($bodyLabel, ENT_QUOTES, 'UTF-8') ?></span>
      <span><?= htmlspecialchars($m['drive'], ENT_QUOTES, 'UTF-8') ?></span>
      <span><?= htmlspecialchars($m['battery_chem'], ENT_QUOTES, 'UTF-8') ?></span>
    </div>
    <h3 class="ev-card-title">
      <a href="<?= htmlspecialchars($modelUrl, ENT_QUOTES, 'UTF-8') ?>"><?= htmlspecialchars($m['name'], ENT_QUOTES, 'UTF-8') ?></a>
    </h3>
    <div class="ev-card-specs">
      <div class="ev-spec">
        <span class="ev-spec-label"><?= I18n::t('winter_range', $lang) ?></span>
        <strong>~<?= (int) $m['range_winter_km'] ?> <?= I18n::t('km', $lang) ?></strong>
      </div>
      <div class="ev-spec">
        <span class="ev-spec-label"><?= I18n::t('battery', $lang) ?></span>
        <strong><?= htmlspecialchars((string) $m['battery_kwh'], ENT_QUOTES, 'UTF-8') ?> <?= I18n::t('kwh', $lang) ?></strong>
      </div>
      <div class="ev-spec">
        <span class="ev-spec-label"><?= I18n::t('accel', $lang) ?></span>
        <strong><?= htmlspecialchars((string) $m['accel_0_100'], ENT_QUOTES, 'UTF-8') ?> <?= I18n::t('sec', $lang) ?></strong>
      </div>
    </div>
    <div class="ev-card-foot">
      <div class="ev-price"><?= htmlspecialchars($priceLabel, ENT_QUOTES, 'UTF-8') ?></div>
      <a href="<?= htmlspecialchars($modelUrl, ENT_QUOTES, 'UTF-8') ?>" class="ev-link-arrow"><?= I18n::t('details', $lang) ?> →</a>
    </div>
  </div>
</article>
