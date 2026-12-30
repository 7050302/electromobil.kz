<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
?>
<section class="ev-page-head">
  <div class="ev-container">
    <h1><?= $isKk ? 'Қазақстандағы электромобильдер мен гибридтер каталогы' : 'Каталог электромобилей и гибридов в Казахстане' ?></h1>
    <p class="ev-muted"><?= htmlspecialchars($description, ENT_QUOTES, 'UTF-8') ?></p>

    <div class="ev-filters" id="evFilters">
      <select id="fBrand" aria-label="Brand">
        <option value=""><?= I18n::t('all_brands', $lang) ?></option>
        <?php foreach ($brands as $b): ?>
          <option value="<?= htmlspecialchars($b['slug'], ENT_QUOTES, 'UTF-8') ?>"><?= htmlspecialchars($b['name'], ENT_QUOTES, 'UTF-8') ?></option>
        <?php endforeach; ?>
      </select>
      <select id="fPowertrain" aria-label="Powertrain">
        <option value=""><?= I18n::t('all_types', $lang) ?></option>
        <option value="BEV">BEV (100% <?= $isKk ? 'электр' : 'электро' ?>)</option>
        <option value="EREV">EREV (<?= $isKk ? 'тізбекті гибрид' : 'посл. гибрид' ?>)</option>
        <option value="PHEV">PHEV (<?= $isKk ? 'зарядталатын гибрид' : 'гибрид' ?>)</option>
      </select>
      <select id="fDrive" aria-label="Drive">
        <option value=""><?= I18n::t('all_drives', $lang) ?></option>
        <option value="AWD">AWD (4×4)</option>
        <option value="RWD">RWD</option>
        <option value="FWD">FWD</option>
      </select>
      <select id="fPort" aria-label="Charge port">
        <option value=""><?= I18n::t('all_ports', $lang) ?></option>
        <option value="GB/T">GB/T (<?= $isKk ? 'Қытай' : 'Китай' ?>)</option>
        <option value="CCS2">CCS2 (<?= $isKk ? 'Еуропа' : 'Европа' ?>)</option>
      </select>
      <select id="fMaxPrice" aria-label="Max price">
        <option value=""><?= $isKk ? 'Кез келген бюджет' : 'Любой бюджет' ?></option>
        <option value="10500000"><?= $isKk ? '10 млн ₸ дейін' : 'До 10 млн ₸' ?></option>
        <option value="15500000"><?= $isKk ? '15 млн ₸ дейін' : 'До 15 млн ₸' ?></option>
        <option value="20500000"><?= $isKk ? '20 млн ₸ дейін' : 'До 20 млн ₸' ?></option>
        <option value="30000000"><?= $isKk ? '30 млн ₸ дейін' : 'До 30 млн ₸' ?></option>
      </select>
      <select id="fSort" aria-label="Sort">
        <option value="default"><?= $isKk ? 'Танымалдығы бойынша' : 'По популярности' ?></option>
        <option value="price_asc"><?= $isKk ? 'Алдымен арзандары' : 'Сначала дешевле' ?></option>
        <option value="price_desc"><?= $isKk ? 'Алдымен қымбаттары' : 'Сначала дороже' ?></option>
        <option value="winter_desc"><?= $isKk ? 'Қысқы жүрісі көп' : 'Больше ход зимой' ?></option>
      </select>
    </div>
    <div class="ev-filter-count">
      <?= I18n::t('models_found', $lang) ?>: <strong id="evCount"><?= count($models) ?></strong>
    </div>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-grid" id="evCatalogGrid">
      <?php foreach ($models as $m): ?>
        <?php require __DIR__ . '/_card.php'; ?>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <h2><?= I18n::t('popular_hubs', $lang) ?></h2>
    <div class="ev-chips">
      <?php foreach ($hubs as $h): ?>
        <a class="ev-chip" href="<?= htmlspecialchars(I18n::url('/podborki/' . $h['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <?= htmlspecialchars($isKk ? $h['h1_kk'] : $h['h1_ru'], ENT_QUOTES, 'UTF-8') ?>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>
