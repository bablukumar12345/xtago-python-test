BRANDS = [
    "Starbucks",
    "Costa",
    "Nescafe",
    "Illy",
    "Jimmy's"
]

def detect_brand(name: str) -> str:
    lname = name.lower()
    for brand in BRANDS:
        if brand.lower() in lname:
            return brand
    return "Unknown"
