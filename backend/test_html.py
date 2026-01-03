from bs4 import BeautifulSoup

with open("data/coffee.html", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "lxml")

links = soup.select('a[href^="/products/"]')

print("TOTAL PRODUCT LINKS:", len(links))

for i, a in enumerate(links[:5]):
    print("---- PRODUCT", i + 1, "----")
    print("TEXT:", a.get_text(strip=True))
    print("ARIA:", a.get("aria-label"))
    img = a.find("img")
    print("IMG ALT:", img.get("alt") if img else None)
