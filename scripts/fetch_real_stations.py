#!/usr/bin/env python3
"""
Fetch 100% real EV charging stations in Kazakhstan from OpenStreetMap Overpass API
(no API key required) and write them into data/stations.json.

Usage (run under user timur with internet access):
  python3 scripts/fetch_real_stations.py
"""
import datetime as dt
import json
import math
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIONS_PATH = ROOT / "data" / "stations.json"

OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://lz4.overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]

QUERY = """
[out:json][timeout:60];
area["ISO3166-1"="KZ"]->.kz;
(
  node["amenity"="charging_station"](area.kz);
  way["amenity"="charging_station"](area.kz);
);
out center tags;
""".strip()

UA = "ElectromobilKZMediaBot/1.1 (https://electromobil.kz; info@electromobil.kz)"


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def fetch_overpass() -> dict:
    body = urllib.parse.urlencode({"data": QUERY}).encode("utf-8")
    last_err = None
    for ep in OVERPASS_ENDPOINTS:
        try:
            print(f"Querying {ep} ...")
            req = urllib.request.Request(ep, data=body, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=75) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            print(f"  failed ({ep}): {e}")
            last_err = e
    raise RuntimeError(f"All Overpass endpoints failed: {last_err}")


def parse_ports(tags: dict) -> list:
    ports = []
    keys = " ".join(k.lower() for k in tags.keys())
    if "socket:gb_t_dc" in keys or "socket:gbt_dc" in keys or ("gb_t" in keys and "dc" in keys):
        ports.append("GB/T DC")
    elif "gb_t" in keys or "gbt" in keys:
        ports.append("GB/T")
    if "type2_combo" in keys or "ccs" in keys:
        ports.append("CCS2")
    if re.search(r"socket:type2(?::|$|\s)", keys):
        ports.append("Type 2")
    if "chademo" in keys:
        ports.append("CHAdeMO")
    if "tesla" in keys:
        ports.append("Tesla")
    return ports


def parse_power_kw(tags: dict) -> int:
    best = 0
    for k, v in tags.items():
        kl = k.lower()
        if "output" in kl or kl in ("power", "maxpower"):
            for m in re.findall(r"(\d+(?:[.,]\d+)?)\s*(?:kw|квт)?", str(v).lower()):
                val = float(m.replace(",", "."))
                if 3 <= val <= 600 and val > best:
                    best = int(round(val))
    return best


def main() -> None:
    existing = json.loads(STATIONS_PATH.read_text(encoding="utf-8"))
    centers = existing["centers"]

    raw = fetch_overpass()
    elements = raw.get("elements") or []
    print(f"OSM raw elements: {len(elements)}")

    stations = []
    seen_coords = []

    for el in elements:
        lat = el.get("lat") if "lat" in el else (el.get("center") or {}).get("lat")
        lng = el.get("lon") if "lon" in el else (el.get("center") or {}).get("lon")
        if lat is None or lng is None:
            continue
        lat, lng = round(float(lat), 5), round(float(lng), 5)

        # Deduplicate points within ~40 meters
        if any(haversine_km(lat, lng, slat, slng) < 0.04 for slat, slng in seen_coords):
            continue
        seen_coords.append((lat, lng))

        tags = el.get("tags") or {}
        operator = (tags.get("operator") or tags.get("brand") or tags.get("network") or "").strip()
        name = (tags.get("name:ru") or tags.get("name") or "").strip()
        if not name:
            name = f"ЭЗС {operator}" if operator else "Зарядная станция (OSM)"

        street = (tags.get("addr:street") or "").strip()
        house = (tags.get("addr:housenumber") or "").strip()
        addr = (tags.get("addr:full") or "").strip()
        if not addr and street:
            addr = f"{street}, {house}" if house else street
        if not addr:
            addr = (tags.get("addr:city") or tags.get("description") or "").strip()

        # Assign nearest KZ city within 60 km, otherwise highway
        nearest_slug = "highway"
        nearest_dist = 999999.0
        for slug, c in centers.items():
            d = haversine_km(lat, lng, c["lat"], c["lng"])
            if d < nearest_dist:
                nearest_dist = d
                nearest_slug = slug
        city_slug = nearest_slug if nearest_dist <= 60.0 else "highway"

        ports = parse_ports(tags)
        power_kw = parse_power_kw(tags)
        access = (tags.get("opening_hours") or tags.get("access") or "").strip()

        stations.append({
            "id": f"osm-{el.get('type', 'n')[0]}{el.get('id')}",
            "city": city_slug,
            "name": name,
            "address": addr,
            "lat": lat,
            "lng": lng,
            "power_kw": power_kw,
            "ports": ports,
            "network": operator or "OpenStreetMap",
            "tariff_kzt": 0,
            "access": access,
            "source": "OpenStreetMap",
        })

    if len(stations) < 10:
        print(f"WARNING: Too few stations returned ({len(stations)}), keeping existing data/stations.json")
        sys.exit(1)

    stations.sort(key=lambda s: (s["city"], -s["power_kw"], s["name"]))
    payload = {
        "source": "OpenStreetMap (Overpass API)",
        "updated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "centers": centers,
        "stations": stations,
    }
    STATIONS_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    by_city = {}
    for s in stations:
        by_city[s["city"]] = by_city.get(s["city"], 0) + 1
    top = sorted(by_city.items(), key=lambda x: -x[1])[:12]
    print(f"Saved {len(stations)} REAL OSM stations to data/stations.json")
    print("Top cities:", ", ".join(f"{k}={v}" for k, v in top))


if __name__ == "__main__":
    main()
