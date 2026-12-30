<?php
declare(strict_types=1);

final class Data
{
    private static array $cache = [];

    private static function load(string $file): array
    {
        if (!isset(self::$cache[$file])) {
            $path = __DIR__ . '/../data/' . $file;
            if (!is_file($path)) {
                self::$cache[$file] = [];
            } else {
                $decoded = json_decode((string) file_get_contents($path), true);
                self::$cache[$file] = is_array($decoded) ? $decoded : [];
            }
        }
        return self::$cache[$file];
    }

    public static function cities(): array
    {
        return self::load('cities.json');
    }

    public static function cityBySlug(string $slug): ?array
    {
        foreach (self::cities() as $city) {
            if ($city['slug'] === $slug) {
                return $city;
            }
        }
        return null;
    }

    public static function brands(): array
    {
        return self::load('brands.json');
    }

    public static function brandMap(): array
    {
        $map = [];
        foreach (self::brands() as $b) {
            $map[$b['slug']] = $b;
        }
        return $map;
    }

    public static function brandBySlug(string $slug): ?array
    {
        $map = self::brandMap();
        return $map[$slug] ?? null;
    }

    public static function models(): array
    {
        return self::load('models.json');
    }

    public static function modelsByBrand(string $brandSlug): array
    {
        return array_values(array_filter(
            self::models(),
            static fn(array $m): bool => $m['brand'] === $brandSlug
        ));
    }

    public static function modelBySlug(string $brandSlug, string $modelSlug): ?array
    {
        foreach (self::models() as $m) {
            if ($m['brand'] === $brandSlug && $m['slug'] === $modelSlug) {
                return $m;
            }
        }
        return null;
    }

    public static function hubs(): array
    {
        return self::load('hubs.json');
    }

    public static function hubBySlug(string $slug): ?array
    {
        foreach (self::hubs() as $h) {
            if ($h['slug'] === $slug) {
                return $h;
            }
        }
        return null;
    }

    public static function filterModelsForHub(array $hub): array
    {
        $f = $hub['filter'] ?? [];
        $brandMap = self::brandMap();
        return array_values(array_filter(self::models(), static function (array $m) use ($f, $brandMap): bool {
            if (isset($f['max_price']) && $m['price_min_kzt'] > (int) $f['max_price']) {
                return false;
            }
            if (isset($f['powertrains']) && !in_array($m['powertrain'], $f['powertrains'], true)) {
                return false;
            }
            if (isset($f['bodies']) && !in_array($m['body'], $f['bodies'], true)) {
                return false;
            }
            if (isset($f['min_range_cltc']) && $m['range_cltc_km'] < (int) $f['min_range_cltc']) {
                return false;
            }
            if (isset($f['drive']) && $m['drive'] !== $f['drive']) {
                return false;
            }
            if (!empty($f['china_only'])) {
                $country = $brandMap[$m['brand']]['country_ru'] ?? '';
                if (stripos($country, 'Китай') === false) {
                    return false;
                }
            }
            if (!empty($f['winter_ready'])) {
                if ($m['powertrain'] === 'BEV') {
                    if (!$m['heat_pump'] || $m['range_winter_km'] < 330) {
                        return false;
                    }
                } else {
                    if ($m['drive'] !== 'AWD') {
                        return false;
                    }
                }
            }
            return true;
        }));
    }

    public static function guides(): array
    {
        return self::load('guides.json');
    }

    public static function guideBySlug(string $slug): ?array
    {
        foreach (self::guides() as $g) {
            if ($g['slug'] === $slug) {
                return $g;
            }
        }
        return null;
    }

    public static function stationsData(): array
    {
        return self::load('stations.json');
    }

    public static function stations(?string $citySlug = null): array
    {
        $all = self::stationsData()['stations'] ?? [];
        if ($citySlug === null || $citySlug === '') {
            return $all;
        }
        return array_values(array_filter(
            $all,
            static fn(array $s): bool => ($s['city'] ?? '') === $citySlug
        ));
    }

    public static function mapCenter(?string $citySlug = null): array
    {
        $centers = self::stationsData()['centers'] ?? [];
        if ($citySlug !== null && isset($centers[$citySlug])) {
            return $centers[$citySlug];
        }
        return ['lat' => 48.0196, 'lng' => 66.9237, 'zoom' => 5];
    }

    public static function formatPriceMln(int $kzt, string $lang = 'ru'): string
    {
        $mln = number_format($kzt / 1_000_000, 1, '.', '');
        $mln = rtrim(rtrim($mln, '0'), '.');
        return $mln . ' ' . I18n::t('mln_kzt', $lang);
    }

    public static function formatKzt(int $kzt): string
    {
        return number_format($kzt, 0, '.', ' ') . ' ₸';
    }

    public static function modelPhotoUrl(array $model): ?string
    {
        $rel = '/images/models/' . $model['brand'] . '/' . $model['slug'] . '.webp';
        $abs = __DIR__ . '/../public' . $rel;
        return is_file($abs) ? $rel : null;
    }

    public static function renderModelVisual(array $model, array $brandMap): string
    {
        $photo = self::modelPhotoUrl($model);
        $name = htmlspecialchars($model['name'], ENT_QUOTES, 'UTF-8');
        if ($photo !== null) {
            return '<img src="' . htmlspecialchars($photo, ENT_QUOTES, 'UTF-8') . '" alt="' . $name . '" loading="lazy" width="640" height="360" class="ev-card-img">';
        }
        $accent = $brandMap[$model['brand']]['accent'] ?? '#0d9488';
        $pt = htmlspecialchars($model['powertrain'], ENT_QUOTES, 'UTF-8');
        $bat = htmlspecialchars((string) $model['battery_kwh'], ENT_QUOTES, 'UTF-8');
        $port = htmlspecialchars($model['charge_port'], ENT_QUOTES, 'UTF-8');
        return '<div class="ev-visual-placeholder" style="--card-accent:' . htmlspecialchars($accent, ENT_QUOTES, 'UTF-8') . '">'
            . '<div class="ev-visual-grid"></div>'
            . '<div class="ev-visual-top"><span class="ev-pill">' . $pt . '</span><span class="ev-pill ev-pill-ghost">' . $port . '</span></div>'
            . '<div class="ev-visual-center"><span class="ev-visual-name">' . $name . '</span><span class="ev-visual-spec">' . $bat . ' kWh · ' . (int) $model['power_hp'] . ' hp · ' . (int) $model['voltage_v'] . 'V</span></div>'
            . '</div>';
    }
}
