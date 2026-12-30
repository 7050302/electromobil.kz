<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
$serviceTypes = $isKk ? [
    ['title' => 'Русификация және бағдарламалау', 'desc' => 'Zeekr, BYD, Li Auto, Deepal, Avatr мультимедиасын қазақша/орысшаға аудару, Яндекс Навигатор, YouTube және CarPlay орнату.', 'price' => '80 000 – 250 000 ₸'],
    ['title' => 'Мастер-аккаунт және eSIM', 'desc' => 'Қытайлық EV-ге мобильді қосымшаны байлау, 4G SIM-карта дәнекерлеу, қашықтан жылытуды іске қосу.', 'price' => '60 000 – 180 000 ₸'],
    ['title' => 'Паркингке Wallbox орнату (7–22 кВт)', 'desc' => 'Жеке есептегішпен, УЗО қорғанысымен және RFID-картамен ТК паркингіне немесе жеке үйге станция орнату.', 'price' => '220 000 – 450 000 ₸'],
    ['title' => 'ВВБ (батарея) диагностикасы және жөндеу', 'desc' => 'Ұяшықтарды баланстау, SOH тексеру, суыту жүйесі мен зарядтау портын (GB/T, CCS2) жөндеу.', 'price' => '25 000 ₸ бастап'],
] : [
    ['title' => 'Русификация и установка приложений', 'desc' => 'Перевод меню Zeekr, BYD, Li Auto, Deepal, Avatr, Xiaomi, установка Яндекс Навигатора, 2GIS, YouTube и голосового управления.', 'price' => '80 000 – 250 000 ₸'],
    ['title' => 'Мастер-аккаунт и пайка SIM / eSIM', 'desc' => 'Передача мастер-аккаунта, настройка мобильного приложения для дистанционного прогрева салона и батареи зимой.', 'price' => '60 000 – 180 000 ₸'],
    ['title' => 'Установка домашних зарядок 7–22 кВт', 'desc' => 'Монтаж Wallbox в подземном паркинге ЖК или частном доме с отдельным счётчиком, УЗО типа A/B и RFID-доступом.', 'price' => '220 000 – 450 000 ₸'],
    ['title' => 'Диагностика и ремонт ВВБ (батарей)', 'desc' => 'Проверка SOH и разбаланса ячеек перед покупкой б/у EV, ремонт инверторов, тепловых насосов и портов GB/T / CCS2.', 'price' => 'от 25 000 ₸'],
];
?>
<section class="ev-page-head">
  <div class="ev-container">
    <nav class="ev-crumbs">
      <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Басты бет' : 'Главная' ?></a> /
      <a href="<?= htmlspecialchars(I18n::url('/servisy/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_services', $lang) ?></a>
      <?php if ($city !== null): ?> / <span><?= htmlspecialchars($cityName, ENT_QUOTES, 'UTF-8') ?></span><?php endif; ?>
    </nav>
    <h1><?= $isKk ? "Электромобиль сервистері {$cityIn}" : "Профильные EV-сервисы {$cityIn}" ?></h1>
    <p class="ev-muted"><?= htmlspecialchars($description, ENT_QUOTES, 'UTF-8') ?></p>
  </div>
</section>

<section class="ev-section">
  <div class="ev-container">
    <div class="ev-guides-grid">
      <?php foreach ($serviceTypes as $st): ?>
        <div class="ev-box">
          <span class="ev-badge"><?= htmlspecialchars($st['price'], ENT_QUOTES, 'UTF-8') ?></span>
          <h3><?= htmlspecialchars($st['title'], ENT_QUOTES, 'UTF-8') ?></h3>
          <p class="ev-muted"><?= htmlspecialchars($st['desc'], ENT_QUOTES, 'UTF-8') ?></p>
        </div>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<section class="ev-section ev-section-alt">
  <div class="ev-container">
    <div class="ev-partner-banner">
      <div>
        <h2><?= $isKk ? 'EV-сервис немесе қуаттағыш орнатасыз ба?' : 'Занимаетесь русификацией, СТО EV или установкой зарядок?' ?></h2>
        <p class="ev-muted"><?= $isKk ? 'Өз сервисіңізді қалаңыздың каталогына қосыңыз.' : 'Добавьте свой сервис в каталог вашего города и получайте целевые обращения владельцев EV.' ?></p>
      </div>
      <a href="<?= htmlspecialchars(I18n::url('/partneram/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-btn ev-btn-primary"><?= $isKk ? 'Сервисті қосу' : 'Добавить сервис' ?></a>
    </div>

    <h3 class="ev-mt"><?= $isKk ? 'Қазақстан қалалары' : 'EV-сервисы по городам Казахстана' ?></h3>
    <div class="ev-chips">
      <?php foreach ($cities as $c): ?>
        <a class="ev-chip <?= ($city !== null && $city['slug'] === $c['slug']) ? 'active' : '' ?>" href="<?= htmlspecialchars(I18n::url('/servisy/' . $c['slug'] . '/', $lang), ENT_QUOTES, 'UTF-8') ?>">
          <?= htmlspecialchars($isKk ? $c['name_kk'] : $c['name_ru'], ENT_QUOTES, 'UTF-8') ?>
        </a>
      <?php endforeach; ?>
    </div>
  </div>
</section>
