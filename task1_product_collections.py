products = ["Laptop","Headphones","Coffee Mug","Backpack","Smartphone","Notebook"]
sample_product = ("Laptop", 799.99, "Electronics")
print(products[1])
print(products[-1])
products.append("Water Bottle")
products.append("Mouse")
print(products)
sample_product = list(sample_product)
sample_product[1] = 749.99
sample_product = tuple(sample_product)
print(sample_product)