<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
?>
<section class="ev-page-head">
  <div class="ev-container">
    <nav class="ev-crumbs">
      <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Басты бет' : 'Главная' ?></a> /
      <a href="<?= htmlspecialchars(I18n::url('/zaryadki/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_charging', $lang) ?></a>
      <?php if ($city !== null): ?> / <span><?= htmlspecialchars($cityName, ENT_QUOTES, 'UTF-8') ?></span><?php endif; ?>
    </nav>
    <h1><?= $isKk ? "Электромобильдерді қуаттау станциялары {$cityIn}" : "Зарядные станции для электромобилей {$cityIn}" ?></h1>
    <p class="ev-muted"><?= htmlspecialchars($description, ENT_QUOTES, 'UTF-8') ?></p>
  </div>
</section>

<?php if ($city !== null): ?>
<section class="ev-section">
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

<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <h2><?= $isKk ? 'Қазақстан қалалары бойынша тарифтер мен станциялар' : 'Тарифы на зарядку и ЭЗС по городам Казахстана' ?></h2>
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
