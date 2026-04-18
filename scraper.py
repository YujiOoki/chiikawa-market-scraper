import requests
from bs4 import BeautifulSoup

def fetch_new_items():
    url = "https://chiikawamarket.jp/collections/newitems"
    try:
        # Added timeout to prevent hanging
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

def parse_items(html):
    if not html:
        return []

    soup = BeautifulSoup(html, 'html.parser')
    items = []

    # Parsing based on typical chiikawamarket.jp (Shopify) structure
    for card in soup.select('.grid__item, .product-item'):
        title_tag = card.select_one('.product-item__title, .card__heading, .full-unstyled-link')
        if not title_tag:
            continue

        name = title_tag.get_text(strip=True)

        price_tag = card.select_one('.price-item--regular, .price__regular')
        price = price_tag.get_text(strip=True) if price_tag else "Unknown"

        sold_out = False
        badge = card.select_one('.badge--sold-out, .price--sold-out, .sold-out-v2')
        if badge or "売り切れ" in card.get_text():
            sold_out = True

        items.append({
            'name': name,
            'price': price,
            'sold_out': sold_out
        })

    return items

def main():
    html = fetch_new_items()
    items = parse_items(html)
    for item in items:
        status = "[SOLD OUT]" if item['sold_out'] else "[AVAILABLE]"
        print(f"{status} {item['name']} - {item['price']}")

if __name__ == "__main__":
    main()
