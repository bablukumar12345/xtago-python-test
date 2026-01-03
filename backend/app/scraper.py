import json
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_FILE = os.path.join(BASE_DIR, "data", "raw_products.json")

def scrape_products(limit=100):
    if not os.path.exists(DATA_FILE):
        print(" raw_products.json NOT FOUND:", DATA_FILE)
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    print(" RAW PRODUCTS FOUND:", len(data))
    return data[:limit]
