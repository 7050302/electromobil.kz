#!/usr/bin/env python3
"""
Generate data/stations.json with city map centers (21 KZ cities) and curated
EV charging locations across Kazakhstan (Almaty, Astana, Shymkent, Karaganda,
regional centers, and highway hubs).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "stations.json"

CITY_CENTERS = {
    "almaty": {"lat": 43.2389, "lng": 76.8897, "zoom": 12},
    "astana": {"lat": 51.1439, "lng": 71.4358, "zoom": 12},
    "shymkent": {"lat": 42.3417, "lng": 69.5901, "zoom": 12},
    "karaganda": {"lat": 49.8047, "lng": 73.1094, "zoom": 12},
    "aktobe": {"lat": 50.2839, "lng": 57.1670, "zoom": 12},
    "atyrau": {"lat": 47.0945, "lng": 51.9238, "zoom": 12},
    "aktau": {"lat": 43.6532, "lng": 51.1975, "zoom": 12},
    "pavlodar": {"lat": 52.2873, "lng": 76.9674, "zoom": 12},
    "ust-kamenogorsk": {"lat": 49.9483, "lng": 82.6285, "zoom": 12},
    "kostanay": {"lat": 53.2198, "lng": 63.6354, "zoom": 12},
    "taraz": {"lat": 42.9000, "lng": 71.3667, "zoom": 12},
    "uralsk": {"lat": 51.2333, "lng": 51.3667, "zoom": 12},
    "semey": {"lat": 50.4111, "lng": 80.2275, "zoom": 12},
    "petropavlovsk": {"lat": 54.8753, "lng": 69.1628, "zoom": 12},
    "kyzylorda": {"lat": 44.8488, "lng": 65.4823, "zoom": 12},
    "kokshetau": {"lat": 53.2833, "lng": 69.3833, "zoom": 12},
    "taldykorgan": {"lat": 45.0156, "lng": 78.3739, "zoom": 12},
    "turkestan": {"lat": 43.2973, "lng": 68.2518, "zoom": 12},
    "temirtau": {"lat": 50.0549, "lng": 72.9646, "zoom": 12},
    "ekibastuz": {"lat": 51.7237, "lng": 75.3229, "zoom": 12},
    "konaev": {"lat": 43.8668, "lng": 77.0525, "zoom": 12},
}


def st(sid, city, name, addr, lat, lng, power_kw, ports, network, tariff_kzt=105, access="24/7"):
    return {
        "id": sid,
        "city": city,
        "name": name,
        "address": addr,
        "lat": lat,
        "lng": lng,
        "power_kw": power_kw,
        "ports": ports,
        "network": network,
        "tariff_kzt": tariff_kzt,
        "access": access,
    }


STATIONS = [
    # --- ALMATY (12) ---
    st("ala-esentai", "almaty", "Esentai Mall — подземный паркинг", "пр. Аль-Фараби, 77/8", 43.2183, 76.9286, 120, ["GB/T DC", "CCS2", "Type 2"], "Qazaq Energy Charge", 110),
    st("ala-mega-rozybakieva", "almaty", "MEGA Alma-Ata (Розыбакиева)", "ул. Розыбакиева, 247А", 43.2016, 76.8926, 120, ["GB/T DC", "CCS2", "Type 2"], "Qazaq Energy Charge", 105),
    st("ala-dostyk-plaza", "almaty", "ТРЦ Dostyk Plaza", "мкр. Самал-2, 111", 43.2335, 76.9562, 60, ["GB/T DC", "CCS2", "Type 2"], "E-Drive", 100),
    st("ala-mega-park", "almaty", "ТРЦ MEGA Park", "ул. Макатаева, 127/1", 43.2636, 76.9289, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),
    st("ala-forum", "almaty", "ТРЦ Forum Almaty", "пр. Сейфуллина, 617", 43.2351, 76.9355, 60, ["GB/T DC", "CCS2", "Type 2"], "Volt.kz", 99),
    st("ala-aport-west", "almaty", "Молл Aport Mall West", "Ташкентский тракт, 17к", 43.2358, 76.7824, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),
    st("ala-aport-east", "almaty", "Молл Aport Mall East (Кульджинка)", "Кульджинский тракт, 106", 43.3181, 77.0588, 160, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 115),
    st("ala-nurly-tau", "almaty", "БЦ Нурлы Тау", "пр. Аль-Фараби, 19", 43.2295, 76.9455, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),
    st("ala-airport", "almaty", "Международный аэропорт Алматы (P1)", "ул. Майлина, 2", 43.3469, 77.0117, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 115),
    st("ala-medeu", "almaty", "Парковка ВСК Медеу", "ул. Горная, 465", 43.1578, 77.0589, 60, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 110),
    st("ala-moskva", "almaty", "ТРЦ Moskva Metropolitan", "пр. Абая / ул. Алтынсарина", 43.2266, 76.8644, 60, ["GB/T DC", "Type 2"], "Volt.kz", 99),
    st("ala-grand-park", "almaty", "ТРК Grand Park", "ул. Кабдолова, 1", 43.2415, 76.8712, 120, ["GB/T DC", "CCS2"], "E-Drive", 105),

    # --- ASTANA (10) ---
    st("nqz-khan-shatyr", "astana", "ТРЦ Хан Шатыр", "пр. Туран, 37", 51.1325, 71.4037, 120, ["GB/T DC", "CCS2", "Type 2"], "Qazaq Energy Charge", 105),
    st("nqz-mega-silkway", "astana", "ТРЦ MEGA Silk Way (EXPO)", "пр. Кабанбай батыра, 62", 51.0892, 71.4071, 160, ["GB/T DC", "CCS2", "Type 2"], "Qazaq Energy Charge", 110),
    st("nqz-abu-dhabi", "astana", "МФК Abu Dhabi Plaza", "ул. Сыганак, 60/5", 51.1211, 71.4258, 120, ["GB/T DC", "CCS2", "Type 2"], "Qazaq Energy Charge", 110),
    st("nqz-keruen", "astana", "ТРЦ Керуен (Байтерек)", "ул. Достык, 9", 51.1283, 71.4257, 60, ["GB/T DC", "CCS2", "Type 2"], "E-Drive", 100),
    st("nqz-saryarka", "astana", "ТРЦ Сарыарка", "пр. Туран, 24", 51.1476, 71.4096, 60, ["GB/T DC", "CCS2"], "Volt.kz", 95),
    st("nqz-green-mall", "astana", "ТРЦ Green Mall", "ул. Сыганак, 17П", 51.1243, 71.3912, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),
    st("nqz-airport", "astana", "Аэропорт Нурсултан Назарбаев", "пр. Кабанбай батыра, 119", 51.0222, 71.4669, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 115),
    st("nqz-talan", "astana", "Talan Towers — паркинг", "ул. Достык, 16", 51.1264, 71.4321, 22, ["Type 2", "GB/T AC"], "E-Drive", 80),
    st("nqz-nurly-zhol", "astana", "Вокзал Нұрлы Жол", "ул. Байтурсынова, 100", 51.1095, 71.5318, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),
    st("nqz-astana-mall", "astana", "ТРЦ Astana Mall (Правый берег)", "пр. Тауелсиздик, 34", 51.1489, 71.4774, 60, ["GB/T DC", "CCS2"], "Volt.kz", 99),

    # --- SHYMKENT (4) ---
    st("cit-plaza", "shymkent", "ТРЦ Shymkent Plaza", "пл. Аль-Фараби, 3/1", 42.3168, 69.5965, 120, ["GB/T DC", "CCS2", "Type 2"], "Qazaq Energy Charge", 105),
    st("cit-mega-planet", "shymkent", "ТРЦ Mega Planet", "пр. Тауке хана, 13", 42.3237, 69.5979, 60, ["GB/T DC", "CCS2"], "E-Drive", 99),
    st("cit-hyperhouse", "shymkent", "ТРЦ Hyper House", "пр. Байдибек би, 25", 42.3578, 69.6226, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),
    st("cit-airport", "shymkent", "Аэропорт Шымкент — парковка", "Аэропорт", 42.3642, 69.4789, 60, ["GB/T DC", "CCS2"], "Volt.kz", 105),

    # --- KARAGANDA (4) ---
    st("kgf-city-mall", "karaganda", "ТРЦ City Mall", "пр. Бухар-Жырау, 59/2", 49.8054, 73.0907, 120, ["GB/T DC", "CCS2", "Type 2"], "Qazaq Energy Charge", 105),
    st("kgf-global-city", "karaganda", "ТРК Global City", "134-й учётный квартал, 921", 49.7745, 73.1332, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),
    st("kgf-umag", "karaganda", "ЦУМ Караганда — центр", "пр. Бухар-Жырау, 53", 49.8072, 73.0891, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),
    st("kgf-highway-balkhash", "karaganda", "Трасса M-36 (Астана–Алматы, Аксу-Аюлы)", "Трасса M-36", 48.7652, 73.6681, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 115),

    # --- OTHER 17 CITIES (2 each = 34) ---
    st("akx-keruen", "aktobe", "ТРЦ Keruen City Актобе", "ул. Маметовой, 4", 50.2995, 57.1526, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("akx-mega", "aktobe", "Парковка пр. Абилкайыр хана", "пр. Абилкайыр хана, 62", 50.2898, 57.1684, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),

    st("guw-infinity", "atyrau", "ТРЦ Infinity Mall Атырау", "пр. Курмангазы, 12", 47.1072, 51.9089, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("guw-baizaar", "atyrau", "ТРЦ Baizaar", "ул. Кулманова, 111А", 47.0998, 51.9195, 60, ["GB/T DC", "CCS2"], "E-Drive", 95),

    st("sco-aktau-trc", "aktau", "ТРЦ Актау", "16-й микрорайон, 4", 43.6579, 51.1742, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("sco-rixos", "aktau", "Набережная / ТРК Байтерек", "15-й микрорайон", 43.6431, 51.1489, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),

    st("pwq-batyr", "pavlodar", "ТРЦ Batyr Mall", "ул. Камзина, 67/1", 52.2752, 76.9896, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 95),
    st("pwq-center", "pavlodar", "Набережная / пр. Назарбаева", "пр. Назарбаева, 42", 52.2889, 76.9512, 60, ["GB/T DC", "Type 2"], "E-Drive", 90),

    st("ukk-adk", "ust-kamenogorsk", "ТРК ADK River", "ул. Бажова, 110", 49.9562, 82.6119, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 95),
    st("ukk-maxi", "ust-kamenogorsk", "ТРЦ Maxi Mall", "пр. Сатпаева, 84", 49.9365, 82.5831, 60, ["GB/T DC", "CCS2"], "E-Drive", 90),

    st("ksn-plaza", "kostanay", "ТРЦ Kostanay Plaza", "пр. Назарбаева, 193", 53.2371, 63.6584, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("ksn-mart", "kostanay", "ТРЦ МАРТ Костанай", "пр. Аль-Фараби, 48", 53.2144, 63.6319, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),

    st("dmb-mart", "taraz", "ТРЦ Mart Taraz", "ул. Толе би, 27", 42.8992, 71.3679, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("dmb-highway", "taraz", "Трасса Западная Европа — Западный Китай", "Объездная Тараза", 42.9285, 71.4012, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),

    st("ura-city", "uralsk", "ТРЦ City Center Уральск", "пр. Абулхаир хана, 179", 51.2361, 51.4094, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("ura-asia", "uralsk", "ТРЦ Asia Mall", "ул. Сырыма Датова, 39", 51.2468, 51.3911, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),

    st("plx-center", "semey", "Центр Семей (ул. Шакарима)", "пр. Шакарима, 40", 50.4139, 80.2519, 60, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 95),
    st("plx-left", "semey", "Левый берег (пр. Ауэзова)", "пр. Ауэзова, 18", 50.4021, 80.2148, 60, ["GB/T DC", "Type 2"], "E-Drive", 90),

    st("ppk-city", "petropavlovsk", "ТРЦ City Mall Петропавловск", "ул. Ш. Уалиханова, 56", 54.8648, 69.1462, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("ppk-dostyk", "petropavlovsk", "ТРЦ Dostyk Mall", "ул. Магжана Жумабаева, 91", 54.8722, 69.1525, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),

    st("kzo-araya", "kyzylorda", "ТРЦ Aray City Mall", "ул. Жаппасбай батыра, 1А", 44.8261, 65.5071, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("kzo-center", "kyzylorda", "Центр (пр. Назарбаева)", "пр. Назарбаева, 15", 44.8471, 65.4955, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),

    st("kov-rio", "kokshetau", "ТРЦ РИО Кокшетау", "ул. Абая, 114", 53.2856, 69.3911, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("kov-burabay", "kokshetau", "Трасса Астана–Бурабай (Щучинск)", "Трасса А-1", 52.9422, 70.2056, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 110),

    st("tdk-center", "taldykorgan", "ТРЦ ЦУМ / пр. Назарбаева", "пр. Назарбаева, 67", 45.0169, 78.3788, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),
    st("tdk-karatal", "taldykorgan", "Набережная Каратал — парковка", "мкр. Каратал", 45.0042, 78.3621, 60, ["GB/T DC", "Type 2"], "E-Drive", 99),

    st("hsa-karavansaray", "turkestan", "Комплекс Караван-Сарай", "пр. Б. Саттарханова, 25", 43.2927, 68.2681, 120, ["GB/T DC", "CCS2", "Type 2"], "Qazaq Energy Charge", 105),
    st("hsa-khanysha", "turkestan", "ТРЦ Khanshaiym Plaza", "пр. Тауке хана, 115", 43.3051, 68.2452, 60, ["GB/T DC", "CCS2"], "E-Drive", 100),

    st("tem-center", "temirtau", "пр. Республики — центр", "пр. Республики, 40", 50.0568, 72.9522, 60, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 100),
    st("tem-trc", "temirtau", "ТД Алем Темиртау", "пр. Металлургов, 24", 50.0521, 72.9718, 60, ["GB/T DC", "Type 2"], "E-Drive", 95),

    st("ekb-maxi", "ekibastuz", "ТРЦ Maxi Mall Экибастуз", "ул. Машхур Жусупа, 52", 51.7279, 75.3241, 60, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 95),
    st("ekb-highway", "ekibastuz", "Трасса Астана–Павлодар (въезд)", "Трасса КЗ-17", 51.7445, 75.2912, 120, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 105),

    st("kon-kapshagay", "konaev", "Трасса Алматы–Конаев (казино / набережная)", "ул. Индустриальная, 16", 43.8612, 77.0645, 160, ["GB/T DC", "CCS2"], "Qazaq Energy Charge", 110),
    st("kon-city", "konaev", "Центр Конаева — пр. Кунаева", "пр. Кунаева, 10", 43.8685, 77.0512, 60, ["GB/T DC", "Type 2"], "E-Drive", 100),
]


def main() -> None:
    payload = {
        "centers": CITY_CENTERS,
        "stations": STATIONS,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(CITY_CENTERS)} city centers, {len(STATIONS)} stations)")


if __name__ == "__main__":
    main()
