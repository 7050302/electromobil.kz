<?php
declare(strict_types=1);
$isKk = ($lang === 'kk');
$canonBase = 'https://electromobil.kz';
$ruUrl = $canonBase . I18n::url($canonicalPath ?? '/', 'ru');
$kkUrl = $canonBase . I18n::url($canonicalPath ?? '/', 'kk');
$selfUrl = $isKk ? $kkUrl : $ruUrl;
?>
<!DOCTYPE html>
<html lang="<?= $isKk ? 'kk' : 'ru' ?>">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title><?= htmlspecialchars($title ?? 'Electromobil.kz', ENT_QUOTES, 'UTF-8') ?></title>
  <meta name="description" content="<?= htmlspecialchars($description ?? '', ENT_QUOTES, 'UTF-8') ?>">
  <?php if (!empty($noindex)): ?>
  <meta name="robots" content="noindex, follow">
  <?php else: ?>
  <link rel="canonical" href="<?= htmlspecialchars($selfUrl, ENT_QUOTES, 'UTF-8') ?>">
  <link rel="alternate" hreflang="ru-KZ" href="<?= htmlspecialchars($ruUrl, ENT_QUOTES, 'UTF-8') ?>">
  <link rel="alternate" hreflang="kk-KZ" href="<?= htmlspecialchars($kkUrl, ENT_QUOTES, 'UTF-8') ?>">
  <link rel="alternate" hreflang="x-default" href="<?= htmlspecialchars($ruUrl, ENT_QUOTES, 'UTF-8') ?>">
  <?php endif; ?>
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Electromobil.kz">
  <meta property="og:title" content="<?= htmlspecialchars($title ?? 'Electromobil.kz', ENT_QUOTES, 'UTF-8') ?>">
  <meta property="og:description" content="<?= htmlspecialchars($description ?? '', ENT_QUOTES, 'UTF-8') ?>">
  <meta property="og:url" content="<?= htmlspecialchars($selfUrl, ENT_QUOTES, 'UTF-8') ?>">
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
  <link rel="stylesheet" href="/assets/app.css?v=20261230b">
  <?php if (!empty($loadLeaflet)): ?>
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" crossorigin="">
  <?php endif; ?>
  <?php if (!empty($schema)): ?>
  <script type="application/ld+json"><?= json_encode($schema, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) ?></script>
  <?php endif; ?>
