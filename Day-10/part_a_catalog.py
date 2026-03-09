
## `part_a_catalog.py`

from collections import defaultdict


catalog = {
    "SKU001": {"name": "Laptop", "price": 65000, "category": "electronics", "stock": 15, "rating": 4.5, "tags": ["computer", "work"]},
    "SKU002": {"name": "Smartphone", "price": 25000, "category": "electronics", "stock": 8, "rating": 4.3, "tags": ["mobile", "gadget"]},
    "SKU003": {"name": "Headphones", "price": 3000, "category": "electronics", "stock": 0, "rating": 4.1, "tags": ["audio", "music"]},
    "SKU004": {"name": "Smartwatch", "price": 7000, "category": "electronics", "stock": 5, "rating": 4.0, "tags": ["watch", "fitness"]},
    "SKU005": {"name": "T-Shirt", "price": 800, "category": "clothing", "stock": 20, "rating": 4.0, "tags": ["casual", "cotton"]},
    "SKU006": {"name": "Jeans", "price": 1800, "category": "clothing", "stock": 10, "rating": 4.2, "tags": ["denim", "casual"]},
    "SKU007": {"name": "Jacket", "price": 3500, "category": "clothing", "stock": 0, "rating": 4.4, "tags": ["winter", "fashion"]},
    "SKU008": {"name": "Kurta", "price": 1500, "category": "clothing", "stock": 6, "rating": 3.9, "tags": ["ethnic", "festival"]},
    "SKU009": {"name": "Python Basics", "price": 550, "category": "books", "stock": 12, "rating": 4.6, "tags": ["python", "coding"]},
    "SKU010": {"name": "Data Science 101", "price": 700, "category": "books", "stock": 7, "rating": 4.4, "tags": ["data", "science"]},
    "SKU011": {"name": "Mystery Novel", "price": 400, "category": "books", "stock": 0, "rating": 4.0, "tags": ["fiction", "story"]},
    "SKU012": {"name": "Cookbook", "price": 650, "category": "books", "stock": 9, "rating": 4.1, "tags": ["food", "recipes"]},
    "SKU013": {"name": "Chocolate Box", "price": 300, "category": "food", "stock": 25, "rating": 4.5, "tags": ["sweet", "snack"]},
    "SKU014": {"name": "Green Tea", "price": 250, "category": "food", "stock": 14, "rating": 4.2, "tags": ["healthy", "drink"]},
    "SKU015": {"name": "Protein Bar", "price": 120, "category": "food", "stock": 0, "rating": 3.8, "tags": ["fitness", "snack"]}
}


def search_by_tag(tag: str, catalog_data: dict | None = None) -> dict:
    """Return all products containing the given tag using defaultdict grouping."""
    catalog_data = catalog_data or catalog
    grouped = defaultdict(dict)
    safe_tag = str(tag).strip().lower()

    for sku, product in catalog_data.items():
        for product_tag in product.get("tags", []):
            grouped[str(product_tag).lower()][sku] = product

    return dict(grouped.get(safe_tag, {}))


def out_of_stock(catalog_data: dict | None = None) -> dict:
    """Return products whose stock is zero."""
    catalog_data = catalog_data or catalog
    return {
        sku: product
        for sku, product in catalog_data.items()
        if product.get("stock", 0) == 0
    }


def price_range(min_price: float, max_price: float, catalog_data: dict | None = None) -> dict:
    """Return products whose price lies within the given range."""
    catalog_data = catalog_data or catalog

    if min_price > max_price:
        min_price, max_price = max_price, min_price

    return {
        sku: product
        for sku, product in catalog_data.items()
        if min_price <= product.get("price", 0) <= max_price
    }


def category_summary(catalog_data: dict | None = None) -> dict:
    """Return count, average price, and average rating for each category."""
    catalog_data = catalog_data or catalog
    grouped = defaultdict(list)

    for product in catalog_data.values():
        category = product.get("category", "unknown")
        grouped[category].append(product)

    summary = {}
    for category, products in grouped.items():
        count = len(products)
        avg_price = sum(item.get("price", 0) for item in products) / count if count else 0
        avg_rating = sum(item.get("rating", 0) for item in products) / count if count else 0
        summary[category] = {
            "count": count,
            "avg_price": round(avg_price, 2),
            "avg_rating": round(avg_rating, 2)
        }

    return summary


def apply_discount(category: str, percent: float, catalog_data: dict | None = None) -> dict:
    """Return a new catalog with discounted prices for the given category."""
    catalog_data = catalog_data or catalog
    safe_percent = max(0, min(percent, 100))
    safe_category = str(category).strip().lower()

    return {
        sku: {
            **product,
            "price": round(product.get("price", 0) * (1 - safe_percent / 100), 2)
        } if str(product.get("category", "")).lower() == safe_category else product
        for sku, product in catalog_data.items()
    }


def merge_catalogs(catalog1: dict, catalog2: dict) -> dict:
    """Merge two catalogs. Duplicate SKUs are overridden by catalog2."""
    catalog1 = catalog1 or {}
    catalog2 = catalog2 or {}
    return catalog1 | catalog2


if __name__ == "__main__":
    print("Search by tag 'casual':")
    print(search_by_tag("casual"))
    print()

    print("Out of stock products:")
    print(out_of_stock())
    print()

    print("Products in price range 200 to 2000:")
    print(price_range(200, 2000))
    print()

    print("Category summary:")
    print(category_summary())
    print()

    print("Discounted clothing by 10 percent:")
    print(apply_discount("clothing", 10))
    print()

    extra_catalog = {
        "SKU015": {"name": "Protein Bar New", "price": 150, "category": "food", "stock": 5, "rating": 4.0, "tags": ["fitness", "snack"]},
        "SKU016": {"name": "Tablet", "price": 18000, "category": "electronics", "stock": 4, "rating": 4.2, "tags": ["gadget", "study"]}
    }

    print("Merged catalog:")
    print(merge_catalogs(catalog, extra_catalog))
