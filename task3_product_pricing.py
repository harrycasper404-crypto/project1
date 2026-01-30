price_dict = {
    "Laptop": 799.99,
    "Headphones": 59.99,
    "Coffee Mug": 9.99,
    "Backpack": 39.99,
    "Smartphone": 599.99,
    "Notebook": 2.99
}
price_dict["Water Bottle"] = 12.49
price_dict["Headphones"] = 49.99
print(sum(price_dict.values())/len(price_dict))
print(max(price_dict, key=price_dict.get))
print(min(price_dict, key=price_dict.get))