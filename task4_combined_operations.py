products = ["Laptop","Headphones","Coffee Mug","Backpack","Smartphone","Notebook","Water Bottle","Mouse"]
categories = ["Electronics","Electronics","Kitchen","Travel","Electronics","Stationery","Kitchen","Electronics"]
price_dict = {
    "Laptop": 799.99,
    "Headphones": 49.99,
    "Coffee Mug": 9.99,
    "Backpack": 39.99,
    "Smartphone": 599.99,
    "Notebook": 2.99,
    "Water Bottle": 12.49,
    "Mouse": 19.99
}
catalog = []
for i in range(len(products)):
    catalog.append((products[i], price_dict[products[i]], categories[i]))
category_to_products = {}
for p, pr, c in catalog:
    category_to_products.setdefault(c, []).append(p)
max_category = max(category_to_products, key=lambda c: len(category_to_products[c]))
print(max_category, category_to_products[max_category])