</head>
<body>
  <header class="ev-header">
    <div class="ev-container ev-header-inner">
      <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-logo" aria-label="Electromobil.kz">
        <span class="ev-logo-mark" aria-hidden="true">⚡</span>
        <span class="ev-logo-text">electromobil<span>.kz</span></span>
      </a>
      <nav class="ev-nav" id="evNav" aria-label="Main navigation">
        <a href="<?= htmlspecialchars(I18n::url('/catalog/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_catalog', $lang) ?></a>
        <a href="<?= htmlspecialchars(I18n::url('/podborki/gibridy/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_hybrids', $lang) ?></a>
        <a href="<?= htmlspecialchars(I18n::url('/kalkulyator/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_calc', $lang) ?></a>
        <a href="<?= htmlspecialchars(I18n::url('/zaryadki/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_charging', $lang) ?></a>
        <a href="<?= htmlspecialchars(I18n::url('/servisy/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_services', $lang) ?></a>
        <a href="<?= htmlspecialchars(I18n::url('/gidy/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_guides', $lang) ?></a>
      </nav>
      <div class="ev-header-actions">
        <div class="ev-lang" aria-label="Language">
          <a href="<?= htmlspecialchars(I18n::url($canonicalPath ?? '/', 'ru'), ENT_QUOTES, 'UTF-8') ?>" class="<?= !$isKk ? 'active' : '' ?>">RU</a>
          <a href="<?= htmlspecialchars(I18n::url($canonicalPath ?? '/', 'kk'), ENT_QUOTES, 'UTF-8') ?>" class="<?= $isKk ? 'active' : '' ?>">KZ</a>
        </div>
        <button type="button" class="ev-burger" id="evBurger" aria-label="Menu" aria-expanded="false">☰</button>
      </div>
    </div>
  </header>

  <main class="ev-main">
    <?= $content ?>
  </main>

  <footer class="ev-footer">
    <div class="ev-container ev-footer-grid">
      <div>
        <a href="<?= htmlspecialchars(I18n::url('/', $lang), ENT_QUOTES, 'UTF-8') ?>" class="ev-logo ev-logo-footer">
          <span class="ev-logo-mark" aria-hidden="true">⚡</span>
          <span class="ev-logo-text">electromobil<span>.kz</span></span>
        </a>
        <p class="ev-muted"><?= I18n::t('footer_note', $lang) ?></p>
      </div>
      <div>
        <h4><?= I18n::t('nav_catalog', $lang) ?></h4>
        <ul class="ev-footer-links">
          <li><a href="<?= htmlspecialchars(I18n::url('/podborki/do-15-mln/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? '15 млн ₸ дейін' : 'До 15 млн ₸' ?></a></li>
          <li><a href="<?= htmlspecialchars(I18n::url('/podborki/gibridy/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_hybrids', $lang) ?></a></li>
          <li><a href="<?= htmlspecialchars(I18n::url('/podborki/zimnie-ev/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Қысқы EV (−25°C)' : 'Лучшие для зимы' ?></a></li>
          <li><a href="<?= htmlspecialchars(I18n::url('/podborki/zapas-hoda-600/', $lang), ENT_QUOTES, 'UTF-8') ?>">600+ <?= I18n::t('km', $lang) ?></a></li>
        </ul>
      </div>
      <div>
        <h4><?= $isKk ? 'Экожүйе' : 'Экосистема' ?></h4>
        <ul class="ev-footer-links">
          <li><a href="<?= htmlspecialchars(I18n::url('/kalkulyator/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_calc', $lang) ?></a></li>
          <li><a href="<?= htmlspecialchars(I18n::url('/zaryadki/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_charging', $lang) ?></a></li>
          <li><a href="<?= htmlspecialchars(I18n::url('/servisy/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_services', $lang) ?></a></li>
          <li><a href="<?= htmlspecialchars(I18n::url('/gidy/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('nav_guides', $lang) ?></a></li>
        </ul>
      </div>
      <div>
        <h4><?= I18n::t('nav_partners', $lang) ?></h4>
        <ul class="ev-footer-links">
          <li><a href="<?= htmlspecialchars(I18n::url('/partneram/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= I18n::t('offers_cta', $lang) ?></a></li>
          <li><a href="<?= htmlspecialchars(I18n::url('/partneram/', $lang), ENT_QUOTES, 'UTF-8') ?>"><?= $isKk ? 'Жоба және жарнама' : 'Реклама и сотрудничество' ?></a></li>
        </ul>
      </div>
    </div>
    <div class="ev-container ev-footer-bottom">
      <span>© <?= date('Y') ?> Electromobil.kz</span>
      <span><?= I18n::t('site_tagline', $lang) ?></span>
    </div>
  </footer>

  <?php if (!empty($loadLeaflet)): ?>
  <script defer src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" crossorigin=""></script>
  <?php endif; ?>
  <script defer src="/assets/app.js?v=20261230b"></script>
  <?php
  $evHost = strtolower((string) ($_SERVER['HTTP_HOST'] ?? ''));
  $evIsLocal = ($evHost === '' || strpos($evHost, 'localhost') !== false || strpos($evHost, '127.0.0.1') !== false);
  if (!$evIsLocal):
  ?>
  <!-- Yandex.Metrika counter -->
  <script type="text/javascript">
      (function(m,e,t,r,i,k,a){
          m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
          m[i].l=1*new Date();
          for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
          k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
      })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=116426671', 'ym');

      ym(116426671, 'init', {ssr:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
  </script>
  <noscript><div><img src="https://mc.yandex.ru/watch/116426671" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
  <!-- /Yandex.Metrika counter -->
  <?php endif; ?>
</body>
</html>
