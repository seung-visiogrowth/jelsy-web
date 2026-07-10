#!/usr/bin/env python3
"""젤시 컬렉션 제품컷 6종 — GPT Image 2 (에디토리얼 럭셔리 무드)"""
import base64, json, urllib.request, concurrent.futures
from pathlib import Path

CRED = json.loads(Path.home().joinpath(".config/openai/credentials.json").read_text())
KEY = CRED.get("api_key") or CRED.get("OPENAI_API_KEY")
OUT = Path.home() / "visio-dev/jelsy-web/assets/products"
OUT.mkdir(parents=True, exist_ok=True)

BASE = ("Luxury editorial product photography of press-on nails set, "
        "displayed on a soft beige linen fabric surface with gentle natural window light and soft shadows. "
        "Minimal quiet-luxury aesthetic, shallow depth of field, premium beauty magazine style. "
        "NO TEXT, NO LOGOS, NO HANDS. Square 1:1 composition, centered.")

ITEMS = {
    "sheer_nude":  "Ten almond-shaped press-on nails in sheer nude beige tone, glossy finish.",
    "glazed_rose": "Ten oval press-on nails in soft glazed rose pink with pearlescent shimmer.",
    "midnight_ink":"Ten short square press-on nails in deep ink black with subtle gloss.",
    "milk_pearl":  "Ten round press-on nails in milky white with pearl chrome sheen.",
    "chrome_fog":  "Ten almond press-on nails in silvery grey chrome mirror finish.",
    "cherry_gloss":"Ten oval press-on nails in deep cherry red jelly gloss finish.",
}

def gen(name, desc):
    print(f"⏳ {name}...")
    req = urllib.request.Request(
        "https://api.openai.com/v1/images/generations",
        data=json.dumps({"model": "gpt-image-1", "prompt": f"{desc} {BASE}",
                         "size": "1024x1024", "quality": "medium", "n": 1}).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            d = json.loads(r.read())
        (OUT / f"{name}.png").write_bytes(base64.b64decode(d["data"][0]["b64_json"]))
        print(f"✅ {name}")
        return True
    except Exception as e:
        print(f"❌ {name}: {e}")
        return False

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    list(ex.map(lambda kv: gen(*kv), ITEMS.items()))
