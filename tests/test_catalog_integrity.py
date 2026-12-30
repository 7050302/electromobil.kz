import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


class TestCatalogIntegrity(unittest.TestCase):
    def setUp(self):
        self.cities = json.loads((DATA / "cities.json").read_text(encoding="utf-8"))
        self.brands = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))
        self.models = json.loads((DATA / "models.json").read_text(encoding="utf-8"))
        self.hubs = json.loads((DATA / "hubs.json").read_text(encoding="utf-8"))
        self.guides = json.loads((DATA / "guides.json").read_text(encoding="utf-8"))
        self.stations_data = json.loads((DATA / "stations.json").read_text(encoding="utf-8"))

    def test_stations_cover_all_cities(self):
        centers = self.stations_data.get("centers", {})
        stations = self.stations_data.get("stations", [])
        self.assertGreaterEqual(len(stations), 50)
        for c in self.cities:
            slug = c["slug"]
            self.assertIn(slug, centers, f"Missing map center for city {slug}")
            city_stations = [s for s in stations if s["city"] == slug]
            self.assertGreaterEqual(len(city_stations), 2, f"City {slug} has <2 stations")
        for s in stations:
            self.assertTrue(40.0 <= s["lat"] <= 56.0, f"Bad lat for {s['id']}")
            self.assertTrue(46.0 <= s["lng"] <= 88.0, f"Bad lng for {s['id']}")
            self.assertGreaterEqual(len(s["ports"]), 1)

    def test_counts_and_uniqueness(self):
        self.assertEqual(len(self.cities), 21)
        self.assertGreaterEqual(len(self.brands), 15)
        self.assertGreaterEqual(len(self.models), 50)
        self.assertEqual(len(self.hubs), 10)
        self.assertEqual(len(self.guides), 5)

        self.assertEqual(len({c["slug"] for c in self.cities}), len(self.cities))
        self.assertEqual(len({b["slug"] for b in self.brands}), len(self.brands))
        self.assertEqual(len({m["id"] for m in self.models}), len(self.models))
        self.assertEqual(len({h["slug"] for h in self.hubs}), len(self.hubs))
        self.assertEqual(len({g["slug"] for g in self.guides}), len(self.guides))

    def test_model_fields_and_physics(self):
        brand_slugs = {b["slug"] for b in self.brands}
        for m in self.models:
            self.assertIn(m["brand"], brand_slugs)
            self.assertIn(m["powertrain"], {"BEV", "EREV", "PHEV"})
            self.assertIn(m["charge_port"], {"GB/T", "CCS2"})
            self.assertIn(m["battery_chem"], {"LFP", "NMC"})
            self.assertGreater(m["battery_kwh"], 15)
            self.assertGreater(m["range_summer_km"], m["range_winter_km"])
            self.assertGreaterEqual(m["range_cltc_km"], m["range_summer_km"])
            self.assertGreater(m["price_max_kzt"], m["price_min_kzt"])
            self.assertGreaterEqual(len(m["trims"]), 1)
            self.assertGreaterEqual(len(m["pros_ru"]), 1)
            self.assertGreaterEqual(len(m["pros_kk"]), 1)

    def test_kazakh_city_locatives(self):
        by_slug = {c["slug"]: c for c in self.cities}
        self.assertEqual(by_slug["astana"]["in_kk"], "Астанада")
        self.assertEqual(by_slug["almaty"]["in_kk"], "Алматыда")
        for c in self.cities:
            self.assertTrue(c["in_kk"].strip())
            self.assertTrue(c["in_ru"].strip())
            self.assertGreater(c["kwh_day"], c["kwh_night"])

    def test_hubs_match_models(self):
        brand_map = {b["slug"]: b for b in self.brands}
        for hub in self.hubs:
            f = hub["filter"]
            matched = []
            for m in self.models:
                if "max_price" in f and m["price_min_kzt"] > f["max_price"]:
                    continue
                if "powertrains" in f and m["powertrain"] not in f["powertrains"]:
                    continue
                if "bodies" in f and m["body"] not in f["bodies"]:
                    continue
                if "min_range_cltc" in f and m["range_cltc_km"] < f["min_range_cltc"]:
                    continue
                if "drive" in f and m["drive"] != f["drive"]:
                    continue
                if f.get("china_only") and "Китай" not in brand_map[m["brand"]]["country_ru"]:
                    continue
                if f.get("winter_ready"):
                    if m["powertrain"] == "BEV" and (not m["heat_pump"] or m["range_winter_km"] < 330):
                        continue
                    if m["powertrain"] != "BEV" and m["drive"] != "AWD":
                        continue
                matched.append(m)
            self.assertGreaterEqual(len(matched), 5, f"Hub {hub['slug']} matched too few models: {len(matched)}")

    def test_no_avtosalony_affiliation_leaks(self):
        for p in list((ROOT / "src").rglob("*.php")) + list((ROOT / "public").rglob("*.css")) + list((ROOT / "public").rglob("*.js")):
            txt = p.read_text(encoding="utf-8")
            self.assertNotIn("avtosalony", txt.lower(), f"Affiliation leak in {p}")
            self.assertNotIn("rl_cnt_bg", txt, f"Legacy class leak in {p}")

    def test_zero_shared_images_with_avtosalony(self):
        ev_img_dir = ROOT / "public" / "images"
        avto_img_dir = ROOT.parent / "avtosalony.kz" / "public" / "images" / "cars"
        if not ev_img_dir.exists() or not avto_img_dir.exists():
            return
        ev_files = [p for p in ev_img_dir.rglob("*") if p.is_file() and p.suffix.lower() in {".webp", ".jpg", ".jpeg", ".png"}]
        if not ev_files:
            return
        avto_hashes = set()
        for p in avto_img_dir.rglob("*"):
            if p.is_file() and p.suffix.lower() in {".webp", ".jpg", ".jpeg", ".png"}:
                avto_hashes.add(hashlib.sha256(p.read_bytes()).hexdigest())
        for p in ev_files:
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            self.assertNotIn(h, avto_hashes, f"Image {p} duplicates an image from avtosalony.kz!")

    def test_php_files_basic_syntax_balance(self):
        for p in list((ROOT / "src").rglob("*.php")) + [ROOT / "public/index.php"]:
            txt = p.read_text(encoding="utf-8")
            self.assertTrue(txt.lstrip().startswith("<?php"), f"Missing <?php in {p}")
            # Balanced braces in pure PHP classes (non-template files)
            if "views" not in p.parts:
                opens = txt.count("{")
                closes = txt.count("}")
                self.assertEqual(opens, closes, f"Unbalanced braces in {p}: {opens} vs {closes}")
            # Ensure no short echo tag syntax errors
            self.assertNotRegex(txt, r"<\?(?!php|=|xml)")


if __name__ == "__main__":
    unittest.main()
