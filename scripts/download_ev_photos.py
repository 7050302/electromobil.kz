#!/usr/bin/env python3
"""
Download unique, watermark-free 16:9 WebP photos for all 52 EV/PHEV models
in data/models.json from Wikimedia Commons API (CC-licensed automotive photos).

Usage (run under user timur with internet access):
  python3 scripts/download_ev_photos.py
  python3 scripts/download_ev_photos.py --only xiaomi-su7
  python3 scripts/download_ev_photos.py --force
"""
import argparse
import io
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    print("ERROR: Pillow is required. Install with: pip3 install pillow", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent
MODELS_PATH = ROOT / "data" / "models.json"
OUT_ROOT = ROOT / "public" / "images" / "models"

UA = "ElectromobilKZMediaBot/1.0 (https://electromobil.kz; info@electromobil.kz)"
COMMONS_API = "https://commons.wikimedia.org/w/api.php"

# Tailored Wikimedia Commons search queries (ordered best-first) for all 52 models
SEARCH_QUERIES = {
    "zeekr-001": ["Zeekr 001 front", "Zeekr 001 2024", "Zeekr 001"],
    "zeekr-007": ["Zeekr 007 front", "Zeekr 007"],
    "zeekr-x": ["Zeekr X front", "Zeekr X"],
    "zeekr-7x": ["Zeekr 7X front", "Zeekr 7X"],
    "zeekr-009": ["Zeekr 009 front", "Zeekr 009"],
    "byd-song-plus-ev": ["BYD Song Plus EV Champion", "BYD Seal U front", "BYD Song Plus EV"],
    "byd-song-plus-dmi": ["BYD Song Plus DM-i 2024", "BYD Song Plus DM-i", "BYD Seal U DM-i"],
    "byd-yuan-plus": ["BYD Atto 3 front", "BYD Yuan Plus front", "BYD Atto 3"],
    "byd-seal": ["BYD Seal front", "BYD Seal 2024", "BYD Seal"],
    "byd-han-ev": ["BYD Han EV front", "BYD Han EV"],
    "byd-seagull": ["BYD Seagull front", "BYD Dolphin Mini", "BYD Seagull"],
    "byd-dolphin": ["BYD Dolphin front", "BYD Dolphin"],
    "byd-leopard-5": ["Fangchengbao Bao 5", "BYD Leopard 5", "Fang Cheng Bao 5"],
    "li-auto-l6": ["Li L6 front", "Li Auto L6", "Lixiang L6"],
    "li-auto-l7": ["Li L7 front", "Li Auto L7"],
    "li-auto-l8": ["Li L8 front", "Li Auto L8"],
    "li-auto-l9": ["Li L9 front", "Li Auto L9"],
    "li-auto-mega": ["Li Mega front", "Li Auto Mega"],
    "deepal-s07": ["Deepal S07", "Deepal S7 front", "Shenlan S7"],
    "deepal-l07": ["Deepal L07", "Deepal SL03 front", "Shenlan SL03"],
    "deepal-g318": ["Deepal G318"],
    "avatr-11": ["Avatr 11 front", "Avatr 11"],
    "avatr-12": ["Avatr 12 front", "Avatr 12"],
    "avatr-07": ["Avatr 07 front", "Avatr 07"],
    "xiaomi-su7": ["Xiaomi SU7 front", "Xiaomi SU7"],
    "xiaomi-yu7": ["Xiaomi YU7", "Xiaomi SU7 Max"],
    "voyah-free": ["Voyah Free front", "Voyah Free 2024", "Voyah Free"],
    "voyah-dream": ["Voyah Dreamer front", "Voyah Dream front", "Voyah Dreamer"],
    "voyah-passion": ["Voyah Passion front", "Voyah Zhuiguang"],
    "aito-m5": ["AITO M5 front", "Seres 5 front", "AITO M5"],
    "aito-m7": ["AITO M7 front", "AITO M7 2024", "AITO M7"],
    "aito-m9": ["AITO M9 front", "AITO M9"],
    "tesla-model-3": ["Tesla Model 3 Highland", "2024 Tesla Model 3 front", "Tesla Model 3 front"],
    "tesla-model-y": ["Tesla Model Y Juniper", "2025 Tesla Model Y", "Tesla Model Y front"],
    "tesla-model-x": ["Tesla Model X Plaid", "Tesla Model X front"],
    "lynk-co-08": ["Lynk & Co 08 front", "Lynk & Co 08"],
    "lynk-co-z10": ["Lynk & Co Z10 front", "Lynk & Co Z10"],
    "hongqi-e-hs9": ["Hongqi E-HS9 front", "Hongqi E-HS9"],
    "hongqi-e-qm5": ["Hongqi E-QM5 front", "Hongqi E-QM5"],
    "kia-ev5": ["Kia EV5 front", "Kia EV5"],
    "kia-ev6": ["Kia EV6 front", "Kia EV6 2024", "Kia EV6"],
    "kia-ev9": ["Kia EV9 front", "Kia EV9"],
    "hyundai-ioniq-5": ["Hyundai Ioniq 5 front", "Hyundai Ioniq 5 2024", "Hyundai Ioniq 5"],
    "hyundai-ioniq-6": ["Hyundai Ioniq 6 front", "Hyundai Ioniq 6"],
    "geely-galaxy-e5": ["Geely Galaxy E5", "Geely EX5"],
    "geely-galaxy-e8": ["Geely Galaxy E8 front", "Geely Galaxy E8"],
    "geely-galaxy-starship-7": ["Geely Galaxy Starship 7", "Geely Galaxy L7"],
    "chery-exlantix-es": ["Exeed Sterra ES", "Exlantix ES"],
    "chery-exlantix-et": ["Exeed Sterra ET", "Exlantix ET"],
    "chery-exlantix-eq7": ["Chery eQ7", "Chery Shuxiangjia"],
    "chery-exlantix-nevo-q05": ["Changan Qiyuan Q05", "Changan Nevo Q05"],
    "chery-exlantix-rox-01": ["Polestones 01", "Jishi 01", "Rox 01"],
}

BAD_KEYWORDS = (
    "interior", "dashboard", "cockpit", "cabin", "seat", "steering",
    "logo", "emblem", "badge", "wheel", "rim", "tire", "trunk", "boot",
    "rear", "back", "tail", "charge", "charging", "port", "engine", "motor",
    "chassis", "cutaway", "sketch", "drawing", "diagram", "svg", "gif",
    "detail", "headlight", "taillight", "mirror", "door", "screen",
)
GOOD_KEYWORDS = ("front", "3/4", "2024", "2025", "2026", "auto shanghai", "auto china", "iaa", "beijing")


def http_get(url: str, timeout: int = 20, retries: int = 3) -> bytes:
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as e:
            last_err = e
            wait = 2.0 * (attempt + 1)
            time.sleep(wait)
    raise last_err


def search_commons(query: str, limit: int = 12) -> list:
    params = urllib.parse.urlencode({
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrnamespace": "6",  # File:
        "gsrsearch": f"{query} filetype:bitmap",
        "gsrlimit": str(limit),
        "prop": "imageinfo",
        "iiprop": "url|size|mime",
        "iiurlwidth": "1400",
    })
    raw = http_get(f"{COMMONS_API}?{params}")
    data = json.loads(raw.decode("utf-8"))
    pages = (data.get("query") or {}).get("pages") or {}
    results = []
    for p in pages.values():
        title = p.get("title", "")
        ii = (p.get("imageinfo") or [None])[0]
        if not ii:
            continue
        mime = (ii.get("mime") or "").lower()
        if mime not in ("image/jpeg", "image/png", "image/webp"):
            continue
        w = int(ii.get("width") or 0)
        h = int(ii.get("height") or 0)
        if w < 800 or h < 450:
            continue
        ratio = w / max(h, 1)
        if ratio < 1.15 or ratio > 2.35:
            continue
        dl_url = ii.get("thumburl") or ii.get("url")
        if not dl_url:
            continue
        results.append({
            "title": title,
            "url": dl_url,
            "orig_url": ii.get("url", ""),
            "width": w,
            "height": h,
            "ratio": ratio,
        })
    return results


def score_candidate(cand: dict, model_tokens: list) -> int:
    tl = cand["title"].lower()
    score = 0
    for bad in BAD_KEYWORDS:
        if re.search(r"(?:^|[^a-z])" + re.escape(bad) + r"(?:$|[^a-z])", tl):
            score -= 60
    for good in GOOD_KEYWORDS:
        if good in tl:
            score += 18
    for tok in model_tokens:
        if len(tok) >= 2 and tok in tl:
            score += 20
    # Prefer aspect ratios close to 16:9 (1.78) or 3:2 (1.5)
    score -= int(abs(cand["ratio"] - 1.6) * 20)
    if cand["width"] >= 1600:
        score += 10
    return score


def process_and_save_webp(img_bytes: bytes, out_path: Path) -> tuple:
    im = Image.open(io.BytesIO(img_bytes))
    im = ImageOps.exif_transpose(im).convert("RGB")
    target_w, target_h = 1200, 675
    fitted = ImageOps.fit(im, (target_w, target_h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.55))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fitted.save(out_path, format="WEBP", quality=84, method=5)
    return out_path.stat().st_size, fitted.size


def main() -> None:
    parser = argparse.ArgumentParser(description="Download 16:9 WebP photos for electromobil.kz from Wikimedia Commons")
    parser.add_argument("--force", action="store_true", help="Re-download existing photos")
    parser.add_argument("--only", type=str, default="", help="Download only matching model id (e.g. xiaomi-su7)")
    parser.add_argument("--dry-run", action="store_true", help="Print planned queries without network requests")
    args = parser.parse_args()

    models = json.loads(MODELS_PATH.read_text(encoding="utf-8"))
    if args.only:
        models = [m for m in models if args.only in (m["id"], m["slug"])]
        if not models:
            print(f"No model matched --only={args.only}")
            sys.exit(1)

    if args.dry_run:
        for m in models:
            qs = SEARCH_QUERIES.get(m["id"], [m["name"]])
            print(f"{m['id']:26s} -> {qs}")
        print(f"Total: {len(models)} models")
        return

    ok, skipped, failed = 0, 0, []
    manifest = {}

    for idx, m in enumerate(models, 1):
        out_path = OUT_ROOT / m["brand"] / f"{m['slug']}.webp"
        if out_path.exists() and not args.force:
            print(f"[{idx:02d}/{len(models)}] SKIP (exists): {m['id']}")
            skipped += 1
            continue

        queries = SEARCH_QUERIES.get(m["id"], [f"{m['name']} front", m["name"]])
        tokens = [t.lower() for t in re.split(r"[^a-zA-Z0-9]+", m["name"]) if t]

        best = None
        best_score = -9999
        for q in queries:
            try:
                cands = search_commons(q)
            except Exception as e:
                print(f"  search err ({q}): {e}")
                continue
            for c in cands:
                sc = score_candidate(c, tokens)
                if sc > best_score:
                    best_score = sc
                    best = c
            if best is not None and best_score >= 25:
                break
            time.sleep(0.5)

        if best is None or best_score < -20:
            print(f"[{idx:02d}/{len(models)}] MISS: {m['id']} (best_score={best_score})")
            failed.append(m["id"])
            continue

        try:
            raw = http_get(best["url"], timeout=25)
            fsize, dims = process_and_save_webp(raw, out_path)
            ok += 1
            manifest[m["id"]] = {"file": str(out_path.relative_to(ROOT)), "source": best["title"], "url": best["orig_url"]}
            print(f"[{idx:02d}/{len(models)}] OK: {m['id']} <- {best['title']} ({fsize // 1024} KB, score={best_score})")
        except Exception as e:
            print(f"[{idx:02d}/{len(models)}] ERR: {m['id']} -> {e}")
            failed.append(m["id"])

        time.sleep(0.8)

    if manifest:
        man_path = ROOT / "data" / "photo_sources.json"
        existing = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
        existing.update(manifest)
        man_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\nDone: downloaded={ok}, skipped={skipped}, failed={len(failed)}")
    if failed:
        print("Failed models:", ", ".join(failed))


if __name__ == "__main__":
    main()
