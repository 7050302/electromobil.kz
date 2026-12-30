<?php
declare(strict_types=1);

final class App
{
    public static function run(): void
    {
        $uriPath = (string) parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH);
        $uriPath = '/' . ltrim($uriPath, '/');

        if ($uriPath === '/robots.txt') {
            self::serveRobots();
            return;
        }
        if ($uriPath === '/sitemap.xml') {
            self::serveSitemap();
            return;
        }

        // Language prefix detection
        $lang = 'ru';
        $route = $uriPath;
        if ($uriPath === '/kk' || strpos($uriPath, '/kk/') === 0) {
            $lang = 'kk';
            $route = substr($uriPath, 3) ?: '/';
        }

        $route = '/' . trim($route, '/');
        if ($route !== '/') {
            $route .= '/';
        }

        // Dispatch
        if ($route === '/') {
            self::renderHome($lang);
            return;
        }
        if ($route === '/catalog/') {
            self::renderCatalog($lang);
            return;
        }
        if (preg_match('#^/catalog/([a-z0-9-]+)/$#', $route, $m)) {
            $brand = Data::brandBySlug($m[1]);
            if ($brand !== null) {
                self::renderBrand($lang, $brand);
                return;
            }
        }
        if (preg_match('#^/catalog/([a-z0-9-]+)/([a-z0-9-]+)/$#', $route, $m)) {
            $brand = Data::brandBySlug($m[1]);
            $model = Data::modelBySlug($m[1], $m[2]);
            if ($brand !== null && $model !== null) {
                self::renderModel($lang, $brand, $model);
                return;
            }
        }
        if (preg_match('#^/podborki/([a-z0-9-]+)/$#', $route, $m)) {
            $hub = Data::hubBySlug($m[1]);
            if ($hub !== null) {
                self::renderHub($lang, $hub);
                return;
            }
        }
        if ($route === '/kalkulyator/') {
            self::renderCalculator($lang);
            return;
        }
        if ($route === '/zaryadki/') {
            self::renderCharging($lang, null);
            return;
        }
        if (preg_match('#^/zaryadki/([a-z0-9-]+)/$#', $route, $m)) {
            $city = Data::cityBySlug($m[1]);
            if ($city !== null) {
                self::renderCharging($lang, $city);
                return;
            }
        }
        if ($route === '/servisy/') {
            self::renderServices($lang, null);
            return;
        }
        if (preg_match('#^/servisy/([a-z0-9-]+)/$#', $route, $m)) {
            $city = Data::cityBySlug($m[1]);
            if ($city !== null) {
                self::renderServices($lang, $city);
                return;
            }
        }
        if ($route === '/gidy/') {
            self::renderGuides($lang);
            return;
        }
        if (preg_match('#^/gidy/([a-z0-9-]+)/$#', $route, $m)) {
            $guide = Data::guideBySlug($m[1]);
            if ($guide !== null) {
                self::renderGuide($lang, $guide);
                return;
            }
        }
        if ($route === '/partneram/') {
            self::renderPartners($lang);
            return;
        }

