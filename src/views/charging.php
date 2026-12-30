<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
$quickCities = ['almaty', 'astana', 'shymkent', 'karaganda', 'aktobe', 'atyrau', 'aktau', 'pavlodar', 'ust-kamenogorsk', 'kostanay'];
$cityBySlug = [];
foreach ($cities as $cItem) {
    $cityBySlug[$cItem['slug']] = $cItem;
}
?>
<section class="ev-page-head">
  <div class="ev-container">
    <nav class="ev-crumbs">
      <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Басты бет' : 'Главная' ?></a> /
      <a href="<?= htmlspecialchars(I18n::url('/zaryadki/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_charging', $lang) ?></a>
      <?php if ($city !== null): ?> / <span><?= htmlspecialchars($cityName, ENT_QUOTES, 'UTF-8') ?></span><?php endif; ?>
    </nav>
    <h1><?= $isKk ? "Электромобильдерді қуаттау картасы {$cityIn}" : "Карта зарядных станций {$cityIn}" ?></h1>
    <p class="ev-muted"><?= htmlspecialchars($description, ENT_QUOTES, 'UTF-8') ?></p>

    <div class="ev-chips ev-mt">
      <a class="ev-chip <?= $city === null ? 'active' : '' ?>" href="<?= htmlspecialchars(I18n::url('/zaryadki/', $lang), ENT_QUOTES, 'UTF-8') ?>">
        <?= $isKk ? 'Бүкіл Қазақстан' : 'Весь Казахстан' ?>
      </a>
      <?php foreach ($quickCities as $qcSlug):
        if (!isset($cityBySlug[$qcSlug])) continue;
        $qc = $cityBySlug[$qcSlug];
      ?>
        <a class="ev-chip <?= ($city !== null && $city['slug'] === $qcSlug) ? 'active' : '' ?>" href="<?= htmlspecialchars(I18n::url('/zaryadki/' . $qcSlug . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <?= htmlspecialchars($isKk ? $qc['name_kk'] : $qc['name_ru'], ENT_QUOTES, 'UTF-8') ?>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-map-controls" id="evMapControls">
      <select id="mapFilterPort" aria-label="Port">
        <option value=""><?= $isKk ? 'Барлық қосқыштар (GB/T, CCS2, Type 2)' : 'Все разъёмы (GB/T, CCS2, Type 2)' ?></option>
        <option value="GB/T DC">GB/T DC (<?= $isKk ? 'Қытай жылдам' : 'Китай быстрая' ?>)</option>
        <option value="CCS2">CCS2 (<?= $isKk ? 'Еуропа жылдам' : 'Европа быстрая' ?>)</option>
        <option value="Type 2">Type 2 (AC)</option>
      </select>
      <select id="mapFilterPower" aria-label="Power">
        <option value="0"><?= $isKk ? 'Кез келген қуат' : 'Любая мощность' ?></option>
        <option value="60"><?= $isKk ? 'Жылдам DC (60+ кВт)' : 'Быстрые DC (60+ кВт)' ?></option>
        <option value="120"><?= $isKk ? 'Ультражылдам (120+ кВт)' : 'Ультрабыстрые (120+ кВт)' ?></option>
      </select>
      <div class="ev-map-counter">
        <?= $isKk ? 'Картадағы станциялар:' : 'Станций на карте:' ?> <strong id="evMapCount"><?= count($stations) ?></strong>
      </div>
    </div>

    <div class="ev-map-wrap">
      <div id="evChargingMap"
        class="ev-map"
        data-lat="<?= htmlspecialchars((string) $mapCenter['lat'], ENT_QUOTES, 'UTF-8') ?>"
        data-lng="<?= htmlspecialchars((string) $mapCenter['lng'], ENT_QUOTES, 'UTF-8') ?>"
        data-zoom="<?= (int) $mapCenter['zoom'] ?>"
        data-lang="<?= $isKk ? 'kk' : 'ru' ?>"></div>
    </div>
    <script type="application/json" id="evStationsData"><?= json_encode($stations, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) ?></script>

    <div class="ev-station-grid" id="evStationList">
      <?php foreach ($stations as $st): ?>
        <div class="ev-station-card"
          data-id="<?= htmlspecialchars($st['id'], ENT_QUOTES, 'UTF-8') ?>"
          data-lat="<?= htmlspecialchars((string) $st['lat'], ENT_QUOTES, 'UTF-8') ?>"
          data-lng="<?= htmlspecialchars((string) $st['lng'], ENT_QUOTES, 'UTF-8') ?>"
          data-power="<?= (int) $st['power_kw'] ?>"
          data-ports="<?= htmlspecialchars(implode('|', $st['ports']), ENT_QUOTES, 'UTF-8') ?>">
          <div class="ev-station-top">
            <?php if ((int) $st['power_kw'] > 0): ?>
              <span class="ev-tag"><?= (int) $st['power_kw'] ?> <?= I18n::t('kw', $lang) ?></span>
            <?php else: ?>
              <span class="ev-tag">⚡ EV</span>
            <?php endif; ?>
            <span class="ev-muted ev-station-net"><?= htmlspecialchars($st['network'], ENT_QUOTES, 'UTF-8') ?></span>
          </div>
          <h3><?= htmlspecialchars($st['name'], ENT_QUOTES, 'UTF-8') ?></h3>
          <?php if (!empty($st['address'])): ?>
            <p class="ev-muted ev-station-addr"><?= htmlspecialchars($st['address'], ENT_QUOTES, 'UTF-8') ?></p>
          <?php endif; ?>
          <?php if (!empty($st['ports'])): ?>
          <div class="ev-station-ports">
            <?php foreach ($st['ports'] as $pt): ?>
              <span><?= htmlspecialchars($pt, ENT_QUOTES, 'UTF-8') ?></span>
            <?php endforeach; ?>
          </div>
          <?php endif; ?>
          <div class="ev-station-foot">
            <strong><?= (int) $st['tariff_kzt'] > 0 ? ('~' . (int) $st['tariff_kzt'] . ' ₸/' . I18n::t('kwh', $lang)) : ($isKk ? 'Тариф қосымшада' : 'Тариф в сети ЭЗС') ?></strong>
            <div class="ev-station-links">
              <a href="https://2gis.kz/geo/<?= urlencode($st['lng'] . ',' . $st['lat']) ?>" target="_blank" rel="noopener noreferrer">2GIS</a>
              <a href="https://yandex.kz/maps/?rtext=~<?= urlencode($st['lat'] . ',' . $st['lng']) ?>&amp;rtt=auto" target="_blank" rel="noopener noreferrer"><?= $isKk ? 'Маршрут' : 'Яндекс' ?></a>
            </div>
          </div>
        </div>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<?php if ($city !== null): ?>
