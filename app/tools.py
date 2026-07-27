# tools.py

from phone_catalog import PHONES

def check_stock(phone_name: str) -> str:
    """Get the exact stock count, price, and image for a specific phone by name."""
    for phone in PHONES:
        if phone_name.lower() in phone["name"].lower():
            return (
                f"{phone['name']} — {phone['stock']} units in stock, "
                f"priced at KES {phone['price']}. "
                f"Image: {phone['image_url']}"
            )
    return f"No phone found matching '{phone_name}' in our catalog."


def list_phones_under_price(max_price: int) -> str:
    """List all phones priced at or below a given amount in KES, including images."""
    matches = [p for p in PHONES if p["price"] <= max_price]
    if not matches:
        return f"No phones found under KES {max_price}."
    lines = [
        f"{p['name']} — KES {p['price']} ({p['stock']} in stock) [Image: {p['image_url']}]"
        for p in matches
    ]
    return "\n".join(lines)