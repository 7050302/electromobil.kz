<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
$preModel = (string) ($_GET['model'] ?? '');
?>
<section class="ev-page-head">
  <div class="ev-container">
    <h1><?= $isKk ? 'Калькулятор: Электромобиль vs Бензин (Қазақстан)' : 'Калькулятор: Электромобиль vs Бензин в Казахстане' ?></h1>
    <p class="ev-muted"><?= htmlspecialchars($description, ENT_QUOTES, 'UTF-8') ?></p>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-calc-grid" id="evTcoCalc" data-lang="<?= $isKk ? 'kk' : 'ru' ?>">
      <div class="ev-box">
        <h2><?= $isKk ? '1. 5 жылдық үнемдеуді есептеу' : '1. Сравнение расходов за 1 и 5 лет' ?></h2>
        <div class="ev-form-row">
          <label for="calcCity"><?= $isKk ? 'Қала (кВт·сағ тарифі)' : 'Город (тариф кВт·ч)' ?></label>
          <select id="calcCity">
            <?php foreach ($cities as $c): ?>
              <option value="<?= htmlspecialchars($c['slug'], ENT_QUOTES, 'UTF-8') ?>"
                data-day="<?= htmlspecialchars((string) $c['kwh_day'], ENT_QUOTES, 'UTF-8') ?>"
                data-night="<?= htmlspecialchars((string) $c['kwh_night'], ENT_QUOTES, 'UTF-8') ?>">
                <?= htmlspecialchars(($isKk ? $c['name_kk'] : $c['name_ru']) . ' (' . $c['kwh_day'] . ' / ' . $c['kwh_night'] . ' ₸)', ENT_QUOTES, 'UTF-8') ?>
              </option>
            <?php endforeach; ?>
          </select>
        </div>

        <div class="ev-form-row">
          <label for="calcChargeMode"><?= $isKk ? 'Қайда қуаттайсыз' : 'Где заряжаете' ?></label>
          <select id="calcChargeMode">
            <option value="night"><?= $isKk ? 'Үйде / паркингте (түнгі тариф)' : 'Дома / в паркинге (ночной тариф)' ?></option>
            <option value="day" selected><?= $isKk ? 'Үйде / паркингте (күндізгі тариф)' : 'Дома / в паркинге (обычный тариф)' ?></option>
            <option value="mixed"><?= $isKk ? '50% үй + 50% жылдам ЭҚС (105 ₸)' : '50% дома + 50% быстрые ЭЗС (105 ₸)' ?></option>
            <option value="public"><?= $isKk ? 'Тек қоғамдық ЭҚС (105 ₸/кВт·сағ)' : 'Только публичные ЭЗС (105 ₸/кВт·ч)' ?></option>
          </select>
        </div>

        <div class="ev-form-row">
          <label for="calcKmYear"><?= $isKk ? 'Жылдық жүріс' : 'Пробег в год' ?>: <strong id="calcKmYearVal">20 000</strong> <?= I18n::t('km', $lang) ?></label>
          <input type="range" id="calcKmYear" min="5000" max="60000" step="1000" value="20000">
        </div>

        <div class="ev-form-row">
          <label for="calcEvCons"><?= $isKk ? 'EV орташа шығыны (жыл бойы)' : 'Среднегодовой расход EV' ?>: <strong id="calcEvConsVal">20</strong> <?= I18n::t('kwh', $lang) ?>/100 <?= I18n::t('km', $lang) ?></label>
          <input type="range" id="calcEvCons" min="13" max="32" step="1" value="20">
        </div>

        <div class="ev-form-row">
          <label for="calcGasCons"><?= $isKk ? 'Бензин көлігінің шығыны' : 'Расход бензинового авто' ?>: <strong id="calcGasConsVal">11</strong> л/100 <?= I18n::t('km', $lang) ?></label>
          <input type="range" id="calcGasCons" min="6" max="20" step="0.5" value="11">
        </div>

        <div class="ev-form-row">
          <label for="calcGasPrice"><?= $isKk ? 'Бензин бағасы (АИ-95)' : 'Цена бензина (АИ-95)' ?>: <strong id="calcGasPriceVal">265</strong> ₸/л</label>
          <input type="range" id="calcGasPrice" min="205" max="360" step="5" value="265">
        </div>
      </div>

      <div class="ev-box ev-calc-result">
        <span class="ev-badge"><?= $isKk ? '5 жылдағы үнем' : 'Экономия за 5 лет' ?></span>
        <div class="ev-calc-big" id="resSave5y">—</div>
        <p class="ev-muted" id="resSave1y">—</p>

        <div class="ev-calc-compare">
          <div class="ev-calc-col">
            <span class="ev-spec-label"><?= $isKk ? 'Электромобиль / жыл' : 'Электромобиль / год' ?></span>
            <strong id="resEvYear">—</strong>
            <small id="resEvKm">—</small>
          </div>
          <div class="ev-calc-col">
            <span class="ev-spec-label"><?= $isKk ? 'Бензин авто / жыл' : 'Бензин авто / год' ?></span>
            <strong id="resGasYear">—</strong>
            <small id="resGasKm">—</small>
          </div>
        </div>
        <p class="ev-muted ev-calc-note">
          <?= $isKk
            ? 'Есептеуге жанармай/электр энергиясы, жоспарлы май ауыстыру (әр 10 000 км = ~45 000 ₸) және көлік салығы (~35 000 ₸/жыл, EV үшін 0 ₸) кіреді.'
            : 'Учтены затраты на энергию/бензин, замена масла и фильтров (каждые 10 000 км ≈ 45 000 ₸) и транспортный налог (~35 000 ₸/год; для BEV — 0 ₸).' ?>
        </p>
      </div>
    </div>
  </div>