<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <div class="ev-passport-grid">
      <div class="ev-pass-card">
        <span class="ev-spec-label"><?= $isKk ? 'ЭҚС саны (бағдар)' : 'Зарядных точек (ориентир)' ?></span>
        <strong>~<?= (int) $city['stations_est'] ?></strong>
        <small>GB/T DC · CCS2 · Type 2</small>
      </div>
      <div class="ev-pass-card">
        <span class="ev-spec-label"><?= $isKk ? 'Үй тарифі (күндіз / түн)' : 'Домашний тариф (день / ночь)' ?></span>
        <strong><?= htmlspecialchars((string) $city['kwh_day'], ENT_QUOTES, 'UTF-8') ?> / <?= htmlspecialchars((string) $city['kwh_night'], ENT_QUOTES, 'UTF-8') ?> ₸</strong>
        <small><?= $isKk ? '1 кВт·сағ үшін' : 'за 1 кВт·ч' ?></small>
      </div>
      <div class="ev-pass-card">
        <span class="ev-spec-label"><?= $isKk ? 'Жылдам ЭҚС (орташа)' : 'Публичные DC ЭЗС (средняя)' ?></span>
        <strong>85 – 125 ₸</strong>
        <small>60 – 240 <?= I18n::t('kw', $lang) ?></small>
      </div>
      <div class="ev-pass-card ev-pass-winter">
        <span class="ev-spec-label"><?= $isKk ? 'Қаңтардың орташа t°' : 'Средняя t° января' ?></span>
        <strong><?= (int) $city['jan_temp_c'] ?>°C</strong>
        <small><?= $isKk ? 'Қысқы қуаттау жоспары' : 'Учитывайте прогрев батареи' ?></small>
      </div>
    </div>
  </div>
</section>
<?php endif; ?>

<section class="ev-section <?= $city === null ? 'ev-section-alt' : '' ?>">
  <div class="ev-container">
    <h2><?= $isKk ? 'Қазақстанның 21 қаласы бойынша тарифтер мен станциялар' : 'Тарифы на зарядку и ЭЗС по 21 городу Казахстана' ?></h2>
    <div class="ev-table-wrap">
      <table class="ev-table">
        <thead>
          <tr>
            <th><?= $isKk ? 'Қала' : 'Город' ?></th>
            <th><?= $isKk ? 'ЭҚС (бағдар)' : 'ЭЗС (ориентир)' ?></th>
            <th><?= $isKk ? 'Күндізгі тариф' : 'Дневной тариф' ?></th>
            <th><?= $isKk ? 'Түнгі тариф' : 'Ночной тариф' ?></th>
            <th><?= $isKk ? 'Қаңтар t°' : 'Январь t°' ?></th>
          </tr>
        </thead>
        <tbody>
          <?php foreach ($cities as $c): ?>
            <tr>
              <td><a href="<?= htmlspecialchars(I18n::url('/zaryadki/' . $c['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>"><strong><?= htmlspecialchars($isKk ? $c['name_kk'] : $c['name_ru'], ENT_QUOTES, 'UTF-8') ?></strong></a></td>
              <td>~<?= (int) $c['stations_est'] ?></td>
              <td><?= htmlspecialchars((string) $c['kwh_day'], ENT_QUOTES, 'UTF-8') ?> ₸/кВт·ч</td>
              <td><?= htmlspecialchars((string) $c['kwh_night'], ENT_QUOTES, 'UTF-8') ?> ₸/кВт·ч</td>
              <td><?= (int) $c['jan_temp_c'] ?>°C</td>
            </tr>
          <?php endforeach; ?>
        </tbody>
      </table>
    </div>
  </div>
</section>
