#!/usr/bin/env python3
"""
Download unique, watermark-free 16:9 WebP photos for all 52 EV/PHEV models
in data/models.json using:
  1) en.wikipedia.org pageimages (curated infobox front-3/4 photos, batched)
  2) commons.wikimedia.org File search fallback
With proper HTTP 429 Retry-After backoff so Wikimedia never throttles halfway.

Usage (run under user timur):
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
import urllib.error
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

UA = "ElectromobilKZMediaBot/1.1 (https://electromobil.kz; info@electromobil.kz) Python/3"
WIKI_API = "https://en.wikipedia.org/w/api.php"
COMMONS_API = "https://commons.wikimedia.org/w/api.php"

# Exact en.wikipedia.org article titles for curated infobox images
WIKI_TITLES = {
    "zeekr-001": "Zeekr 001",
    "zeekr-007": "Zeekr 007",
    "zeekr-x": "Zeekr X",
    "zeekr-7x": "Zeekr 7X",
    "zeekr-009": "Zeekr 009",
    "byd-song-plus-ev": "BYD Song Plus",
    "byd-song-plus-dmi": "BYD Seal U",
    "byd-yuan-plus": "BYD Atto 3",
    "byd-seal": "BYD Seal",
    "byd-han-ev": "BYD Han",
    "byd-seagull": "BYD Seagull",
    "byd-dolphin": "BYD Dolphin",
    "byd-leopard-5": "Fangchengbao Bao 5",
    "li-auto-l6": "Li L6",
    "li-auto-l7": "Li L7",
    "li-auto-l8": "Li L8",
    "li-auto-l9": "Li L9",
    "li-auto-mega": "Li Mega",
    "deepal-s07": "Deepal S07",
    "deepal-l07": "Deepal L07",
    "deepal-g318": "Deepal G318",
    "avatr-11": "Avatr 11",
    "avatr-12": "Avatr 12",
    "avatr-07": "Avatr 07",
    "xiaomi-su7": "Xiaomi SU7",
    "xiaomi-yu7": "Xiaomi YU7",
    "voyah-free": "Voyah Free",
    "voyah-dream": "Voyah Dreamer",
    "voyah-passion": "Voyah Passion",
    "aito-m5": "AITO M5",
    "aito-m7": "AITO M7",
    "aito-m9": "AITO M9",
    "tesla-model-3": "Tesla Model 3",
    "tesla-model-y": "Tesla Model Y",
    "tesla-model-x": "Tesla Model X",
    "lynk-co-08": "Lynk & Co 08",
    "lynk-co-z10": "Lynk & Co Z10",
    "hongqi-e-hs9": "Hongqi E-HS9",
    "hongqi-e-qm5": "Hongqi E-QM5",
    "kia-ev5": "Kia EV5",
    "kia-ev6": "Kia EV6",
    "kia-ev9": "Kia EV9",
    "hyundai-ioniq-5": "Hyundai Ioniq 5",
    "hyundai-ioniq-6": "Hyundai Ioniq 6",
    "geely-galaxy-e5": "Geely Galaxy E5",
    "geely-galaxy-e8": "Geely Galaxy E8",
    "geely-galaxy-starship-7": "Geely Galaxy Starship 7",
    "chery-exlantix-es": "Exeed Sterra ES",
    "chery-exlantix-et": "Exeed Sterra ET",
    "chery-exlantix-eq7": "Chery eQ7",
    "chery-exlantix-nevo-q05": "Changan Nevo Q05",
    "chery-exlantix-rox-01": "Rox 01",
}

SEARCH_QUERIES = {
    "zeekr-001": ["Zeekr 001", "Zeekr 001 front"],
    "zeekr-007": ["Zeekr 007"],
    "zeekr-x": ["Zeekr X"],
    "zeekr-7x": ["Zeekr 7X"],
    "zeekr-009": ["Zeekr 009"],
    "byd-song-plus-ev": ["BYD Song Plus EV", "BYD Seal U"],
    "byd-song-plus-dmi": ["BYD Song Plus DM-i", "BYD Seal U"],
    "byd-yuan-plus": ["BYD Atto 3", "BYD Yuan Plus"],
    "byd-seal": ["BYD Seal"],
    "byd-han-ev": ["BYD Han EV", "BYD Han"],
    "byd-seagull": ["BYD Seagull", "BYD Dolphin Mini"],
    "byd-dolphin": ["BYD Dolphin"],
    "byd-leopard-5": ["Fangchengbao Bao 5", "Fang Cheng Bao 5"],
    "li-auto-l6": ["Li L6", "Li Auto L6"],
    "li-auto-l7": ["Li L7", "Li Auto L7"],
    "li-auto-l8": ["Li L8", "Li Auto L8"],
    "li-auto-l9": ["Li L9", "Li Auto L9"],
    "li-auto-mega": ["Li Mega"],
    "deepal-s07": ["Deepal S07", "Deepal S7", "Shenlan S7"],
    "deepal-l07": ["Deepal L07", "Deepal SL03", "Shenlan SL03"],
    "deepal-g318": ["Deepal G318"],
    "avatr-11": ["Avatr 11"],
    "avatr-12": ["Avatr 12"],
    "avatr-07": ["Avatr 07"],
    "xiaomi-su7": ["Xiaomi SU7"],
    "xiaomi-yu7": ["Xiaomi YU7", "Xiaomi SU7"],
    "voyah-free": ["Voyah Free"],
    "voyah-dream": ["Voyah Dreamer", "Voyah Dream"],
    "voyah-passion": ["Voyah Zhuiguang", "Voyah Passion"],
    "aito-m5": ["AITO M5", "Seres 5"],
    "aito-m7": ["AITO M7"],
    "aito-m9": ["AITO M9"],
    "tesla-model-3": ["Tesla Model 3 Highland", "Tesla Model 3"],
    "tesla-model-y": ["Tesla Model Y"],
    "tesla-model-x": ["Tesla Model X"],
    "lynk-co-08": ["Lynk & Co 08"],
    "lynk-co-z10": ["Lynk & Co Z10"],
    "hongqi-e-hs9": ["Hongqi E-HS9"],
    "hongqi-e-qm5": ["Hongqi E-QM5"],
    "kia-ev5": ["Kia EV5"],
    "kia-ev6": ["Kia EV6"],
    "kia-ev9": ["Kia EV9"],
    "hyundai-ioniq-5": ["Hyundai Ioniq 5"],
    "hyundai-ioniq-6": ["Hyundai Ioniq 6"],
    "geely-galaxy-e5": ["Geely Galaxy E5", "Geely EX5"],
    "geely-galaxy-e8": ["Geely Galaxy E8"],
    "geely-galaxy-starship-7": ["Geely Galaxy Starship 7", "Geely Galaxy L7"],
    "chery-exlantix-es": ["Exeed Sterra ES", "Exlantix ES"],
    "chery-exlantix-et": ["Exeed Sterra ET", "Exlantix ET"],
    "chery-exlantix-eq7": ["Chery eQ7", "Chery Shuxiangjia"],
    "chery-exlantix-nevo-q05": ["Changan Qiyuan Q05", "Changan Nevo Q05"],
    "chery-exlantix-rox-01": ["Polestones 01", "Rox 01", "Jishi 01"],
}

BAD_KEYWORDS = (
    "interior", "dashboard", "cockpit", "cabin", "seat", "steering",
    "logo", "emblem", "badge", "wheel", "rim", "tire", "trunk", "boot",
    "rear", "back", "tail", "charge", "charging", "port", "engine", "motor",
    "chassis", "cutaway", "sketch", "drawing", "diagram", "svg", "gif",
    "detail", "headlight", "taillight", "mirror", "door", "screen",
)
GOOD_KEYWORDS = ("front", "3/4", "2024", "2025", "2026", "auto shanghai", "auto china", "iaa", "beijing")


def http_get(url: str, timeout: int = 25, retries: int = 5) -> bytes:
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code == 429:
                ra = e.headers.get("Retry-After")
                wait = float(ra) if (ra and ra.isdigit()) else (8.0 * (attempt + 1))
                print(f"    429 rate-limit, sleeping {wait:.0f}s...")
                time.sleep(wait)
            elif e.code >= 500:
                time.sleep(4.0 * (attempt + 1))
            else:
                raise
        except Exception as e:
            last_err = e
            time.sleep(3.0 * (attempt + 1))
    raise last_err


def fetch_wiki_pageimages(model_ids: list) -> dict:
    """Batch-fetch curated main infobox images from en.wikipedia.org (up to 25 titles/request)."""
    title_to_ids = {}
    for mid in model_ids:
        t = WIKI_TITLES.get(mid)
        if t:
            title_to_ids.setdefault(t, []).append(mid)

    found = {}
    titles = list(title_to_ids.keys())
    for i in range(0, len(titles), 25):
        batch = titles[i:i + 25]
        params = urllib.parse.urlencode({
            "action": "query",
            "format": "json",
            "redirects": "1",
            "titles": "|".join(batch),
            "prop": "pageimages",
            "piprop": "thumbnail|original|name",
            "pithumbsize": "1280",
        })
        try:
            data = json.loads(http_get(f"{WIKI_API}?{params}").decode("utf-8"))
        except Exception as e:
            print(f"  wiki batch err: {e}")
            continue

        q = data.get("query") or {}
        redir_map = {}
        for r in (q.get("redirects") or []):
            redir_map[r["to"]] = r["from"]
        norm_map = {}
        for n in (q.get("normalized") or []):
            norm_map[n["to"]] = n["from"]

        for page in (q.get("pages") or {}).values():
            if "missing" in page:
                continue
            thumb = (page.get("thumbnail") or {}).get("source")
            orig = (page.get("original") or {}).get("source")
            fname = page.get("pageimage") or ""
            if not (thumb or orig):
                continue
            if fname.lower().endswith((".svg", ".gif")):
                continue
            # Prefer original if jpeg/png and reasonable, else 1280px thumb
            url = orig if (orig and orig.lower().endswith((".jpg", ".jpeg", ".webp"))) else (thumb or orig)
            ptitle = page.get("title", "")
            cand_titles = {ptitle, redir_map.get(ptitle, ""), norm_map.get(ptitle, "")}
            for ct in cand_titles:
                for mid in title_to_ids.get(ct, []):
                    found[mid] = {"title": "Wiki:" + fname, "url": url, "thumb": thumb or url, "orig_url": orig or url}
        time.sleep(1.0)
    return found


def search_commons(query: str, limit: int = 10) -> list:
    params = urllib.parse.urlencode({
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrnamespace": "6",
        "gsrsearch": f"{query} filetype:bitmap",
        "gsrlimit": str(limit),
        "prop": "imageinfo",
        "iiprop": "url|size|mime",
        "iiurlwidth": "1280",
    })
    data = json.loads(http_get(f"{COMMONS_API}?{params}").decode("utf-8"))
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
        size_b = int(ii.get("size") or 0)
        if w < 700 or h < 400:
            continue
        ratio = w / max(h, 1)
        if ratio < 1.1 or ratio > 2.4:
            continue
        orig = ii.get("url", "")
        thumb = ii.get("thumburl", "")
        # Direct original URL avoids Wikimedia /thumb/ 429 rate-limiter!
        dl_url = orig if (orig and (size_b == 0 or size_b <= 6_000_000)) else (thumb or orig)
        results.append({
            "title": title,
            "url": dl_url,
            "thumb": thumb or orig,
            "orig_url": orig,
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
    score -= int(abs(cand["ratio"] - 1.6) * 18)
    if cand["width"] >= 1400:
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
    parser = argparse.ArgumentParser(description="Download 16:9 WebP photos for electromobil.kz")
    parser.add_argument("--force", action="store_true", help="Re-download existing photos")
    parser.add_argument("--only", type=str, default="", help="Download only matching model id/slug")
    parser.add_argument("--dry-run", action="store_true", help="Print planned targets")
    args = parser.parse_args()

    models = json.loads(MODELS_PATH.read_text(encoding="utf-8"))
    if args.only:
        models = [m for m in models if args.only in (m["id"], m["slug"])]
        if not models:
            print(f"No model matched --only={args.only}")
            sys.exit(1)

    if args.dry_run:
        for m in models:
            print(f"{m['id']:26s} -> wiki={WIKI_TITLES.get(m['id'])} | fallback={SEARCH_QUERIES.get(m['id'])}")
        print(f"Total: {len(models)} models")
        return

    todo = []
    skipped = 0
    for m in models:
        out_path = OUT_ROOT / m["brand"] / f"{m['slug']}.webp"
        if out_path.exists() and not args.force:
            skipped += 1
        else:
            todo.append(m)

    print(f"To download: {len(todo)} (skipping {skipped} existing)")
    wiki_map = fetch_wiki_pageimages([m["id"] for m in todo])
    print(f"Wikipedia curated hits: {len(wiki_map)}/{len(todo)}")

    ok, failed = 0, []
    manifest = {}

    for idx, m in enumerate(todo, 1):
        out_path = OUT_ROOT / m["brand"] / f"{m['slug']}.webp"
        picked = wiki_map.get(m["id"])

        if not picked:
            queries = SEARCH_QUERIES.get(m["id"], [m["name"]])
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
                if best is not None and best_score >= 20:
                    break
                time.sleep(1.2)
            if best is not None and best_score >= -30:
                picked = best

        if not picked:
            print(f"[{idx:02d}/{len(todo)}] MISS: {m['id']}")
            failed.append(m["id"])
            continue

        try:
            raw = http_get(picked["url"], timeout=30)
            fsize, _ = process_and_save_webp(raw, out_path)
            ok += 1
            manifest[m["id"]] = {
                "file": str(out_path.relative_to(ROOT)),
                "source": picked["title"],
                "url": picked["orig_url"],
            }
            print(f"[{idx:02d}/{len(todo)}] OK: {m['id']} <- {picked['title']} ({fsize // 1024} KB)")
        except Exception as e:
            print(f"[{idx:02d}/{len(todo)}] ERR: {m['id']} ({picked['title']}) -> {e}")
            failed.append(m["id"])

        time.sleep(2.2)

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