</section>

<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <div class="ev-calc-grid" id="evChargeCalc">
      <div class="ev-box">
        <h2><?= $isKk ? '2. Қуаттау уақыты мен құны' : '2. Калькулятор времени и цены зарядки' ?></h2>
        <div class="ev-form-row">
          <label for="chgModel"><?= $isKk ? 'Модельді таңдау (немесе батареяны өзіңіз қойыңыз)' : 'Выбрать модель (или задайте батарею вручную)' ?></label>
          <select id="chgModel">
            <option value=""><?= $isKk ? '— Батареяны қолмен енгізу —' : '— Задать ёмкость вручную —' ?></option>
            <?php foreach ($models as $m): ?>
              <option value="<?= htmlspecialchars($m['id'], ENT_QUOTES, 'UTF-8') ?>"
                data-kwh="<?= htmlspecialchars((string) $m['battery_kwh'], ENT_QUOTES, 'UTF-8') ?>"
                <?= $preModel === $m['id'] ? 'selected' : '' ?>>
                <?= htmlspecialchars($m['name'] . ' (' . $m['battery_kwh'] . ' kWh)', ENT_QUOTES, 'UTF-8') ?>
              </option>
            <?php endforeach; ?>
          </select>
        </div>

        <div class="ev-form-row">
          <label for="chgBattery"><?= I18n::t('battery', $lang) ?>: <strong id="chgBatteryVal">80</strong> <?= I18n::t('kwh', $lang) ?></label>
          <input type="range" id="chgBattery" min="18" max="125" step="1" value="80">
        </div>

        <div class="ev-form-row">
          <label for="chgPower"><?= $isKk ? 'Станция қуаты' : 'Мощность станции' ?></label>
          <select id="chgPower">
            <option value="3.5" data-tariff="30">3.5 <?= I18n::t('kw', $lang) ?> (<?= $isKk ? '220V кәдімгі розетка' : 'обычная розетка 220V' ?>)</option>
            <option value="7" data-tariff="28" selected>7 <?= I18n::t('kw', $lang) ?> (<?= $isKk ? 'паркингтегі Wallbox 1 фаза' : 'домашний Wallbox 1 фаза' ?>)</option>
            <option value="11" data-tariff="28">11 <?= I18n::t('kw', $lang) ?> (<?= $isKk ? 'Wallbox 3 фаза AC' : 'Wallbox 3 фазы AC' ?>)</option>
            <option value="60" data-tariff="95">60 <?= I18n::t('kw', $lang) ?> (<?= $isKk ? 'жылдам DC станция' : 'быстрая ЭЗС DC 60 кВт' ?>)</option>
            <option value="120" data-tariff="110">120 <?= I18n::t('kw', $lang) ?> (<?= $isKk ? 'ультражылдам DC 120 кВт' : 'ультрабыстрая ЭЗС DC 120 кВт' ?>)</option>
          </select>
        </div>

        <div class="ev-form-row">
          <label for="chgRange"><?= $isKk ? 'Қуаттау деңгейі: 20% → 80% (күнделікті) немесе 10% → 100%' : 'Диапазон заряда' ?></label>
          <select id="chgRange">
            <option value="0.6" selected>20% → 80% (<?= $isKk ? 'оңтайлы режим' : 'ежедневный режим' ?>)</option>
            <option value="0.9">10% → 100% (<?= $isKk ? 'трасса алдында толық' : 'полный заряд перед трассой' ?>)</option>
          </select>
        </div>
      </div>

      <div class="ev-box ev-calc-result">
        <span class="ev-badge"><?= $isKk ? 'Қуаттау есебі' : 'Расчёт одной зарядки' ?></span>
        <div class="ev-calc-big" id="resChgTime">—</div>
        <div class="ev-calc-compare">
          <div class="ev-calc-col">
            <span class="ev-spec-label"><?= $isKk ? 'Залито энергии' : 'Потреблено энергии' ?></span>
            <strong id="resChgKwh">—</strong>
          </div>
          <div class="ev-calc-col">
            <span class="ev-spec-label"><?= $isKk ? 'Қуаттау құны' : 'Стоимость зарядки' ?></span>
            <strong id="resChgCost">—</strong>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
