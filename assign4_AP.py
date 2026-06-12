# Initialize a list containing dictionaries for each product
inventory = [
    {"name": "Laptop", "stock": 5},
    {"name": "Mouse", "stock": 25},
    {"name": "Keyboard", "stock": 8},
    {"name": "Monitor", "stock": 12},
    {"name": "USB Cable", "stock": 3},
    {"name": "Headphones", "stock": 15}
]


def check_low_stock(inventory_data, threshold):
    print(f"--- Products with stock less than {threshold} ---")
    
    found = False
    

    for product in inventory_data:
        if product["stock"] < threshold:
            print(f"Product: {product['name']} | Remaining: {product['stock']}")
            found = True
            
    if not found:
        print("All products are well-stocked!")


check_low_stock(inventory, 10)