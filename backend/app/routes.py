from flask import Blueprint, jsonify
import os
import json

from app.scraper import scrape_products
from app.cleaner import clean_product_name
from app.brand_detector import detect_brand

main = Blueprint("main", __name__)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_FILE = os.path.join(DATA_DIR, "raw_products.json")
CLEAN_FILE = os.path.join(DATA_DIR, "cleaned_products.json")


@main.route("/")
def home():
    return jsonify({
        "message": "Xtago Backend Running",
        "routes": {
            "scrape": "/scrape",
            "api": "/api/project"
        }
    })


@main.route("/scrape")
def scrape():
    raw_products = scrape_products(limit=100)

    if not raw_products:
        return jsonify({
            "message": "No raw products found ",
            "count": 0
        })

    cleaned = []

    for item in raw_products:
        raw_name = item.get("name") or item.get("title") or ""
        if not raw_name:
            continue

        clean_name = clean_product_name(raw_name)
        brand = detect_brand(clean_name)

        cleaned.append({
            "brand": brand,
            "cleaned_name": clean_name,
            "original_name": raw_name,
            "price": item.get("price", ""),
            "volume": item.get("volume", ""),
            "url": item.get("url", "")
        })

    os.makedirs(DATA_DIR, exist_ok=True)

    with open(CLEAN_FILE, "w", encoding="utf-8") as f:
        json.dump(cleaned, f, indent=2, ensure_ascii=False)

    return jsonify({
        "message": "cleaned_products.json saved ",
        "count": len(cleaned)
    })


@main.route("/api/project")
def api_project():
    if not os.path.exists(CLEAN_FILE):
        return jsonify([])

    with open(CLEAN_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return jsonify(data)
