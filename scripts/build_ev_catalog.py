#!/usr/bin/env python3
"""
Generate structured JSON datasets for electromobil.kz:
  - data/cities.json (21 KZ cities with real kWh tariffs & winter temps)
  - data/brands.json (15 EV/PHEV brands)
  - data/models.json (52 popular KZ EV/EREV/PHEV models with trims & winter range)
  - data/hubs.json   (10 B2C/B2B SEO hubs, RU + KK)
  - data/guides.json (5 in-depth KZ EV guides, RU + KK)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def write_json(name: str, payload) -> None:
    path = DATA_DIR / name
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)} ({len(payload)} entries)")


# 1. 21 cities of Kazakhstan with real electricity tariffs (KZT/kWh) & typical Jan temp
CITIES = [
    {"slug": "almaty", "name_ru": "Алматы", "name_kk": "Алматы", "in_ru": "в Алматы", "in_kk": "Алматыда", "kwh_day": 32.5, "kwh_night": 19.5, "jan_temp_c": -6, "stations_est": 240},
    {"slug": "astana", "name_ru": "Астана", "name_kk": "Астана", "in_ru": "в Астане", "in_kk": "Астанада", "kwh_day": 28.0, "kwh_night": 16.0, "jan_temp_c": -18, "stations_est": 165},
    {"slug": "shymkent", "name_ru": "Шымкент", "name_kk": "Шымкент", "in_ru": "в Шымкенте", "in_kk": "Шымкентте", "kwh_day": 31.0, "kwh_night": 18.5, "jan_temp_c": -1, "stations_est": 48},
    {"slug": "karaganda", "name_ru": "Караганда", "name_kk": "Қарағанды", "in_ru": "в Караганде", "in_kk": "Қарағандыда", "kwh_day": 27.5, "kwh_night": 15.5, "jan_temp_c": -16, "stations_est": 26},
    {"slug": "aktobe", "name_ru": "Актобе", "name_kk": "Ақтөбе", "in_ru": "в Актобе", "in_kk": "Ақтөбеде", "kwh_day": 25.0, "kwh_night": 14.5, "jan_temp_c": -15, "stations_est": 18},
    {"slug": "atyrau", "name_ru": "Атырау", "name_kk": "Атырау", "in_ru": "в Атырау", "in_kk": "Атырауда", "kwh_day": 24.5, "kwh_night": 14.0, "jan_temp_c": -9, "stations_est": 16},
    {"slug": "aktau", "name_ru": "Актау", "name_kk": "Ақтау", "in_ru": "в Актау", "in_kk": "Ақтауда", "kwh_day": 26.0, "kwh_night": 15.0, "jan_temp_c": -2, "stations_est": 15},
    {"slug": "pavlodar", "name_ru": "Павлодар", "name_kk": "Павлодар", "in_ru": "в Павлодаре", "in_kk": "Павлодарда", "kwh_day": 24.0, "kwh_night": 13.5, "jan_temp_c": -18, "stations_est": 14},
    {"slug": "ust-kamenogorsk", "name_ru": "Усть-Каменогорск", "name_kk": "Өскемен", "in_ru": "в Усть-Каменогорске", "in_kk": "Өскеменде", "kwh_day": 23.5, "kwh_night": 13.5, "jan_temp_c": -17, "stations_est": 14},
    {"slug": "kostanay", "name_ru": "Костанай", "name_kk": "Қостанай", "in_ru": "в Костанае", "in_kk": "Қостанайда", "kwh_day": 28.5, "kwh_night": 16.5, "jan_temp_c": -17, "stations_est": 15},
    {"slug": "taraz", "name_ru": "Тараз", "name_kk": "Тараз", "in_ru": "в Таразе", "in_kk": "Таразда", "kwh_day": 29.5, "kwh_night": 17.0, "jan_temp_c": -4, "stations_est": 12},
    {"slug": "uralsk", "name_ru": "Уральск", "name_kk": "Орал", "in_ru": "в Уральске", "in_kk": "Оралда", "kwh_day": 26.5, "kwh_night": 15.0, "jan_temp_c": -14, "stations_est": 11},
    {"slug": "semey", "name_ru": "Семей", "name_kk": "Семей", "in_ru": "в Семее", "in_kk": "Семейде", "kwh_day": 24.0, "kwh_night": 13.5, "jan_temp_c": -17, "stations_est": 10},
    {"slug": "petropavlovsk", "name_ru": "Петропавловск", "name_kk": "Петропавл", "in_ru": "в Петропавловске", "in_kk": "Петропавлда", "kwh_day": 27.0, "kwh_night": 15.5, "jan_temp_c": -19, "stations_est": 9},
    {"slug": "kyzylorda", "name_ru": "Кызылорда", "name_kk": "Қызылорда", "in_ru": "в Кызылорде", "in_kk": "Қызылордада", "kwh_day": 28.0, "kwh_night": 16.0, "jan_temp_c": -8, "stations_est": 8},
    {"slug": "kokshetau", "name_ru": "Кокшетау", "name_kk": "Көкшетау", "in_ru": "в Кокшетау", "in_kk": "Көкшетауда", "kwh_day": 27.5, "kwh_night": 15.5, "jan_temp_c": -18, "stations_est": 11},
    {"slug": "taldykorgan", "name_ru": "Талдыкорган", "name_kk": "Талдықорған", "in_ru": "в Талдыкоргане", "in_kk": "Талдықорғанда", "kwh_day": 31.5, "kwh_night": 18.5, "jan_temp_c": -9, "stations_est": 10},
    {"slug": "turkestan", "name_ru": "Туркестан", "name_kk": "Түркістан", "in_ru": "в Туркестане", "in_kk": "Түркістанда", "kwh_day": 30.5, "kwh_night": 18.0, "jan_temp_c": -3, "stations_est": 12},
    {"slug": "temirtau", "name_ru": "Темиртау", "name_kk": "Теміртау", "in_ru": "в Темиртау", "in_kk": "Теміртауда", "kwh_day": 27.5, "kwh_night": 15.5, "jan_temp_c": -16, "stations_est": 6},
    {"slug": "ekibastuz", "name_ru": "Экибастуз", "name_kk": "Екібастұз", "in_ru": "в Экибастузе", "in_kk": "Екібастұзда", "kwh_day": 23.0, "kwh_night": 13.0, "jan_temp_c": -18, "stations_est": 5},
    {"slug": "konaev", "name_ru": "Конаев", "name_kk": "Қонаев", "in_ru": "в Конаеве", "in_kk": "Қонаевта", "kwh_day": 32.0, "kwh_night": 19.0, "jan_temp_c": -7, "stations_est": 14},
]

# 2. Brands
BRANDS = [
    {"slug": "zeekr", "name": "Zeekr", "country_ru": "Китай (Geely Holding)", "country_kk": "Қытай (Geely Holding)", "official_kz": True, "accent": "#0f766e", "desc_ru": "Премиальный электробренд холдинга Geely на платформе SEA. Лидер продаж электромобилей в Казахстане с официальным дистрибьютором и мощной 800-вольтовой архитектурой.", "desc_kk": "Geely холдингінің SEA платформасындағы премиум электромобиль бренді. Қазақстандағы ең танымал электромобиль маркасы."},
    {"slug": "byd", "name": "BYD", "country_ru": "Китай", "country_kk": "Қытай", "official_kz": True, "accent": "#0284c7", "desc_ru": "Мировой лидер по производству электромобилей и гибридов DM-i с фирменными безопасными батареями Blade LFP. Официально представлен в Казахстане (Astana Motors).", "desc_kk": "Blade LFP қауіпсіз батареялары бар электромобильдер мен DM-i гибридтердің әлемдік көшбасшысы. Қазақстанда ресми түрде ұсынылған."},
    {"slug": "li-auto", "name": "Li Auto (Lixiang)", "country_ru": "Китай", "country_kk": "Қытай", "official_kz": False, "accent": "#059669", "desc_ru": "Главный хит среди последовательных гибридов (EREV) в Казахстане. Сочетают запас хода более 1 100 км на бензине+электричестве, пневмоподвеску и семейный комфорт.", "desc_kk": "Қазақстандағы ең танымал тізбекті гибридтер (EREV). 1 100 км-ден астам жүріс қоры мен отбасылық жайлылықты біріктіреді."},
    {"slug": "deepal", "name": "Deepal (Shenlan)", "country_ru": "Китай (Changan)", "country_kk": "Қытай (Changan)", "official_kz": True, "accent": "#2563eb", "desc_ru": "Суббренд Changan для электромобилей и гибридов EREV. Отличается агрессивным дизайном, высоким оснащением и доступной ценой в сегменте до 16–18 млн ₸.", "desc_kk": "Changan корпорациясының электромобильдер мен EREV гибридтер суббренді. Қолжетімді бағасы мен бай жабдықталуымен ерекшеленеді."},
    {"slug": "avatr", "name": "Avatr", "country_ru": "Китай (Changan + Huawei + CATL)", "country_kk": "Қытай (Changan + Huawei + CATL)", "official_kz": False, "accent": "#7c3aed", "desc_ru": "Совместный проект Changan, Huawei (HarmonyOS/ADS) и CATL (батареи). Футуристичный дизайн, 800V зарядка и передовые ассистенты вождения.", "desc_kk": "Changan, Huawei және CATL бірлескен жобасы. Футуристік дизайн және 800V жылдам қуаттау жүйесі."},
    {"slug": "xiaomi", "name": "Xiaomi", "country_ru": "Китай", "country_kk": "Қытай", "official_kz": False, "accent": "#ea580c", "desc_ru": "Самые обсуждаемые китайские электромобили: спортседан SU7 и кроссовер YU7 с выдающейся динамикой, аэродинамикой и экосистемой HyperOS.", "desc_kk": "Жоғары динамикасы мен HyperOS экожүйесімен танымал болған Xiaomi SU7 және YU7 электромобильдері."},
    {"slug": "voyah", "name": "Voyah", "country_ru": "Китай (Dongfeng)", "country_kk": "Қытай (Dongfeng)", "official_kz": True, "accent": "#0369a1", "desc_ru": "Премиальный суббренд Dongfeng: кроссовер Free и бизнес-минивэн Dream в версиях EV и EREV, адаптированные к зимней эксплуатации.", "desc_kk": "Dongfeng концернінің премиум бренді: қысқы жағдайға бейімделген Free кроссовері мен Dream минивэні."},
    {"slug": "aito", "name": "AITO (Seres)", "country_ru": "Китай (Huawei + Seres)", "country_kk": "Қытай (Huawei + Seres)", "official_kz": False, "accent": "#4f46e5", "desc_ru": "Интеллектуальные гибриды и электромобили с электроникой Huawei. Кроссовер M9 стал прямым конкурентом европейскому люксу в Казахстане.", "desc_kk": "Huawei электроникасымен жабдықталған интеллектуалды гибридтер мен электромобильдер."},
    {"slug": "tesla", "name": "Tesla", "country_ru": "США / Китай", "country_kk": "АҚШ / Қытай", "official_kz": False, "accent": "#dc2626", "desc_ru": "Эталон энергоэффективности, OTA-обновлений и минимального расхода кВт·ч зимой. В Казахстане популярны рестайлинговые Model 3 Highland и Model Y Juniper.", "desc_kk": "Энергия тиімділігі мен бағдарламалық жаңартулардың эталоны. Қазақстанда Model 3 Highland және Model Y Juniper танымал."},
    {"slug": "lynk-co", "name": "Lynk & Co", "country_ru": "Китай / Швеция (Geely + Volvo)", "country_kk": "Қытай / Швеция (Geely + Volvo)", "official_kz": False, "accent": "#0d9488", "desc_ru": "Европейская управляемость Volvo и китайская электротехника Geely: гибридный бестселлер 08 EM-P и флагманский электроседан Z10.", "desc_kk": "Volvo басқарылуы мен Geely электр технологиясының үйлесімі: 08 EM-P гибриді және Z10 электроседаны."},
    {"slug": "hongqi", "name": "Hongqi", "country_ru": "Китай (FAW)", "country_kk": "Қытай (FAW)", "official_kz": True, "accent": "#b91c1c", "desc_ru": "Флагманский бренд концерна FAW: полноразмерный представительский электрокроссовер E-HS9 и практичный седан E-QM5.", "desc_kk": "FAW концернінің флагмандық бренді: E-HS9 электрокроссовері және E-QM5 электроседаны."},
    {"slug": "kia", "name": "Kia EV", "country_ru": "Южная Корея", "country_kk": "Оңтүстік Корея", "official_kz": True, "accent": "#334155", "desc_ru": "Электрическая линейка Kia на платформе E-GMP с европейским портом CCS2, 800-вольтовой зарядкой и официальной поддержкой в РК.", "desc_kk": "CCS2 порты мен 800V жылдам қуаттау жүйесі бар Kia E-GMP электр желісі."},
    {"slug": "hyundai", "name": "Hyundai Ioniq", "country_ru": "Южная Корея", "country_kk": "Оңтүстік Корея", "official_kz": True, "accent": "#1d4ed8", "desc_ru": "Линейка Ioniq 5 и Ioniq 6 на архитектуре 800V с функцией V2L (питание внешних приборов до 3.6 кВт) и быстрой зарядкой 10–80% за 18 минут.", "desc_kk": "800V архитектурасы мен V2L функциясы бар Hyundai Ioniq 5 және Ioniq 6 электромобильдері."},
    {"slug": "geely-galaxy", "name": "Geely Galaxy", "country_ru": "Китай (Geely)", "country_kk": "Қытай (Geely)", "official_kz": True, "accent": "#0891b2", "desc_ru": "Современная линейка доступных электромобилей и гибридов Geely (E5, E8, Starship 7) с новыми коротколезвийными батареями Aegis Short Blade LFP.", "desc_kk": "Жаңа Aegis Short Blade LFP батареялары бар қолжетімді Geely Galaxy электромобильдері мен гибридтері."},
    {"slug": "chery-exlantix", "name": "Exlantix / Rox / Chery EV", "country_ru": "Китай", "country_kk": "Қытай", "official_kz": True, "accent": "#15803d", "desc_ru": "Электрические и гибридные модели нового поколения из Китая: премиальная линейка Exlantix (Chery), внедорожный гибрид Rox 01 и Chery eQ7.", "desc_kk": "Қытайдан келетін жаңа буын электр және гибридті модельдер: Exlantix, Rox 01 және Chery eQ7."},
]

# Helper to compute realistic KZ winter/summer range if not overridden
def build_model(
    brand: str,
    slug: str,
    name: str,
    powertrain: str,
    body: str,
    drive: str,
    power_hp: int,
    accel: float,
    battery_kwh: float,
    chem: str,
    voltage: int,
    heat_pump: bool,
    port: str,
    ac_kw: float,
    dc_kw: int,
    charge_min: int,
    range_cltc: int,
    price_min_m: float,
    price_max_m: float,
    channel: str,
    trims: list,
    ev_range_km: int = 0,
    year: int = 2026,
    highlight_ru: str = "",
    highlight_kk: str = "",
):
    if powertrain == "BEV":
        summer_factor = 0.80 if range_cltc >= 500 else 0.78
        winter_factor = 0.56 if (chem == "NMC" and heat_pump) else (0.52 if heat_pump else 0.47)
        if chem == "LFP":
            winter_factor -= 0.03
        range_summer = int(round(range_cltc * summer_factor / 5) * 5)
        range_winter = int(round(range_cltc * winter_factor / 5) * 5)
        ev_only = range_cltc
    else:
        # EREV / PHEV: total hybrid range stays high even in winter due to ICE generator
        range_summer = int(round(range_cltc * 0.86 / 10) * 10)
        range_winter = int(round(range_cltc * 0.74 / 10) * 10)
        ev_only = ev_range_km or int(round(battery_kwh * 4.5))

    pros_ru = []
    pros_kk = []
    cons_ru = []
    cons_kk = []

    if voltage >= 800:
        pros_ru.append(f"Архитектура 800V — быстрая зарядка 20–80% за ~{charge_min} мин")
        pros_kk.append(f"800V архитектурасы — 20–80% жылдам қуаттау ~{charge_min} мин")
    if powertrain in ("EREV", "PHEV"):
        pros_ru.append(f"Последовательный гибрид: не боится трасс и морозов (−30°C), общий ход ~{range_winter} км зимой")
        pros_kk.append(f"Гибридті жүйе: қысқы аязда да ({range_winter} км) трассада сенімді жүріс")
    else:
        pros_ru.append(f"Нулевые затраты на замену масла, свечей и ремней — минимальный ТО")
        pros_kk.append(f"Май мен сүзгі ауыстыруды қажет етпейді — техникалық қызмет көрсету өте арзан")
    if chem == "LFP":
        pros_ru.append("Батарея LFP: ресурс 3 000+ циклов, можно спокойно заряжать до 100%")
        pros_kk.append("LFP батареясы: 3 000+ цикл ресурсі, 100%-ға дейін қауіпсіз қуатталады")
    else:
        pros_ru.append("Батарея NMC: лучше держит токоотдачу и запас хода в сильный мороз")
        pros_kk.append("NMC батареясы: қатты аязда қуатты жақсы сақтайды")
    if heat_pump:
        pros_ru.append("Заводской тепловой насос снижает расход энергии на обогрев салона зимой")
        pros_kk.append("Зауыттық жылу сорғысы қыста салонды жылытуға кететін энергияны үнемдейді")

    if port == "GB/T":
        cons_ru.append("Китайский порт GB/T — для части ЭЗС с CCS2 потребуется переходник")
        cons_kk.append("Қытайлық GB/T порты — кейбір CCS2 станциялары үшін адаптер қажет")
    if channel == "china_import":
        cons_ru.append("Поставка преимущественно под ключ из Китая — проверяйте русификацию и мастер-аккаунт")
        cons_kk.append("Негізінен Қытайдан әкелінеді — русификация мен мастер-аккаунтты тексеру керек")
    if powertrain == "BEV" and chem == "LFP":
        cons_ru.append(f"При −25°C реальный запас хода снижается до ~{range_winter} км (особенность LFP)")
        cons_kk.append(f"−25°C аязда нақты жүріс қоры ~{range_winter} км-ге дейін төмендейді")
    if powertrain in ("EREV", "PHEV"):
        cons_ru.append("Требует регламентного обслуживания бензинового ДВС-генератора")
        cons_kk.append("Бензинді қозғалтқыш-генераторға жоспарлы ТО жасау қажет")

    return {
        "id": f"{brand}-{slug}",
        "brand": brand,
        "slug": slug,
        "name": name,
        "powertrain": powertrain,
        "body": body,
        "drive": drive,
        "power_hp": power_hp,
        "accel_0_100": accel,
        "battery_kwh": battery_kwh,
        "battery_chem": chem,
        "voltage_v": voltage,
        "heat_pump": heat_pump,
        "charge_port": port,
        "ac_kw": ac_kw,
        "dc_kw": dc_kw,
        "charge_20_80_min": charge_min,
        "range_cltc_km": range_cltc,
        "ev_only_km": ev_only,
        "range_summer_km": range_summer,
        "range_winter_km": range_winter,
        "price_min_kzt": int(price_min_m * 1_000_000),
        "price_max_kzt": int(price_max_m * 1_000_000),
        "supply_channel": channel,
        "year": year,
        "trims": trims,
        "highlight_ru": highlight_ru,
        "highlight_kk": highlight_kk,
        "pros_ru": pros_ru[:3],
        "pros_kk": pros_kk[:3],
        "cons_ru": cons_ru[:2],
        "cons_kk": cons_kk[:2],
    }


MODELS = [
    # --- ZEEKR (5) ---
    build_model("zeekr", "001", "Zeekr 001", "BEV", "liftback", "AWD", 789, 3.3, 100.0, "NMC", 800, True, "GB/T", 11, 360, 15, 705, 19.5, 26.5, "both", [
        {"name": "WE 95 kWh AWD", "battery_kwh": 95, "drive": "AWD", "power_hp": 789, "price_kzt": 19500000},
        {"name": "ME 100 kWh AWD", "battery_kwh": 100, "drive": "AWD", "power_hp": 789, "price_kzt": 22200000},
        {"name": "YOU 100 kWh AWD (Пневма)", "battery_kwh": 100, "drive": "AWD", "power_hp": 789, "price_kzt": 25500000},
    ], highlight_ru="Главный премиальный электро-шутинг-брейк Казахстана с 800V и пневмой.", highlight_kk="800V және пневмоаспасы бар Қазақстандағы басты премиум электромобиль."),
    build_model("zeekr", "007", "Zeekr 007", "BEV", "sedan", "AWD", 646, 3.5, 100.0, "NMC", 800, True, "GB/T", 11, 360, 15, 770, 15.8, 21.5, "china_import", [
        {"name": "RWD 75 kWh LFP", "battery_kwh": 75, "drive": "RWD", "power_hp": 421, "price_kzt": 15800000},
        {"name": "AWD 75 kWh LFP", "battery_kwh": 75, "drive": "AWD", "power_hp": 646, "price_kzt": 17600000},
        {"name": "AWD 100 kWh NMC", "battery_kwh": 100, "drive": "AWD", "power_hp": 646, "price_kzt": 20900000},
    ], highlight_ru="Технологичный 800-вольтовый седан с ультрабыстрой зарядкой 5.5C.", highlight_kk="Ультражылдам 5.5C қуаттау жүйесі бар 800V технологиялық седан."),
    build_model("zeekr", "x", "Zeekr X", "BEV", "crossover", "AWD", 428, 3.7, 66.0, "NMC", 400, True, "GB/T", 11, 150, 28, 512, 13.5, 17.5, "both", [
        {"name": "Flagship RWD 66 kWh", "battery_kwh": 66, "drive": "RWD", "power_hp": 272, "price_kzt": 13500000},
        {"name": "Flagship AWD 66 kWh", "battery_kwh": 66, "drive": "AWD", "power_hp": 428, "price_kzt": 16400000},
    ], highlight_ru="Компактный городской кроссовер с динамикой спорткара и официальной гарантией в РК.", highlight_kk="Спорткар динамикасы бар ықшам қалалық электрокроссовер."),
    build_model("zeekr", "7x", "Zeekr 7X", "BEV", "crossover", "AWD", 646, 3.8, 100.0, "NMC", 800, True, "GB/T", 11, 360, 15, 705, 17.2, 23.0, "both", [
        {"name": "RWD 75 kWh Golden Battery", "battery_kwh": 75, "drive": "RWD", "power_hp": 421, "price_kzt": 17200000},
        {"name": "RWD 100 kWh Long Range", "battery_kwh": 100, "drive": "RWD", "power_hp": 421, "price_kzt": 19800000},
        {"name": "AWD 100 kWh Air Suspension", "battery_kwh": 100, "drive": "AWD", "power_hp": 646, "price_kzt": 22500000},
    ], highlight_ru="Новый семейный электрокроссовер Zeekr с классическим кузовом и высоким клиренсом.", highlight_kk="Жоғары клиренсі мен кең салоны бар жаңа отбасылық электрокроссовер."),
    build_model("zeekr", "009", "Zeekr 009", "BEV", "mpv", "AWD", 789, 3.9, 108.0, "NMC", 800, True, "GB/T", 11, 400, 14, 702, 34.0, 44.0, "both", [
        {"name": "7-Seat AWD 108 kWh", "battery_kwh": 108, "drive": "AWD", "power_hp": 789, "price_kzt": 34000000},
        {"name": "6-Seat Executive AWD", "battery_kwh": 108, "drive": "AWD", "power_hp": 789, "price_kzt": 38500000},
    ], highlight_ru="Электрический бизнес-минивэн с капитанскими креслами и 800V зарядкой.", highlight_kk="Капитандық орындықтары бар электр бизнес-минивэн."),

    # --- BYD (8) ---
    build_model("byd", "song-plus-ev", "BYD Song Plus EV", "BEV", "crossover", "FWD", 218, 8.5, 87.0, "LFP", 400, True, "GB/T", 7, 140, 30, 605, 11.8, 15.5, "both", [
        {"name": "520 km Flagship (71.8 kWh)", "battery_kwh": 71.8, "drive": "FWD", "power_hp": 204, "price_kzt": 11800000},
        {"name": "605 km Flagship (87.0 kWh)", "battery_kwh": 87.0, "drive": "FWD", "power_hp": 218, "price_kzt": 14600000},
    ], highlight_ru="Самый массовый и ликвидный электрокроссовер Казахстана на батарее Blade LFP.", highlight_kk="Blade LFP батареясындағы Қазақстанның ең өтімді электрокроссовері."),
    build_model("byd", "song-plus-dmi", "BYD Song Plus DM-i", "PHEV", "crossover", "FWD", 218, 7.9, 26.6, "LFP", 400, False, "GB/T", 7, 54, 30, 1450, 11.2, 14.8, "both", [
        {"name": "112 km Flagship (18.3 kWh)", "battery_kwh": 18.3, "drive": "FWD", "power_hp": 218, "price_kzt": 11200000},
        {"name": "160 km Flagship Plus (26.6 kWh)", "battery_kwh": 26.6, "drive": "FWD", "power_hp": 218, "price_kzt": 13900000},
    ], ev_range_km=160, highlight_ru="Бестселлер гибридов DM-i: расход 4.5 л/100 км и 160 км чисто на электротяге.", highlight_kk="DM-i гибридтер бестселлері: 100 км-ге 4.5 л шығын және 160 км электр жүріс."),
    build_model("byd", "yuan-plus", "BYD Yuan Plus (Atto 3)", "BEV", "crossover", "FWD", 204, 7.3, 60.5, "LFP", 400, True, "GB/T", 7, 88, 32, 510, 9.8, 12.6, "both", [
        {"name": "430 km Leading (49.9 kWh)", "battery_kwh": 49.9, "drive": "FWD", "power_hp": 204, "price_kzt": 9800000},
        {"name": "510 km Excellence (60.5 kWh)", "battery_kwh": 60.5, "drive": "FWD", "power_hp": 204, "price_kzt": 11900000},
    ], highlight_ru="Оптимальный городской электрокроссовер с тепловым насосом и ценой от 9.8 млн ₸.", highlight_kk="Жылу сорғысы бар тиімді қалалық электрокроссовер."),
    build_model("byd", "seal", "BYD Seal EV", "BEV", "sedan", "AWD", 530, 3.8, 82.5, "LFP", 800, True, "GB/T", 7, 150, 26, 650, 14.5, 19.5, "both", [
        {"name": "550 km RWD", "battery_kwh": 61.4, "drive": "RWD", "power_hp": 231, "price_kzt": 14500000},
        {"name": "650 km AWD Performance", "battery_kwh": 82.5, "drive": "AWD", "power_hp": 530, "price_kzt": 18800000},
    ], highlight_ru="Спортивный электроседан с технологией CTB (батарея — часть силовой структуры кузова).", highlight_kk="CTB технологиясы бар спорттық электроседан."),
    build_model("byd", "han-ev", "BYD Han EV", "BEV", "sedan", "AWD", 517, 3.9, 85.4, "LFP", 800, True, "GB/T", 7, 155, 25, 610, 15.5, 21.0, "both", [
        {"name": "605 km RWD Honor", "battery_kwh": 72.0, "drive": "RWD", "power_hp": 228, "price_kzt": 15500000},
        {"name": "610 km AWD Flagship", "battery_kwh": 85.4, "drive": "AWD", "power_hp": 517, "price_kzt": 19900000},
    ], highlight_ru="Флагманский бизнес-седан BYD с мягкой подвеской DiSus-C и полным приводом.", highlight_kk="DiSus-C аспасы мен толық жетегі бар BYD флагмандық бизнес-седаны."),
    build_model("byd", "seagull", "BYD Seagull", "BEV", "hatchback", "FWD", 75, 13.0, 38.9, "LFP", 400, False, "GB/T", 7, 40, 30, 405, 6.2, 7.8, "china_import", [
        {"name": "305 km Vitality (30.1 kWh)", "battery_kwh": 30.1, "drive": "FWD", "power_hp": 75, "price_kzt": 6200000},
        {"name": "405 km Flying (38.9 kWh)", "battery_kwh": 38.9, "drive": "FWD", "power_hp": 75, "price_kzt": 7400000},
    ], highlight_ru="Самый доступный новый электромобиль для города и доставки от 6.2 млн ₸.", highlight_kk="Қалаға арналған ең қолжетімді жаңа электромобиль (6.2 млн ₸ бастап)."),
    build_model("byd", "dolphin", "BYD Dolphin", "BEV", "hatchback", "FWD", 177, 7.5, 60.5, "LFP", 400, True, "GB/T", 7, 88, 30, 520, 8.2, 10.5, "china_import", [
        {"name": "420 km Freedom (44.9 kWh)", "battery_kwh": 44.9, "drive": "FWD", "power_hp": 95, "price_kzt": 8200000},
        {"name": "520 km Knight (60.5 kWh)", "battery_kwh": 60.5, "drive": "FWD", "power_hp": 177, "price_kzt": 10200000},
    ], highlight_ru="Просторный хэтчбек C-класса с тепловым насосом и расходом 11 кВт·ч/100 км.", highlight_kk="Жылу сорғысы мен төмен энергия шығыны бар кең хэтчбек."),
    build_model("byd", "leopard-5", "BYD Leopard 5 (Bao 5)", "PHEV", "suv", "AWD", 687, 4.8, 31.8, "LFP", 400, False, "GB/T", 7, 100, 16, 1200, 18.5, 24.5, "china_import", [
        {"name": "Explorer 4WD", "battery_kwh": 31.8, "drive": "AWD", "power_hp": 687, "price_kzt": 18500000},
        {"name": "Yunnan Flagship (DiSus-P)", "battery_kwh": 31.8, "drive": "AWD", "power_hp": 687, "price_kzt": 23500000},
    ], ev_range_km=125, highlight_ru="Рамный гибридный внедорожник на 687 л.с. с 3 блокировками и 1 200 км хода.", highlight_kk="687 а.к. қуаты мен 3 бұғаттауы бар рамалы гибридті жол талғамайтын көлік."),

    # --- LI AUTO (5) ---
    build_model("li-auto", "l6", "Li Auto L6", "EREV", "crossover", "AWD", 408, 5.4, 36.8, "LFP", 400, True, "GB/T", 7, 75, 20, 1390, 17.5, 20.5, "china_import", [
        {"name": "L6 Pro AWD", "battery_kwh": 36.8, "drive": "AWD", "power_hp": 408, "price_kzt": 17500000},
        {"name": "L6 Max AWD (LiDAR + Холодильник)", "battery_kwh": 36.8, "drive": "AWD", "power_hp": 408, "price_kzt": 19800000},
    ], ev_range_km=212, highlight_ru="Самый доступный Lixiang: 5 мест, полный привод и запас хода 1 390 км.", highlight_kk="Ең қолжетімді Lixiang: 5 орын, толық жетек және 1 390 км жүріс қоры."),
    build_model("li-auto", "l7", "Li Auto L7", "EREV", "crossover", "AWD", 449, 5.3, 52.3, "NMC", 400, True, "GB/T", 7, 90, 25, 1421, 21.5, 27.5, "china_import", [
        {"name": "L7 Pro (42.8 kWh)", "battery_kwh": 42.8, "drive": "AWD", "power_hp": 449, "price_kzt": 21500000},
        {"name": "L7 Max (42.8 kWh + LiDAR)", "battery_kwh": 42.8, "drive": "AWD", "power_hp": 449, "price_kzt": 23800000},
        {"name": "L7 Ultra (52.3 kWh)", "battery_kwh": 52.3, "drive": "AWD", "power_hp": 449, "price_kzt": 26500000},
    ], ev_range_km=286, highlight_ru="Хит Алматы и Астаны: 5-местный флагман с пневмой и 286 км на батарее.", highlight_kk="Алматы мен Астананың хиті: пневмоаспалы 5 орынды премиум гибрид."),
    build_model("li-auto", "l8", "Li Auto L8", "EREV", "crossover", "AWD", 449, 5.3, 52.3, "NMC", 400, True, "GB/T", 7, 90, 25, 1415, 23.0, 29.0, "china_import", [
        {"name": "L8 Pro 6-Seat", "battery_kwh": 42.8, "drive": "AWD", "power_hp": 449, "price_kzt": 23000000},
        {"name": "L8 Ultra 6-Seat (52.3 kWh)", "battery_kwh": 52.3, "drive": "AWD", "power_hp": 449, "price_kzt": 28000000},
    ], ev_range_km=280, highlight_ru="6-местный семейный кроссовер с капитанскими креслами второго ряда.", highlight_kk="Екінші қатардағы капитандық орындықтары бар 6 орынды отбасылық кроссовер."),
    build_model("li-auto", "l9", "Li Auto L9", "EREV", "crossover", "AWD", 449, 5.3, 52.3, "NMC", 400, True, "GB/T", 7, 90, 25, 1412, 27.5, 34.0, "china_import", [
        {"name": "L9 Pro AWD", "battery_kwh": 52.3, "drive": "AWD", "power_hp": 449, "price_kzt": 27500000},
        {"name": "L9 Ultra AWD (Двухкамерная пневма)", "battery_kwh": 52.3, "drive": "AWD", "power_hp": 449, "price_kzt": 32500000},
    ], ev_range_km=280, highlight_ru="Полноразмерный 6-местный флагман с потолочным OLED-экраном, массажем и холодильником.", highlight_kk="OLED-экран, массаж және тоңазытқышы бар 6 орынды флагман."),
    build_model("li-auto", "mega", "Li Auto Mega", "BEV", "mpv", "AWD", 544, 5.5, 102.7, "NMC", 800, True, "GB/T", 11, 520, 12, 710, 34.5, 41.0, "china_import", [
        {"name": "Mega Max AWD 102.7 kWh", "battery_kwh": 102.7, "drive": "AWD", "power_hp": 544, "price_kzt": 35500000},
    ], highlight_ru="Самый быстрозаряжаемый электро-минивэн (5C, 500 км за 12 минут).", highlight_kk="Ең жылдам қуатталатын электр минивэн (12 минутта 500 км)."),

    # --- DEEPAL (3) ---
    build_model("deepal", "s07", "Deepal S07 (S7)", "EREV", "crossover", "RWD", 238, 7.6, 39.0, "LFP", 400, True, "GB/T", 7, 90, 18, 1200, 12.2, 16.5, "both", [
        {"name": "S07 EREV 215 km (31.7 kWh)", "battery_kwh": 31.7, "drive": "RWD", "power_hp": 238, "price_kzt": 12200000},
        {"name": "S07 EREV 285 km (39.0 kWh)", "battery_kwh": 39.0, "drive": "RWD", "power_hp": 238, "price_kzt": 14400000},
        {"name": "S07 EV 520 km (68.8 kWh)", "battery_kwh": 68.8, "drive": "RWD", "power_hp": 258, "price_kzt": 15200000},
    ], ev_range_km=285, highlight_ru="Стильный кроссовер с безрамочными дверьми и поворотным экраном по лучшей цене в классе.", highlight_kk="Жақтаусыз есіктері мен тиімді бағасы бар стильді кроссовер."),
    build_model("deepal", "l07", "Deepal L07 (SL03)", "EREV", "liftback", "RWD", 238, 7.2, 35.1, "LFP", 400, True, "GB/T", 7, 85, 18, 1400, 11.4, 14.5, "china_import", [
        {"name": "L07 EREV 230 km", "battery_kwh": 28.4, "drive": "RWD", "power_hp": 218, "price_kzt": 11400000},
        {"name": "L07 EV 530 km", "battery_kwh": 56.1, "drive": "RWD", "power_hp": 252, "price_kzt": 13200000},
    ], ev_range_km=230, highlight_ru="Спортивный лифтбек с запасом хода до 1 400 км и ассистентами Huawei Qiankun.", highlight_kk="1 400 км-ге дейін жүріс қоры бар спорттық лифтбек."),
    build_model("deepal", "g318", "Deepal G318", "EREV", "suv", "AWD", 430, 6.3, 35.1, "LFP", 400, False, "GB/T", 7, 70, 25, 1000, 15.8, 20.5, "china_import", [
        {"name": "G318 4WD Air Suspension", "battery_kwh": 35.1, "drive": "AWD", "power_hp": 430, "price_kzt": 17500000},
    ], ev_range_km=190, highlight_ru="Экспедиционный полноприводный гибрид с пневмоподвеской и танковым разворотом.", highlight_kk="Пневмоаспасы мен толық жетегі бар экспедициялық гибрид."),

    # --- AVATR (3) ---
    build_model("avatr", "11", "Avatr 11", "BEV", "crossover", "AWD", 578, 3.9, 116.8, "NMC", 800, True, "GB/T", 11, 240, 25, 700, 22.0, 29.5, "china_import", [
        {"name": "90 kWh RWD / AWD", "battery_kwh": 90.4, "drive": "AWD", "power_hp": 578, "price_kzt": 22000000},
        {"name": "116.8 kWh AWD Flagship", "battery_kwh": 116.8, "drive": "AWD", "power_hp": 578, "price_kzt": 27500000},
    ], highlight_ru="Футуристичный купе-кроссовер от Huawei + CATL с огромной батареей 116.8 кВт·ч.", highlight_kk="116.8 кВт·сағ үлкен батареясы бар Huawei + CATL кроссовері."),
    build_model("avatr", "12", "Avatr 12", "BEV", "liftback", "AWD", 578, 3.9, 94.5, "NMC", 800, True, "GB/T", 11, 240, 20, 650, 21.0, 28.0, "china_import", [
        {"name": "700 km RWD (94.5 kWh)", "battery_kwh": 94.5, "drive": "RWD", "power_hp": 313, "price_kzt": 21000000},
        {"name": "650 km AWD GT", "battery_kwh": 94.5, "drive": "AWD", "power_hp": 578, "price_kzt": 25800000},
    ], highlight_ru="Гран-турер без заднего стекла с цифровыми зеркалами и панорамным дисплеем 35.4″.", highlight_kk="35.4″ панорамалық дисплейі бар премиум электро-лифтбек."),
    build_model("avatr", "07", "Avatr 07", "EREV", "crossover", "AWD", 492, 4.9, 39.0, "LFP", 800, True, "GB/T", 11, 150, 15, 1100, 16.5, 22.0, "china_import", [
        {"name": "07 EREV Max RWD", "battery_kwh": 39.0, "drive": "RWD", "power_hp": 314, "price_kzt": 16500000},
        {"name": "07 EREV Ultra AWD", "battery_kwh": 39.0, "drive": "AWD", "power_hp": 492, "price_kzt": 20500000},
    ], ev_range_km=230, highlight_ru="Среднеразмерный премиум-кроссовер с гибридом Kunlun и пневмой.", highlight_kk="Kunlun гибридті жүйесі бар орта өлшемді премиум кроссовер."),

    # --- XIAOMI (2) ---
    build_model("xiaomi", "su7", "Xiaomi SU7", "BEV", "sedan", "AWD", 673, 2.78, 101.0, "NMC", 800, True, "GB/T", 11, 350, 19, 800, 16.5, 24.5, "china_import", [
        {"name": "SU7 Standard 73.6 kWh RWD", "battery_kwh": 73.6, "drive": "RWD", "power_hp": 299, "price_kzt": 16500000},
        {"name": "SU7 Pro 94.3 kWh RWD (830 km)", "battery_kwh": 94.3, "drive": "RWD", "power_hp": 299, "price_kzt": 19200000},
        {"name": "SU7 Max 101 kWh AWD (2.78 сек)", "battery_kwh": 101.0, "drive": "AWD", "power_hp": 673, "price_kzt": 23500000},
    ], highlight_ru="Главный спортседан 2025–2026: разгон 2.78 сек, рекордный запас хода 800 км CLTC.", highlight_kk="2.78 сек үдеу мен 800 км жүріс қоры бар ең танымал спортседан."),
    build_model("xiaomi", "yu7", "Xiaomi YU7", "BEV", "crossover", "AWD", 691, 3.2, 101.7, "NMC", 800, True, "GB/T", 11, 380, 16, 760, 19.5, 27.0, "china_import", [
        {"name": "YU7 Standard RWD (96.3 kWh)", "battery_kwh": 96.3, "drive": "RWD", "power_hp": 320, "price_kzt": 19500000},
        {"name": "YU7 Max AWD (101.7 kWh)", "battery_kwh": 101.7, "drive": "AWD", "power_hp": 691, "price_kzt": 25800000},
    ], highlight_ru="Долгожданный электрокроссовер Xiaomi — прямой конкурент Tesla Model Y и Zeekr 7X.", highlight_kk="Tesla Model Y мен Zeekr 7X-тің тікелей бәсекелесі — Xiaomi электрокроссовері."),

    # --- VOYAH (3) ---
    build_model("voyah", "free", "Voyah Free 318", "EREV", "crossover", "AWD", 490, 4.5, 43.0, "NMC", 400, True, "GB/T", 7, 85, 26, 1357, 17.5, 22.5, "both", [
        {"name": "Free 318 RWD", "battery_kwh": 43.0, "drive": "RWD", "power_hp": 272, "price_kzt": 17500000},
        {"name": "Free 318 AWD (Пневма)", "battery_kwh": 43.0, "drive": "AWD", "power_hp": 490, "price_kzt": 20800000},
    ], ev_range_km=259, highlight_ru="Европейское шасси, подъёмная панель с тремя экранами и 259 км на батарее.", highlight_kk="Үш экранды панель мен 259 км электр жүрісі бар премиум кроссовер."),
    build_model("voyah", "dream", "Voyah Dream", "EREV", "mpv", "AWD", 571, 5.9, 43.0, "NMC", 400, True, "GB/T", 7, 85, 28, 1231, 24.5, 32.0, "both", [
        {"name": "Dream PHEV AWD Executive", "battery_kwh": 43.0, "drive": "AWD", "power_hp": 571, "price_kzt": 25500000},
        {"name": "Dream EV 108.7 kWh AWD", "battery_kwh": 108.7, "drive": "AWD", "power_hp": 435, "price_kzt": 31000000},
    ], ev_range_km=235, highlight_ru="Бизнес-минивэн с полным приводом, пневмой и официальным сервисом в РК.", highlight_kk="Толық жетекті және пневмоаспалы бизнес-минивэн."),
    build_model("voyah", "passion", "Voyah Passion", "EREV", "sedan", "AWD", 530, 5.9, 43.0, "NMC", 400, True, "GB/T", 7, 85, 28, 1260, 18.0, 23.0, "both", [
        {"name": "Passion PHEV AWD", "battery_kwh": 43.0, "drive": "AWD", "power_hp": 530, "price_kzt": 18500000},
    ], ev_range_km=262, highlight_ru="Представительский седан длиной 5.1 м с массажем всех четырёх кресел.", highlight_kk="Ұзындығы 5.1 м, 4 орындық массажы бар өкілдік седан."),

    # --- AITO (3) ---
    build_model("aito", "m5", "AITO M5", "EREV", "crossover", "AWD", 496, 4.3, 42.0, "NMC", 400, True, "GB/T", 7, 75, 28, 1275, 17.8, 22.0, "china_import", [
        {"name": "M5 Max RWD", "battery_kwh": 42.0, "drive": "RWD", "power_hp": 272, "price_kzt": 17800000},
        {"name": "M5 Max RS AWD", "battery_kwh": 42.0, "drive": "AWD", "power_hp": 496, "price_kzt": 20900000},
    ], ev_range_km=230, highlight_ru="Драйверский кроссовер с алюминиевой подвеской и мультимедиа Huawei HarmonyOS.", highlight_kk="Алюминий аспасы мен Huawei HarmonyOS жүйесі бар динамикалық кроссовер."),
    build_model("aito", "m7", "AITO M7", "EREV", "crossover", "AWD", 449, 4.8, 42.0, "NMC", 400, True, "GB/T", 7, 80, 28, 1250, 19.5, 24.8, "china_import", [
        {"name": "M7 Pro 5-Seat AWD", "battery_kwh": 38.5, "drive": "AWD", "power_hp": 449, "price_kzt": 19500000},
        {"name": "M7 Ultra 6-Seat AWD", "battery_kwh": 42.0, "drive": "AWD", "power_hp": 449, "price_kzt": 23800000},
    ], ev_range_km=210, highlight_ru="Бестселлер в Китае: семейный кроссовер на 5/6 мест с автопилотом Huawei ADS.", highlight_kk="Huawei ADS автопилоты бар 5/6 орынды отбасылық кроссовер."),
    build_model("aito", "m9", "AITO M9", "EREV", "crossover", "AWD", 496, 4.9, 52.0, "NMC", 800, True, "GB/T", 11, 120, 25, 1402, 32.0, 41.0, "china_import", [
        {"name": "M9 Max EREV 52 kWh", "battery_kwh": 52.0, "drive": "AWD", "power_hp": 496, "price_kzt": 32500000},
        {"name": "M9 Ultra EV 100 kWh", "battery_kwh": 100.0, "drive": "AWD", "power_hp": 530, "price_kzt": 38500000},
    ], ev_range_km=275, highlight_ru="Флагман класса Maybach/Range Rover с лазерным проектором 32″ и матричными фарами.", highlight_kk="32″ лазерлік проекторы бар люкс флагмандық кроссовер."),

    # --- TESLA (3) ---
    build_model("tesla", "model-3", "Tesla Model 3 Highland", "BEV", "sedan", "AWD", 498, 4.4, 78.4, "NMC", 400, True, "CCS2", 11, 250, 24, 678, 17.5, 25.0, "china_import", [
        {"name": "RWD 60 kWh LFP", "battery_kwh": 60.0, "drive": "RWD", "power_hp": 264, "price_kzt": 17500000},
        {"name": "Long Range AWD 78.4 kWh", "battery_kwh": 78.4, "drive": "AWD", "power_hp": 498, "price_kzt": 22500000},
        {"name": "Performance AWD (3.1 сек)", "battery_kwh": 78.4, "drive": "AWD", "power_hp": 510, "price_kzt": 24800000},
    ], highlight_ru="Рестайлинг Highland: двойные стёкла, вентиляция сидений и лучший реальный расход кВт·ч.", highlight_kk="Highland жаңартуы: қос шыны, орындық желдетуі және үздік энергия үнемділігі."),
    build_model("tesla", "model-y", "Tesla Model Y Juniper", "BEV", "crossover", "AWD", 450, 4.3, 78.4, "NMC", 400, True, "CCS2", 11, 250, 25, 660, 19.5, 26.5, "china_import", [
        {"name": "RWD 62.5 kWh LFP", "battery_kwh": 62.5, "drive": "RWD", "power_hp": 299, "price_kzt": 19500000},
        {"name": "Long Range AWD 78.4 kWh", "battery_kwh": 78.4, "drive": "AWD", "power_hp": 450, "price_kzt": 24500000},
    ], highlight_ru="Обновлённый мировой бестселлер: переработанная подвеска, тихий салон и огромный багажник.", highlight_kk="Жаңартылған әлемдік бестселлер: жұмсақ аспа және үлкен жүксалғыш."),
    build_model("tesla", "model-x", "Tesla Model X Plaid", "BEV", "crossover", "AWD", 1020, 2.6, 100.0, "NMC", 400, True, "CCS2", 11, 250, 28, 576, 42.0, 56.0, "china_import", [
        {"name": "Dual Motor AWD", "battery_kwh": 100.0, "drive": "AWD", "power_hp": 670, "price_kzt": 42000000},
        {"name": "Plaid Tri-Motor (1020 л.с.)", "battery_kwh": 100.0, "drive": "AWD", "power_hp": 1020, "price_kzt": 53000000},
    ], highlight_ru="1 020 л.с., двери «крылья сокола» и разгон до 100 км/ч за 2.6 секунды.", highlight_kk="1 020 а.к., 2.6 секундта 100 км/сағ жылдамдыққа жететін флагман."),

    # --- LYNK & CO (2) ---
    build_model("lynk-co", "08", "Lynk & Co 08 EM-P", "PHEV", "crossover", "AWD", 593, 4.6, 39.6, "NMC", 400, True, "GB/T", 7, 85, 28, 1200, 15.8, 19.8, "china_import", [
        {"name": "245 Halo FWD (39.6 kWh)", "battery_kwh": 39.6, "drive": "FWD", "power_hp": 381, "price_kzt": 15800000},
        {"name": "220 Time AWD (593 л.с.)", "battery_kwh": 39.6, "drive": "AWD", "power_hp": 593, "price_kzt": 18900000},
    ], ev_range_km=220, highlight_ru="Шведская платформа CMA Evo, музыка Harman Kardon 23 динамика и 593 л.с.", highlight_kk="CMA Evo платформасы, Harman Kardon 23 динамигі және 593 а.к. қуат."),
    build_model("lynk-co", "z10", "Lynk & Co Z10", "BEV", "sedan", "AWD", 789, 3.5, 95.0, "LFP", 800, True, "GB/T", 11, 360, 15, 702, 16.5, 22.5, "china_import", [
        {"name": "766 km RWD 95 kWh", "battery_kwh": 95.0, "drive": "RWD", "power_hp": 421, "price_kzt": 16800000},
        {"name": "702 km AWD 800V Ultra", "battery_kwh": 95.0, "drive": "AWD", "power_hp": 789, "price_kzt": 21500000},
    ], highlight_ru="Соплатформенник Zeekr 001 в кузове седан с пневмой и 800-вольтовой зарядкой.", highlight_kk="Zeekr 001 платформасындағы 800V пневмоаспалы электроседан."),

    # --- HONGQI (2) ---
    build_model("hongqi", "e-hs9", "Hongqi E-HS9", "BEV", "suv", "AWD", 551, 4.8, 120.0, "NMC", 400, True, "GB/T", 11, 140, 40, 660, 29.0, 39.5, "both", [
        {"name": "Flagship 99 kWh 6-Seat", "battery_kwh": 99.0, "drive": "AWD", "power_hp": 551, "price_kzt": 29500000},
        {"name": "Executive 120 kWh 4/6-Seat", "battery_kwh": 120.0, "drive": "AWD", "power_hp": 551, "price_kzt": 37500000},
    ], highlight_ru="Монументальный представительский электро-внедорожник с батареей до 120 кВт·ч.", highlight_kk="120 кВт·сағ батареясы бар представительді электр жол талғамайтын көлік."),
    build_model("hongqi", "e-qm5", "Hongqi E-QM5", "BEV", "sedan", "FWD", 190, 9.5, 72.0, "LFP", 400, False, "GB/T", 7, 70, 35, 610, 9.2, 11.8, "china_import", [
        {"name": "500 km Standard (56 kWh)", "battery_kwh": 56.0, "drive": "FWD", "power_hp": 136, "price_kzt": 9200000},
        {"name": "610 km Plus (72 kWh)", "battery_kwh": 72.0, "drive": "FWD", "power_hp": 190, "price_kzt": 11200000},
    ], highlight_ru="Огромный 5-метровый седан для комфортного такси (Комфорт+/Бизнес) по цене B-класса.", highlight_kk="Кең 5 метрлік электроседан — отбасы мен бизнес-таксиге тиімді шешім."),

    # --- KIA (3) ---
    build_model("kia", "ev5", "Kia EV5", "BEV", "crossover", "AWD", 313, 6.1, 88.1, "LFP", 400, True, "GB/T", 11, 140, 27, 630, 13.8, 18.5, "both", [
        {"name": "530 km FWD (64.2 kWh)", "battery_kwh": 64.2, "drive": "FWD", "power_hp": 218, "price_kzt": 13800000},
        {"name": "720 km Long Range (88.1 kWh)", "battery_kwh": 88.1, "drive": "FWD", "power_hp": 218, "price_kzt": 16200000},
        {"name": "630 km AWD GT-Line", "battery_kwh": 88.1, "drive": "AWD", "power_hp": 313, "price_kzt": 18200000},
    ], highlight_ru="Практичный семейный электрокроссовер Kia на батарее BYD Blade с холодильником в консоли.", highlight_kk="BYD Blade батареясы мен кең салоны бар Kia отбасылық электрокроссовері."),
    build_model("kia", "ev6", "Kia EV6", "BEV", "crossover", "AWD", 325, 5.2, 84.0, "NMC", 800, True, "CCS2", 11, 240, 18, 560, 23.5, 31.0, "both", [
        {"name": "Long Range AWD 84 kWh", "battery_kwh": 84.0, "drive": "AWD", "power_hp": 325, "price_kzt": 24500000},
        {"name": "EV6 GT AWD (585 л.с.)", "battery_kwh": 84.0, "drive": "AWD", "power_hp": 585, "price_kzt": 30500000},
    ], highlight_ru="Европейский порт CCS2, зарядка 10–80% за 18 минут и официальная гарантия Kia в РК.", highlight_kk="CCS2 порты, 18 минутта 10–80% қуаттау және ресми кепілдік."),
    build_model("kia", "ev9", "Kia EV9", "BEV", "suv", "AWD", 385, 5.3, 99.8, "NMC", 800, True, "CCS2", 11, 240, 24, 505, 38.0, 46.0, "both", [
        {"name": "GT-Line 6/7-Seat AWD 99.8 kWh", "battery_kwh": 99.8, "drive": "AWD", "power_hp": 385, "price_kzt": 41500000},
    ], highlight_ru="Флагманский 3-рядный электрокроссовер Kia с поворотными креслами и 800V.", highlight_kk="Үш қатарлы 800V Kia флагмандық электрокроссовері."),

    # --- HYUNDAI (2) ---
    build_model("hyundai", "ioniq-5", "Hyundai Ioniq 5", "BEV", "crossover", "AWD", 325, 5.1, 84.0, "NMC", 800, True, "CCS2", 11, 240, 18, 540, 22.5, 29.5, "both", [
        {"name": "Long Range RWD 84 kWh", "battery_kwh": 84.0, "drive": "RWD", "power_hp": 229, "price_kzt": 22500000},
        {"name": "Long Range AWD 84 kWh", "battery_kwh": 84.0, "drive": "AWD", "power_hp": 325, "price_kzt": 26900000},
    ], highlight_ru="Культовый ретро-футуристичный кроссовер с V2L 3.6 кВт и ультрабыстрой зарядкой 800V.", highlight_kk="V2L 3.6 кВт және 800V ультражылдам қуаттау жүйесі бар танымал кроссовер."),
    build_model("hyundai", "ioniq-6", "Hyundai Ioniq 6", "BEV", "sedan", "AWD", 325, 5.1, 77.4, "NMC", 800, True, "CCS2", 11, 240, 18, 583, 21.8, 28.0, "both", [
        {"name": "Long Range AWD 77.4 kWh", "battery_kwh": 77.4, "drive": "AWD", "power_hp": 325, "price_kzt": 24800000},
    ], highlight_ru="Аэродинамичный стримлайнер (Cx 0.21) с минимальным расходом по трассе.", highlight_kk="Трассада энергияны өте аз тұтынатын аэродинамикалық электроседан."),

    # --- GEELY GALAXY (3) ---
    build_model("geely-galaxy", "e5", "Geely Galaxy E5 (EX5)", "BEV", "crossover", "FWD", 218, 6.9, 60.2, "LFP", 400, True, "GB/T", 11, 100, 20, 530, 9.9, 13.2, "both", [
        {"name": "440 km Pro (49.5 kWh)", "battery_kwh": 49.5, "drive": "FWD", "power_hp": 218, "price_kzt": 9900000},
        {"name": "530 km Max (60.2 kWh)", "battery_kwh": 60.2, "drive": "FWD", "power_hp": 218, "price_kzt": 12400000},
    ], highlight_ru="Свежий глобальный кроссовер Geely (EX5) на новой морозостойкой батарее Short Blade.", highlight_kk="Аязға төзімді жаңа Short Blade батареясындағы Geely EX5 кроссовері."),
    build_model("geely-galaxy", "e8", "Geely Galaxy E8", "BEV", "sedan", "AWD", 646, 3.49, 75.6, "LFP", 800, True, "GB/T", 11, 360, 18, 620, 12.8, 17.5, "china_import", [
        {"name": "550 km RWD (62 kWh)", "battery_kwh": 62.0, "drive": "RWD", "power_hp": 272, "price_kzt": 12800000},
        {"name": "620 km AWD Performance 800V", "battery_kwh": 75.6, "drive": "AWD", "power_hp": 646, "price_kzt": 16900000},
    ], highlight_ru="45-дюймовый 8K-экран во всю ширину панели и 3.49 сек до сотни за цену среднего седана.", highlight_kk="45 дюймдік 8K экран және 3.49 секундта 100 км/сағ үдеу."),
    build_model("geely-galaxy", "starship-7", "Geely Galaxy Starship 7 EM-i", "PHEV", "crossover", "FWD", 218, 7.5, 19.1, "LFP", 400, False, "GB/T", 7, 36, 20, 1420, 9.5, 12.0, "china_import", [
        {"name": "120 km Pilot EM-i", "battery_kwh": 19.1, "drive": "FWD", "power_hp": 218, "price_kzt": 10500000},
    ], ev_range_km=120, highlight_ru="Прямой конкурент BYD Song Plus DM-i с расходом 3.75 л/100 км и ценой от 9.5 млн ₸.", highlight_kk="100 км-ге 3.75 л шығын беретін қолжетімді гибридті кроссовер."),

    # --- CHERY / EXLANTIX / ROX (5) ---
    build_model("chery-exlantix", "es", "Exlantix ES", "BEV", "sedan", "AWD", 480, 3.7, 100.0, "NMC", 800, True, "GB/T", 11, 350, 15, 710, 17.5, 23.5, "both", [
        {"name": "AWD 82 kWh Air Suspension", "battery_kwh": 82.0, "drive": "AWD", "power_hp": 480, "price_kzt": 19500000},
        {"name": "AWD 100 kWh Ultra", "battery_kwh": 100.0, "drive": "AWD", "power_hp": 480, "price_kzt": 22800000},
    ], highlight_ru="Премиальный электроседан Chery с пневмоподвеской IAS и 800-вольтовой архитектурой.", highlight_kk="Пневмоаспалы және 800V архитектуралы Chery премиум электроседаны."),
    build_model("chery-exlantix", "et", "Exlantix ET", "EREV", "crossover", "AWD", 469, 4.8, 41.2, "LFP", 800, True, "GB/T", 11, 120, 18, 1500, 18.5, 25.0, "both", [
        {"name": "ET EREV AWD 41.2 kWh", "battery_kwh": 41.2, "drive": "AWD", "power_hp": 469, "price_kzt": 19800000},
        {"name": "ET BEV AWD 100 kWh", "battery_kwh": 100.0, "drive": "AWD", "power_hp": 561, "price_kzt": 23800000},
    ], ev_range_km=240, highlight_ru="Полноприводный кроссовер с запасом хода 1 500 км и зимним пакетом для РК.", highlight_kk="1 500 км жүріс қоры және қысқы пакеті бар толық жетекті кроссовер."),
    build_model("chery-exlantix", "eq7", "Chery eQ7", "BEV", "crossover", "RWD", 211, 8.0, 67.1, "LFP", 400, True, "GB/T", 7, 90, 30, 512, 10.2, 13.0, "both", [
        {"name": "512 km Pro (67.1 kWh)", "battery_kwh": 67.1, "drive": "RWD", "power_hp": 211, "price_kzt": 11400000},
    ], highlight_ru="Алюминиевый кузов (не ржавеет от реагентов), задний привод и 512 км хода.", highlight_kk="Алюминий шанағы мен 512 км жүріс қоры бар электрокроссовер."),
    build_model("chery-exlantix", "nevo-q05", "Changan Nevo Q05", "PHEV", "crossover", "FWD", 215, 7.3, 19.0, "LFP", 400, False, "GB/T", 7, 36, 30, 1215, 8.4, 10.6, "china_import", [
        {"name": "125 km Max (19.0 kWh)", "battery_kwh": 19.0, "drive": "FWD", "power_hp": 215, "price_kzt": 9200000},
    ], ev_range_km=125, highlight_ru="Один из самых доступных новых гибридных кроссоверов на рынке РК от 8.4 млн ₸.", highlight_kk="Қазақстан нарығындағы ең қолжетімді жаңа гибридті кроссоверлердің бірі."),
    build_model("chery-exlantix", "rox-01", "Rox 01 (Polestones 01)", "EREV", "suv", "AWD", 476, 5.5, 56.0, "NMC", 400, True, "GB/T", 7, 80, 29, 1338, 22.0, 27.5, "china_import", [
        {"name": "7-Seat All-Terrain AWD", "battery_kwh": 56.0, "drive": "AWD", "power_hp": 476, "price_kzt": 22500000},
        {"name": "6-Seat Aviation AWD", "battery_kwh": 56.0, "drive": "AWD", "power_hp": 476, "price_kzt": 25500000},
    ], ev_range_km=282, highlight_ru="Внедорожник от Pininfarina с батареей CATL 56 кВт·ч и встроенной походной кухней.", highlight_kk="Pininfarina дизайны мен 56 кВт·сағ CATL батареясы бар жол талғамайтын гибрид."),
]

# 3. 10 Commercial SEO Hubs (RU + KK)
HUBS = [
    {
        "slug": "do-10-mln",
        "title_ru": "Электромобили и гибриды до 10 млн тенге в Казахстане",
        "title_kk": "Қазақстанда 10 млн теңгеге дейінгі электромобильдер мен гибридтер",
        "h1_ru": "Электромобили до 10 млн ₸ в Казахстане",
        "h1_kk": "10 млн теңгеге дейінгі электромобильдер",
        "desc_ru": "Подборка самых доступных новых электромобилей и гибридов в Казахстане бюджетом до 10 млн тенге: реальный запас хода, батарея и стоимость зарядки.",
        "desc_kk": "Қазақстандағы 10 млн теңгеге дейінгі ең қолжетімді электромобильдер мен гибридтер: нақты жүріс қоры, батарея және қуаттау құны.",
        "filter": {"max_price": 10500000},
        "faq_ru": [
            {"q": "Какой новый электромобиль можно купить в Казахстане до 10 млн ₸?", "a": "В этом бюджете лидируют BYD Seagull (от 6.2 млн ₸), BYD Dolphin (от 8.2 млн ₸), Hongqi E-QM5 (от 9.2 млн ₸), BYD Yuan Plus (от 9.8 млн ₸) и Geely Galaxy E5 (от 9.9 млн ₸)."},
            {"q": "Хватит ли бюджетного электромобиля для зимы в Астане или Алматы?", "a": "Для городских поездок (30–80 км/день) запаса хода 180–260 км зимой хватает с запасом, особенно если есть домашняя розетка или зарядка в паркинге. Для частых трасс лучше смотреть гибриды (Geely Starship 7, Changan Nevo Q05)."},
        ],
        "faq_kk": [
            {"q": "10 млн теңгеге дейін қандай жаңа электромобиль алуға болады?", "a": "Бұл бюджетте BYD Seagull (6.2 млн ₸), BYD Dolphin (8.2 млн ₸), Hongqi E-QM5 (9.2 млн ₸), BYD Yuan Plus және Geely Galaxy E5 көш бастап тұр."},
        ],
    },
    {
        "slug": "do-15-mln",
        "title_ru": "Электромобили до 15 млн тенге в Казахстане — цены и характеристики",
        "title_kk": "Қазақстанда 15 млн теңгеге дейінгі электромобильдер — бағалары",
        "h1_ru": "Электромобили до 15 млн ₸ в Казахстане",
        "h1_kk": "15 млн теңгеге дейінгі электромобильдер",
        "desc_ru": "Самый популярный сегмент электромобилей и гибридов в РК до 15 млн ₸: BYD Song Plus, Deepal S07, Zeekr X, Kia EV5, Geely Galaxy E8.",
        "desc_kk": "Қазақстандағы 15 млн теңгеге дейінгі ең танымал электромобильдер: BYD Song Plus, Deepal S07, Zeekr X, Kia EV5.",
        "filter": {"max_price": 15500000},
        "faq_ru": [
            {"q": "Что лучше выбрать до 15 млн ₸ — чистый электромобиль или гибрид?", "a": "Если есть доступ к домашней зарядке и 90% пробега в городе — BYD Song Plus EV, Zeekr X или Kia EV5 дадут минимальную стоимость 1 км (~6 ₸/км). Если регулярно ездите по межгороду — выбирайте BYD Song Plus DM-i или Deepal S07 EREV."},
        ],
        "faq_kk": [
            {"q": "15 млн теңгеге дейін таза электромобиль ме, әлде гибрид тиімді ме?", "a": "Қала ішінде және үйден қуаттау мүмкіндігі болса BYD Song Plus EV немесе Zeekr X тиімді, ал трассаға жиі шықсаңыз BYD Song Plus DM-i немесе Deepal S07 EREV дұрыс."},
        ],
    },
    {
        "slug": "do-20-mln",
        "title_ru": "Электромобили и гибриды до 20 млн тенге в Казахстане",
        "title_kk": "Қазақстанда 20 млн теңгеге дейінгі электромобильдер",
        "h1_ru": "Электромобили до 20 млн ₸ в Казахстане",
        "h1_kk": "20 млн теңгеге дейінгі электромобильдер",
        "desc_ru": "Средне-премиальный класс EV и EREV в Казахстане до 20 млн тенге: Zeekr 001/007/7X, Li Auto L6, Xiaomi SU7, Tesla Model 3, Voyah Free, BYD Leopard 5.",
        "desc_kk": "20 млн теңгеге дейінгі премиум EV және EREV модельдері: Zeekr 001/007/7X, Li Auto L6, Xiaomi SU7, Tesla Model 3.",
        "filter": {"max_price": 20000000},
        "faq_ru": [
            {"q": "Какие модели с 800-вольтовой зарядкой входят в бюджет до 20 млн ₸?", "a": "Zeekr 001, Zeekr 007, Zeekr 7X, Xiaomi SU7, Lynk & Co Z10, BYD Seal, BYD Han, Exlantix ES и Geely Galaxy E8 — зарядка 20–80% занимает всего 15–20 минут на мощных ЭЗС."},
        ],
        "faq_kk": [
            {"q": "20 млн теңгеге дейін 800V жылдам қуаттауы бар қандай модельдер бар?", "a": "Zeekr 001, Zeekr 007, Zeekr 7X, Xiaomi SU7, Lynk & Co Z10 және BYD Seal модельдері 800V жүйесімен жабдықталған."},
        ],
    },
    {
        "slug": "gibridy",
        "title_ru": "Гибридные автомобили (EREV и PHEV) в Казахстане — каталог и цены",
        "title_kk": "Қазақстандағы гибридті автокөліктер (EREV және PHEV) — бағалары",
        "h1_ru": "Гибриды (EREV и PHEV) в Казахстане",
        "h1_kk": "Қазақстандағы гибридтер (EREV және PHEV)",
        "desc_ru": "Последовательные и подключаемые гибриды с запасом хода 1 000–1 500 км: Li Auto L6/L7/L8/L9, BYD Song Plus DM-i, Leopard 5, Deepal S07, Voyah Free, AITO M7/M9, Rox 01.",
        "desc_kk": "1 000–1 500 км жүріс қоры бар тізбекті және зарядталатын гибридтер: Li Auto, BYD DM-i, Deepal S07, Voyah, AITO, Rox 01.",
        "filter": {"powertrains": ["EREV", "PHEV"]},
        "faq_ru": [
            {"q": "Чем последовательный гибрид (EREV) отличается от PHEV?", "a": "В EREV (Li Auto, Voyah, AITO, Rox 01) бензиновый мотор работает только как генератор и не связан с колёсами — вы всегда едете на электротяге. В PHEV (BYD DM-i, Lynk & Co 08) ДВС может подключаться напрямую к колёсам на высокой трассовой скорости."},
            {"q": "Нужно ли заряжать гибрид от розетки каждый день?", "a": "Нет, но если заряжать дома по ночному тарифу (15–19 ₸/кВт·ч), первые 150–250 км вы проезжаете чисто на электричестве без расхода бензина."},
        ],
        "faq_kk": [
            {"q": "EREV гибридінің PHEV-тен айырмашылығы неде?", "a": "EREV жүйесінде (Li Auto, Voyah, AITO) бензин қозғалтқышы тек генератор ретінде жұмыс істейді, дөңгелектерді тек электр моторы айналдырады."},
        ],
    },
    {
        "slug": "krossovery",
        "title_ru": "Электрические кроссоверы и внедорожники в Казахстане — цены",
        "title_kk": "Қазақстандағы электр кроссоверлер мен жол талғамайтын көліктер",
        "h1_ru": "Электрические кроссоверы и SUV в РК",
        "h1_kk": "Қазақстандағы электр кроссоверлер мен SUV",
        "desc_ru": "Все популярные электрокроссоверы и гибридные SUV в Казахстане: от BYD Yuan Plus и Zeekr 7X до Li Auto L9, BYD Leopard 5 и Kia EV9.",
        "desc_kk": "Қазақстандағы барлық танымал электр кроссоверлер: BYD, Zeekr 7X, Li Auto L9, Tesla Model Y, Kia EV5/EV9.",
        "filter": {"bodies": ["crossover", "suv"]},
        "faq_ru": [
            {"q": "Какие электрокроссоверы лучше всего подходят для плохих дорог и зимы в РК?", "a": "Лучший выбор по клиренсу и полному приводу: Zeekr 7X, Li Auto L7/L9, BYD Leopard 5, Deepal G318, Rox 01 и Exlantix ET."},
        ],
        "faq_kk": [
            {"q": "Қазақстан жолдары мен қысына қай электр кроссоверлер жақсы?", "a": "Жоғары клиренс пен толық жетек бойынша Zeekr 7X, Li Auto L7/L9, BYD Leopard 5, Rox 01 және Exlantix ET үздік."},
        ],
    },
    {
        "slug": "sedany",
        "title_ru": "Электрические седаны и лифтбеки в Казахстане — каталог",
        "title_kk": "Қазақстандағы электр седандар мен лифтбектер — каталог",
        "h1_ru": "Электрические седаны и лифтбеки в РК",
        "h1_kk": "Қазақстандағы электр седандар мен лифтбектер",
        "desc_ru": "Сравнение электроседанов в Казахстане: Zeekr 001, Zeekr 007, Xiaomi SU7, Tesla Model 3 Highland, BYD Seal, BYD Han, Avatr 12, Geely Galaxy E8.",
        "desc_kk": "Қазақстандағы электр седандарды салыстыру: Zeekr 001/007, Xiaomi SU7, Tesla Model 3, BYD Seal/Han, Avatr 12.",
        "filter": {"bodies": ["sedan", "liftback"]},
        "faq_ru": [
            {"q": "Какой электроседан самый быстрый и дальнобойный?", "a": "Xiaomi SU7 Max (2.78 с, 800 км CLTC), Zeekr 001 AWD (3.3 с, 705 км) и Tesla Model 3 Long Range (реально самый низкий расход энергии по трассе)."},
        ],
        "faq_kk": [
            {"q": "Ең жылдам әрі алыс жүретін электр седан қайсысы?", "a": "Xiaomi SU7 Max (2.78 сек, 800 км CLTC), Zeekr 001 AWD және Tesla Model 3 Long Range."},
        ],
    },
    {
        "slug": "zapas-hoda-600",
        "title_ru": "Электромобили с запасом хода 600+ км в Казахстане",
        "title_kk": "Қазақстанда 600+ км жүріс қоры бар электромобильдер",
        "h1_ru": "Электромобили с запасом хода 600+ км",
        "h1_kk": "600+ км жүріс қоры бар электромобильдер",
        "desc_ru": "Дальнобойные электромобили (BEV) с паспортным запасом хода от 600 до 800 км и реальным зимним расчётом для Казахстана.",
        "desc_kk": "600-ден 800 км-ге дейінгі жүріс қоры бар электромобильдер және Қазақстан қысына арналған нақты есеп.",
        "filter": {"powertrains": ["BEV"], "min_range_cltc": 600},
        "faq_ru": [
            {"q": "Сколько реально проезжает электромобиль с паспортом 700 км CLTC зимой в Казахстане?", "a": "Летом по городу и трассе — 540–580 км. Зимой при −20…−25°C с включённой печкой — около 340–400 км в зависимости от наличия теплового насоса и типа батареи (NMC/LFP)."},
        ],
        "faq_kk": [
            {"q": "700 км CLTC паспорты бар электромобиль қыста нақты қанша жүреді?", "a": "Жазда 540–580 км, ал −25°C аязда пешпен бірге шамамен 340–400 км жүреді."},
        ],
    },
    {
        "slug": "polnyy-privod",
        "title_ru": "Полноприводные электромобили и гибриды (AWD) в Казахстане",
        "title_kk": "Қазақстандағы толық жетекті (AWD) электромобильдер мен гибридтер",
        "h1_ru": "Полноприводные электромобили (AWD)",
        "h1_kk": "Толық жетекті электромобильдер (AWD)",
        "desc_ru": "Двухмоторные полноприводные электромобили и гибриды для уверенной езды по гололёду и снегу в Казахстане.",
        "desc_kk": "Қазақстанның қысы мен көктайғағына арналған қос моторлы толық жетекті электромобильдер мен гибридтер.",
        "filter": {"drive": "AWD"},
        "faq_ru": [
            {"q": "Лучше ли электрический полный привод обычного механического зимой?", "a": "Два независимых электромотора на осях реагируют на пробуксовку за миллисекунды — на гололёде и в снежной каше электромобили AWD стартуют и стабилизируются заметно точнее классических муфт."},
        ],
        "faq_kk": [
            {"q": "Электрлі толық жетек қыста кәдімгі толық жетектен жақсы ма?", "a": "Екі тәуелсіз электр моторы көктайғақта миллисекунд ішінде іске қосылып, көлікті өте дәл тұрақтандырады."},
        ],
    },
    {
        "slug": "kitayskie",
        "title_ru": "Китайские электромобили в Казахстане 2026 — каталог и цены",
        "title_kk": "Қазақстандағы қытайлық электромобильдер 2026 — каталог және бағалар",
        "h1_ru": "Китайские электромобили в Казахстане",
        "h1_kk": "Қазақстандағы қытайлық электромобильдер",
        "desc_ru": "Полный каталог китайских EV и гибридов в РК: Zeekr, BYD, Li Auto, Deepal, Avatr, Xiaomi, Voyah, AITO, Lynk & Co, Hongqi, Geely Galaxy.",
        "desc_kk": "Қазақстандағы қытайлық электромобильдердің толық каталогы: Zeekr, BYD, Li Auto, Deepal, Avatr, Xiaomi, Voyah.",
        "filter": {"china_only": True},
        "faq_ru": [
            {"q": "Что нужно проверить перед покупкой китайского электромобиля в РК?", "a": "1) Передача мастер-аккаунта и привязка eSIM/приложения; 2) Русификация и работа навигации; 3) Наличие переходника GB/T ↔ CCS2; 4) Прозрачная таможенная очистка (льготная квота или полная растаможка)."},
        ],
        "faq_kk": [
            {"q": "Қытайлық электромобиль алмас бұрын нені тексеру керек?", "a": "Мастер-аккаунттың берілуін, русификацияны, GB/T ↔ CCS2 адаптерін және кедендік рәсімдеу құжаттарын тексеру маңызды."},
        ],
    },
    {
        "slug": "zimnie-ev",
        "title_ru": "Лучшие электромобили для зимы в Казахстане (−25°C, тепловой насос, AWD)",
        "title_kk": "Қазақстан қысына арналған үздік электромобильдер (−25°C, жылу сорғысы)",
        "h1_ru": "Лучшие электромобили для зимы в РК",
        "h1_kk": "Қазақстан қысына үздік электромобильдер",
        "desc_ru": "Подборка электромобилей с тепловым насосом, батареей NMC, полным приводом AWD и реальным зимним запасом хода от 350 км при −25°C.",
        "desc_kk": "Жылу сорғысы, NMC батареясы, толық жетегі және −25°C аязда 350+ км нақты жүріс қоры бар электромобильдер.",
        "filter": {"winter_ready": True},
        "faq_ru": [
            {"q": "Какая батарея лучше переносит морозы Астаны — NMC или LFP?", "a": "NMC (никель-марганец-кобальт) заметно меньше теряет ёмкость при −20…−30°C и быстрее принимает заряд на холоде. Для морозов без тёплого паркинга также идеально подходят гибриды EREV (Li Auto, Voyah, AITO, Exlantix ET)."},
        ],
        "faq_kk": [
            {"q": "Астана аязына қай батарея төзімдірек — NMC ме, LFP ме?", "a": "NMC батареясы −25°C аязда сыйымдылықты жақсырақ сақтайды және тезірек қуатталады. Жылы паркинг болмаса EREV гибридтері де өте тиімді."},
        ],
    },
]

# 4. 5 Expert KZ EV Guides (RU + KK)
GUIDES = [
    {
        "slug": "rastamozhka-i-kvoty-ev-kz",
        "title_ru": "Растаможка электромобилей в Казахстане 2026: квоты, утильсбор, налог",
        "title_kk": "Қазақстанда электромобильдерді кедендік рәсімдеу 2026: квоталар, салық",
        "summary_ru": "Актуальный разбор правил ввоза EV и гибридов в РК: чем отличается льготный ввоз чистого электромобиля (BEV) от гибрида (EREV/PHEV), какой утильсбор и транспортный налог.",
        "summary_kk": "Қазақстанға EV және гибрид әкелу ережелері: таза электромобиль мен гибридтің кедендік айырмашылығы, кәдеге жарату алымы және көлік салығы.",
        "read_min": 6,
        "sections_ru": [
            {"h": "Главное отличие: чистый BEV vs гибрид EREV/PHEV", "p": "Льготные условия (0% таможенной пошлины по квоте ЕАЭС, освобождение от НДС и нулевой утильсбор/транспортный налог) в Казахстане применяются только к чистым электромобилям (код ТН ВЭД 8703 80 — BEV, без двигателя внутреннего сгорания). Последовательные гибриды (Li Auto, Voyah EREV, BYD DM-i) имеют ДВС и растаможиваются по правилам гибридных/бензиновых авто с уплатой пошлины, НДС 12% и утильсбора по объёму ДВС (обычно 1.5 л)."},
            {"h": "Ограничения по льготной квоте ЕАЭС", "p": "При ввозе физлицом электромобиля по квоте с нулевой пошлиной действуют ограничения на передачу прав пользования и продажу гражданам других стран ЕАЭС в течение 3 лет (внутри РК переоформление возможно согласно актуальным разъяснениям КГД). Всегда проверяйте способ таможенной очистки по декларации перед покупкой машины на вторичном рынке."},
            {"h": "Что обязательно заложить в бюджет «под ключ» из Китая", "p": "Помимо цены в Китае: доставка автовозом/ЖД до Алматы или Хоргоса ($1 500–2 500), брокерские услуги и СВХ, получение СБКТС и ЭПТС, первичная регистрация (ставка для электромобилей кратно ниже), кнопка SOS (ЭВАК), а также русификация и переходник GB/T."},
        ],
        "sections_kk": [
            {"h": "Негізгі айырмашылық: таза BEV және гибрид (EREV/PHEV)", "p": "ЕАЭО квотасы бойынша 0% кедендік баж, ҚҚС-тан босату және нөлдік көлік салығы тек таза электромобильдерге (BEV) қолданылады. Гибридтерде (Li Auto, BYD DM-i) бензин қозғалтқышы болғандықтан, олар әдеттегі тәртіппен рәсімделеді."},
            {"h": "Қытайдан әкелу бюджетіне не кіреді", "p": "Көлік бағасынан бөлек: жеткізу ($1 500–2 500), брокер мен уақытша сақтау қоймасы, СБКТС және ЭПТС, алғашқы тіркеу, ЭВАК батырмасы және русификация."},
        ],
    },
    {
        "slug": "gbt-vs-ccs2-perehodniki",
        "title_ru": "Порты GB/T, CCS2, Type 2 в Казахстане: какие переходники реально нужны",
        "title_kk": "Қазақстандағы GB/T, CCS2, Type 2 порттары: қандай адаптерлер қажет",
        "summary_ru": "Полный гид по зарядным разъёмам в РК: почему у китайских EV два порта GB/T, чем отличаются медленная AC и быстрая DC зарядка и какой переходник не сгорит зимой.",
        "summary_kk": "Қазақстандағы қуаттау қосқыштары бойынша толық нұсқаулық: GB/T және CCS2 айырмашылығы, сапалы адаптер таңдау.",
        "read_min": 5,
        "sections_ru": [
            {"h": "Два стандарта на станциях Казахстана", "p": "На быстрых станциях (ЭЗС) Алматы, Астаны и трасс Казахстана сегодня параллельно работают два стандарта: европейский CCS2 (Tesla EU, Kia, Hyundai, официальные авто) и китайский GB/T DC (Zeekr, BYD, Li Auto, Deepal, Xiaomi). На крупных сетях уже ставят оба пистолета, но на части старых станций и в ТРК есть только CCS2 / Type 2."},
            {"h": "Минимальный набор владельца китайского EV (GB/T)", "p": "1) Переходник Type 2 → GB/T AC (32A, 7–11 кВт) — стоит 25–45 тыс. ₸, нужен для медленных станций в ТРК и отелях. 2) Активный переходник CCS2 → GB/T DC (до 200–250А, со встроенной платой согласования и батарейкой/USB-C) — стоит 220–380 тыс. ₸, нужен тем, кто ездит по трассам и не хочет зависеть от наличия GB/T пистолета. 3) Портативная зарядка 3.5 кВт в обычную розетку 220V с контролем заземления — страховка на даче и в дороге."},
        ],
        "sections_kk": [
            {"h": "Қазақстан станцияларындағы екі стандарт", "p": "Алматы, Астана және трассалардағы станцияларда еуропалық CCS2 және қытайлық GB/T DC стандарттары қатар жұмыс істейді."},
            {"h": "Қытайлық EV иесіне қажет жинақ", "p": "1) Type 2 → GB/T AC адаптері (25–45 мың ₸); 2) Трасса үшін белсенді CCS2 → GB/T DC адаптері (220–380 мың ₸); 3) 220V розеткасына арналған 3.5 кВт портативті қуаттағыш."},
        ],
    },
    {
        "slug": "elektromobil-zimoj-astana",
        "title_ru": "Электромобиль зимой в Астане при −30°C: реальный расход и советы",
        "title_kk": "Астанада −30°C аязда электромобиль жүргізу: нақты шығын және кеңестер",
        "summary_ru": "Честные цифры падения запаса хода в морозы Казахстана, разница между ночёвкой в паркинге и на улице, и 5 правил, которые сохраняют 25% заряда зимой.",
        "summary_kk": "Қазақстан аязында жүріс қорының нақты төмендеуі және қыста 25% қуатты үнемдейтін 5 ереже.",
        "read_min": 5,
        "sections_ru": [
            {"h": "Сколько реально съедает мороз −25°C", "p": "При −20…−30°C электромобиль тратит энергию на три вещи: прогрев самой батареи (до +10…+15°C), обогрев салона (2–5 кВт в час) и повышенное сопротивление качению зимней резины по снегу. Итоговый расход вырастает с летних 16–18 кВт·ч до 26–34 кВт·ч на 100 км. То есть реальный пробег при уличной стоянке составляет 45–55% от паспортного CLTC."},
            {"h": "5 правил экономии заряда в морозы РК", "p": "1) Прогревайте салон и батарею по расписанию, пока машина ещё подключена к розетке в паркинге — вы выедете со 100% заряда и тёплой ВВБ. 2) Используйте подогрев сидений и руля вместо +26°C на климате (экономит до 15–20%). 3) Ставьте на быструю DC-зарядку сразу после поездки, пока батарея тёплая. 4) Не оставляйте LFP-батарею на −30°C с зарядом ниже 20%. 5) Если нет тёплого паркинга и нужны зимние трассы — берите последовательный гибрид (EREV) или EV с батареей NMC + тепловым насосом."},
        ],
        "sections_kk": [
            {"h": "−25°C аяз нақты қанша қуат алады", "p": "Қатты аязда энергия шығыны 100 км-ге 26–34 кВт·сағ-қа дейін өседі, сондықтан нақты жүріс қоры паспорттық CLTC-нің 45–55%-ын құрайды."},
            {"h": "Қыста қуатты үнемдеу ережелері", "p": "Көлікті паркингте тоққа қосулы күйде алдын ала қыздырыңыз, орындық пен руль жылытқышын пайдаланыңыз және DC станциясына батарея жылы кезде (жолдан кейін бірден) қуаттаңыз."},
        ],
    },
    {
        "slug": "zaryadka-v-parkinge-zhk-kz",
        "title_ru": "Как законно поставить зарядку для электромобиля в паркинге ЖК в РК",
        "title_kk": "Қазақстанда ТК паркингіне электромобиль қуаттағышын заңды орнату",
        "summary_ru": "Пошаговый алгоритм установки настенной станции 7–22 кВт на своём машиноместе в Казахстане: согласование с ОСИ/КСК, отдельный счётчик, защита УЗО и бюджет.",
        "summary_kk": "ТК паркингіне 7–22 кВт қуаттау станциясын орнату қадамдары: МИБ-пен келісу, бөлек есептегіш және бюджет.",
        "read_min": 5,
        "sections_ru": [
            {"h": "Почему домашняя зарядка 7 кВт окупается за 2–3 месяца", "p": "Зарядка на публичных быстрых ЭЗС в Алматы и Астане стоит 85–130 ₸/кВт·ч, а на своём паркинге по тарифу физлица — 28–32 ₸/кВт·ч (ночью ещё ниже). На пробеге 2 000 км/мес разница составляет ~25–35 тыс. ₸ каждый месяц, а батарея служит дольше на мягком переменном токе AC."},
            {"h": "Пошаговое согласование в ОСИ / управляющей компании", "p": "1) Запросите в ОСИ/УК технические условия на выделение мощности 7 кВт (1 фаза, 32А) — в большинстве новых ЖК это проще, чем 22 кВт (3 фазы). 2) Подключите отдельный электросчётчик, автомат защиты и УЗО типа A/B. 3) Выберите сертифицированную настенную станцию (Wallbox) с RFID-картой, чтобы к ней не могли подключиться соседи. 4) Итоговый бюджет «под ключ» в Алматы/Астане — обычно 220–450 тыс. ₸ в зависимости от длины кабеля до щитовой."},
        ],
        "sections_kk": [
            {"h": "Паркингтегі 7 кВт қуаттағыш неге тез ақталады", "p": "Қоғамдық станцияларда 1 кВт·сағ 85–130 ₸ тұрады, ал өз паркингіңізде 28–32 ₸ — айына 25–35 мың ₸ үнемделеді."},
            {"h": "МИБ-пен келісу қадамдары", "p": "1) 7 кВт қуатқа техникалық шарт алыңыз; 2) Бөлек есептегіш пен қорғаныс автоматын орнатыңыз; 3) RFID карталы Wallbox таңдаңыз. Толық орнату құны — 220–450 мың ₸."},
        ],
    },
    {
        "slug": "lfp-vs-nmc-batarei",
        "title_ru": "LFP или NMC батарея в электромобиле: что лучше для Казахстана",
        "title_kk": "LFP немесе NMC батареясы: Қазақстан климатына қайсысы тиімді",
        "summary_ru": "Разбираем разницу между литий-железо-фосфатными (BYD Blade, Zeekr Golden) и тройными литиевыми (CATL Qilin NMC) батареями: ресурс, пожаробезопасность и поведение в мороз.",
        "summary_kk": "LFP (BYD Blade) және NMC (CATL Qilin) батареяларының айырмашылығы: ресурс, қауіпсіздік және аяздағы жұмысы.",
        "read_min": 4,
        "sections_ru": [
            {"h": "LFP (литий-железо-фосфат — BYD Blade, Zeekr Golden, Geely Short Blade)", "p": "Плюсы: рекордный ресурс (3 000–5 000 циклов = 500 000+ км), высокая термическая безопасность, можно регулярно заряжать до 100%, ниже стоимость авто. Минусы: чуть выше вес и более сильная просадка запаса хода на морозе −25°C."},
            {"h": "NMC (никель-марганец-кобальт — CATL Qilin 100 kWh, Tesla Long Range)", "p": "Плюсы: максимальная плотность энергии (больше кВт·ч в том же размере), лучше держит мороз и быстрее принимает заряд зимой, выше пиковая мощность. Минусы: для продления ресурса на каждый день рекомендуется заряжать до 80–90% (а до 100% — перед трассой)."},
        ],
        "sections_kk": [
            {"h": "LFP батареясы (BYD Blade, Zeekr Golden)", "p": "Артықшылығы: 3 000+ цикл ресурсі, жоғары өрт қауіпсіздігі, 100%-ға дейін қуаттауға болады. Кемшілігі: қатты аязда жүріс қоры көбірек төмендейді."},
            {"h": "NMC батареясы (CATL Qilin, Tesla Long Range)", "p": "Артықшылығы: жоғары энергия тығыздығы, −25°C аязда жақсы жұмыс істейді. Күнделікті 80–90%-ға дейін қуаттау ұсынылады."},
        ],
    },
]


def main() -> None:
    write_json("cities.json", CITIES)
    write_json("brands.json", BRANDS)
    write_json("models.json", MODELS)
    write_json("hubs.json", HUBS)
    write_json("guides.json", GUIDES)


if __name__ == "__main__":
    main()