        self::render404($lang, $route);
    }

    private static function render(string $view, array $vars, int $status = 200): void
    {
        http_response_code($status);
        header('Content-Type: text/html; charset=UTF-8');
        extract($vars, EXTR_SKIP);
        ob_start();
        require __DIR__ . '/views/' . $view . '.php';
        $content = (string) ob_get_clean();
        require __DIR__ . '/views/layout.php';
    }

    private static function renderHome(string $lang): void
    {
        $models = Data::models();
        $brands = Data::brands();
        $brandMap = Data::brandMap();
        $hubs = Data::hubs();
        $guides = Data::guides();
        $cities = Data::cities();

        $featuredIds = ['zeekr-001', 'byd-song-plus-ev', 'li-auto-l7', 'xiaomi-su7', 'zeekr-7x', 'byd-song-plus-dmi', 'deepal-s07', 'tesla-model-y'];
        $featured = [];
        foreach ($featuredIds as $id) {
            foreach ($models as $m) {
                if ($m['id'] === $id) {
                    $featured[] = $m;
                    break;
                }
            }
        }

        $title = $lang === 'kk'
            ? 'Electromobil.kz — Қазақстандағы электромобильдер мен гибридтер 2026: бағалар, қысқы жүріс, калькулятор'
            : 'Electromobil.kz — Электромобили и гибриды в Казахстане 2026: цены, зимний запас хода, калькулятор';
        $description = $lang === 'kk'
            ? 'Қазақстандағы 52 үздік электромобиль мен гибрид каталогы (Zeekr, BYD, Li Auto, Xiaomi, Deepal, Tesla): −25°C нақты жүріс қоры, GB/T және CCS2, қуаттау станциялары.'
            : 'Каталог 52 электромобилей и гибридов в Казахстане (Zeekr, BYD, Li Auto, Xiaomi, Deepal, Tesla): честный запас хода зимой −25°C, батареи LFP/NMC, порты GB/T и CCS2, калькулятор выгоды.';

        $schema = [
            '@context' => 'https://schema.org',
            '@type' => 'WebSite',
            'name' => 'Electromobil.kz',
            'url' => 'https://electromobil.kz' . I18n::url('/', $lang),
            'inLanguage' => $lang === 'kk' ? 'kk-KZ' : 'ru-KZ',
        ];

        self::render('home', compact(
            'lang', 'title', 'description', 'models', 'brands', 'brandMap', 'hubs', 'guides', 'cities', 'featured', 'schema'
        ) + ['canonicalPath' => '/']);
    }

    private static function renderCatalog(string $lang): void
    {
        $models = Data::models();
        $brands = Data::brands();
        $brandMap = Data::brandMap();
        $hubs = Data::hubs();

        $title = $lang === 'kk'
            ? 'Қазақстандағы электромобильдер мен гибридтер каталогы 2026 — Electromobil.kz'
            : 'Каталог электромобилей и гибридов в Казахстане 2026 — Electromobil.kz';
        $description = $lang === 'kk'
            ? 'Бағасы, батареясы, GB/T/CCS2 порты және қысқы жүріс қоры бойынша 52 электромобиль мен гибридті таңдау.'
            : 'Удобный подбор из 52 электромобилей и гибридов в РК по бюджету, типу (BEV/EREV/PHEV), приводу, батарее и зимнему запасу хода.';

        $schema = [
            '@context' => 'https://schema.org',
            '@type' => 'ItemList',
            'name' => $title,
            'numberOfItems' => count($models),
            'itemListElement' => array_map(
                static fn(array $m, int $i): array => [
                    '@type' => 'ListItem',
                    'position' => $i + 1,
                    'name' => $m['name'],
                    'url' => 'https://electromobil.kz' . I18n::url('/catalog/' . $m['brand'] . '/' . $m['slug'] . '/', $lang),
                ],
                $models,
                array_keys($models)
            ),
        ];

        self::render('catalog', compact('lang', 'title', 'description', 'models', 'brands', 'brandMap', 'hubs', 'schema') + [
            'canonicalPath' => '/catalog/',
        ]);
    }

    private static function renderBrand(string $lang, array $brand): void
    {
        $models = Data::modelsByBrand($brand['slug']);
        $brands = Data::brands();
        $brandMap = Data::brandMap();
        $brandName = $brand['name'];

        $title = $lang === 'kk'
            ? "{$brandName} электромобильдері Қазақстанда — модельдер, бағалар 2026"
            : "Электромобили {$brandName} в Казахстане — модельный ряд и цены 2026";
        $description = $lang === 'kk' ? $brand['desc_kk'] : $brand['desc_ru'];

        $schema = [
            '@context' => 'https://schema.org',
            '@type' => 'ItemList',
            'name' => $title,
            'numberOfItems' => count($models),
            'itemListElement' => array_map(
                static fn(array $m, int $i): array => [
                    '@type' => 'ListItem',
                    'position' => $i + 1,
                    'name' => $m['name'],
                    'url' => 'https://electromobil.kz' . I18n::url('/catalog/' . $m['brand'] . '/' . $m['slug'] . '/', $lang),
                ],
                $models,
                array_keys($models)
            ),
        ];

        self::render('brand', compact('lang', 'title', 'description', 'brand', 'models', 'brands', 'brandMap', 'schema') + [
            'canonicalPath' => '/catalog/' . $brand['slug'] . '/',
        ]);
    }

    private static function renderModel(string $lang, array $brand, array $model): void
    {
        $brandMap = Data::brandMap();
        $cities = Data::cities();
        $related = array_values(array_filter(
            Data::modelsByBrand($brand['slug']),
            static fn(array $m): bool => $m['id'] !== $model['id']
        ));
        if (count($related) < 3) {
            foreach (Data::models() as $cand) {
                if ($cand['id'] !== $model['id'] && $cand['body'] === $model['body'] && !in_array($cand, $related, true)) {
                    $related[] = $cand;
                }
                if (count($related) >= 4) {
                    break;
                }
            }
        }
        $related = array_slice($related, 0, 4);

        $priceFrom = Data::formatPriceMln($model['price_min_kzt'], $lang);
        $title = $lang === 'kk'
            ? "{$model['name']} Қазақстанда — бағасы {$priceFrom} бастап, қысқы жүріс қоры, сипаттамасы"
            : "{$model['name']} в Казахстане — цена от {$priceFrom}, запас хода зимой, характеристики 2026";
        $description = $lang === 'kk'
            ? "{$model['name']} ({$model['powertrain']}): батарея {$model['battery_kwh']} кВт·сағ ({$model['battery_chem']}), порт {$model['charge_port']}, −25°C қысқы жүріс ~{$model['range_winter_km']} км."
            : "{$model['name']} ({$model['powertrain']}): батарея {$model['battery_kwh']} кВт·ч ({$model['battery_chem']}), порт {$model['charge_port']}, реальный запас хода зимой −25°C ~{$model['range_winter_km']} км, комплектации и расчёт зарядки в РК.";

        $schema = [
            '@context' => 'https://schema.org',
            '@type' => 'Product',
            'name' => $model['name'],
            'brand' => ['@type' => 'Brand', 'name' => $brand['name']],
            'description' => $description,
            'offers' => [
                '@type' => 'AggregateOffer',
                'priceCurrency' => 'KZT',
                'lowPrice' => $model['price_min_kzt'],
                'highPrice' => $model['price_max_kzt'],
                'offerCount' => max(1, count($model['trims'])),
            ],
        ];

        self::render('model', compact('lang', 'title', 'description', 'brand', 'model', 'brandMap', 'cities', 'related', 'schema') + [
            'canonicalPath' => '/catalog/' . $brand['slug'] . '/' . $model['slug'] . '/',
        ]);
    }

    private static function renderHub(string $lang, array $hub): void
    {
        $models = Data::filterModelsForHub($hub);
        $brandMap = Data::brandMap();
        $hubs = Data::hubs();

        $title = $lang === 'kk' ? $hub['title_kk'] : $hub['title_ru'];
        $description = $lang === 'kk' ? $hub['desc_kk'] : $hub['desc_ru'];
        $faq = $lang === 'kk' ? ($hub['faq_kk'] ?? []) : ($hub['faq_ru'] ?? []);

        $schema = [
            '@context' => 'https://schema.org',
            '@graph' => [
                [
                    '@type' => 'ItemList',
                    'name' => $title,
                    'numberOfItems' => count($models),
                    'itemListElement' => array_map(
                        static fn(array $m, int $i): array => [
                            '@type' => 'ListItem',
                            'position' => $i + 1,
                            'name' => $m['name'],
                            'url' => 'https://electromobil.kz' . I18n::url('/catalog/' . $m['brand'] . '/' . $m['slug'] . '/', $lang),
                        ],
                        $models,
                        array_keys($models)
                    ),
                ],
                [
                    '@type' => 'FAQPage',
                    'mainEntity' => array_map(
                        static fn(array $item): array => [
                            '@type' => 'Question',
                            'name' => $item['q'],
                            'acceptedAnswer' => ['@type' => 'Answer', 'text' => $item['a']],
                        ],
                        $faq
                    ),
                ],
            ],
        ];

        self::render('hub', compact('lang', 'title', 'description', 'hub', 'models', 'brandMap', 'hubs', 'faq', 'schema') + [
            'canonicalPath' => '/podborki/' . $hub['slug'] . '/',
        ]);
    }

    private static function renderCalculator(string $lang): void
    {
        $cities = Data::cities();
        $models = Data::models();

        $title = $lang === 'kk'
            ? 'Электромобиль vs Бензин калькуляторы (Қазақстан 2026) — үнемдеу және қуаттау құны'
            : 'Калькулятор «Электромобиль vs Бензин в Казахстане 2026» + расчёт зарядки';
        $description = $lang === 'kk'
            ? 'Қазақстан қалаларының кВт·сағ тарифтері бойынша электромобиль мен бензин автокөлігінің 5 жылдық шығынын және қуаттау уақытын есептеңіз.'
            : 'Точный расчёт выгоды владения электромобилем против бензинового авто в Казахстане с учётом тарифов кВт·ч вашего города, АИ-95, ТО и времени зарядки.';

        $schema = [
            '@context' => 'https://schema.org',
            '@type' => 'WebApplication',
            'name' => $title,
            'applicationCategory' => 'FinanceApplication',
            'operatingSystem' => 'All',
        ];

        self::render('calculator', compact('lang', 'title', 'description', 'cities', 'models', 'schema') + [
            'canonicalPath' => '/kalkulyator/',
        ]);
    }

    private static function renderCharging(string $lang, ?array $city): void
    {
        $cities = Data::cities();
        $citySlug = $city !== null ? $city['slug'] : null;
        $stations = Data::stations($citySlug);
        $mapCenter = Data::mapCenter($citySlug);
        $cityName = $city !== null ? ($lang === 'kk' ? $city['name_kk'] : $city['name_ru']) : '';
        $cityIn = $city !== null ? ($lang === 'kk' ? $city['in_kk'] : $city['in_ru']) : ($lang === 'kk' ? 'Қазақстанда' : 'в Казахстане');

        $title = $lang === 'kk'
            ? "Электромобильдерді қуаттау станцияларының картасы {$cityIn} (GB/T, CCS2) — 2026"
            : "Карта зарядных станций для электромобилей {$cityIn} (GB/T, CCS2, Type 2) — 2026";
        $description = $lang === 'kk'
            ? "{$cityIn} ЭҚС интерактивті картасы: жылдам DC (60–160 кВт) және AC станциялар, GB/T пен CCS2 қосқыштары, кВт·сағ тарифтері."
            : "Интерактивная карта зарядных станций {$cityIn}: быстрые DC (60–160 кВт) и AC ЭЗС с фильтрами по GB/T, CCS2 и тарифам кВт·ч.";

        self::render('charging', compact('lang', 'title', 'description', 'cities', 'city', 'cityName', 'cityIn', 'stations', 'mapCenter') + [
            'canonicalPath' => $city !== null ? '/zaryadki/' . $city['slug'] . '/' : '/zaryadki/',
            'loadLeaflet' => true,
        ]);
    }

    private static function renderServices(string $lang, ?array $city): void
    {
        $cities = Data::cities();
        $cityName = $city !== null ? ($lang === 'kk' ? $city['name_kk'] : $city['name_ru']) : '';
        $cityIn = $city !== null ? ($lang === 'kk' ? $city['in_kk'] : $city['in_ru']) : ($lang === 'kk' ? 'Қазақстанда' : 'в Казахстане');

        $title = $lang === 'kk'
            ? "Электромобиль сервистері {$cityIn}: русификация, батарея жөндеу, қуаттағыш орнату"
            : "EV-сервисы {$cityIn}: русификация Zeekr/BYD/Lixiang, мастер-аккаунты, установка зарядок";
        $description = $lang === 'kk'
            ? "{$cityIn} электромобильдерге маманданған СТО, русификация, eSIM/мастер-аккаунт және паркингке Wallbox орнату қызметтері."
            : "Профильные сервисы для электромобилей {$cityIn}: русификация и прошивка китайских EV, передача мастер-аккаунтов, ремонт ВВБ и установка настенных зарядок в ЖК.";

        self::render('services', compact('lang', 'title', 'description', 'cities', 'city', 'cityName', 'cityIn') + [
            'canonicalPath' => $city !== null ? '/servisy/' . $city['slug'] . '/' : '/servisy/',
        ]);
    }

    private static function renderGuides(string $lang): void
    {
        $guides = Data::guides();
        $title = $lang === 'kk'
            ? 'Қазақстанда электромобиль иелену бойынша нұсқаулықтар — Electromobil.kz'
            : 'Экспертные гиды по электромобилям в Казахстане — Electromobil.kz';
        $description = $lang === 'kk'
            ? 'Кедендік рәсімдеу, GB/T және CCS2 адаптерлері, −30°C қысқы пайдалану, паркингте қуаттау және LFP/NMC батареялары.'
            : 'Практические руководства для владельцев EV в РК: квоты и растаможка, переходники GB/T/CCS2, зима в Астане, установка зарядки в ЖК и выбор батареи.';

        self::render('guides', compact('lang', 'title', 'description', 'guides') + [
            'canonicalPath' => '/gidy/',
        ]);
    }

    private static function renderGuide(string $lang, array $guide): void
    {
        $guides = Data::guides();
        $title = $lang === 'kk' ? $guide['title_kk'] : $guide['title_ru'];
        $description = $lang === 'kk' ? $guide['summary_kk'] : $guide['summary_ru'];
        $schema = [
            '@context' => 'https://schema.org',
            '@type' => 'Article',
            'headline' => $title,
            'description' => $description,
            'inLanguage' => $lang === 'kk' ? 'kk-KZ' : 'ru-KZ',
            'publisher' => ['@type' => 'Organization', 'name' => 'Electromobil.kz'],
        ];

        self::render('guide', compact('lang', 'title', 'description', 'guide', 'guides', 'schema') + [
            'canonicalPath' => '/gidy/' . $guide['slug'] . '/',
        ]);
    }

    private static function renderPartners(string $lang): void
    {
        $title = $lang === 'kk'
            ? 'Автосалондар, импорттаушылар және EV-сервистерге — Electromobil.kz'
            : 'Партнёрам: автозагрузка прайсов EV и реклама — Electromobil.kz';
        $description = $lang === 'kk'
            ? 'Google Таблица немесе Telegram-арна арқылы электромобильдер прайсын тегін автожаңарту және ҚР-да мақсатты клиенттер тарту.'
            : 'Подключите автообновление наличия электромобилей через Google Таблицу или Telegram-канал с автоконвертацией USD/CNY в тенге.';

        self::render('partners', compact('lang', 'title', 'description') + [
            'canonicalPath' => '/partneram/',
        ]);
    }

    private static function render404(string $lang, string $route): void
    {
        $title = '404 — ' . I18n::t('not_found_title', $lang);
        $description = I18n::t('not_found_sub', $lang);
        self::render('404', compact('lang', 'title', 'description', 'route') + [
            'canonicalPath' => '/',
            'noindex' => true,
        ], 404);
    }

    private static function serveRobots(): void
    {
        header('Content-Type: text/plain; charset=UTF-8');
        echo "User-agent: *\n";
        echo "Allow: /\n\n";
        echo "Sitemap: https://electromobil.kz/sitemap.xml\n";
    }

    private static function serveSitemap(): void
    {
        header('Content-Type: application/xml; charset=UTF-8');
        $today = date('Y-m-d');
        $paths = ['/', '/catalog/', '/kalkulyator/', '/zaryadki/', '/servisy/', '/gidy/', '/partneram/'];

        foreach (Data::brands() as $b) {
            $paths[] = '/catalog/' . $b['slug'] . '/';
        }
        foreach (Data::models() as $m) {
            $paths[] = '/catalog/' . $m['brand'] . '/' . $m['slug'] . '/';
        }
        foreach (Data::hubs() as $h) {
            $paths[] = '/podborki/' . $h['slug'] . '/';
        }
        foreach (Data::guides() as $g) {
            $paths[] = '/gidy/' . $g['slug'] . '/';
        }
        foreach (Data::cities() as $c) {
            $paths[] = '/zaryadki/' . $c['slug'] . '/';
            $paths[] = '/servisy/' . $c['slug'] . '/';
        }

        echo '<?xml version="1.0" encoding="UTF-8"?>' . "\n";
        echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' . "\n";
        foreach (['ru', 'kk'] as $lang) {
            foreach ($paths as $p) {
                $loc = 'https://electromobil.kz' . I18n::url($p, $lang);
                $prio = $p === '/' ? '1.0' : (strpos($p, '/catalog/') === 0 ? '0.8' : '0.7');
                echo "  <url><loc>" . htmlspecialchars($loc, ENT_XML1) . "</loc><lastmod>{$today}</lastmod><priority>{$prio}</priority></url>\n";
            }
        }
        echo "</urlset>\n";
    }
}
