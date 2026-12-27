def sort_products(products):
    if len(products) <= 1:
        return products

    # 1. Split the product list in half
    mid = len(products) // 2
    left = sort_products(products[:mid])
    right = sort_products(products[mid:])

    # 2. Merge back together by comparing prices
    result = []
    while left and right:
        # Using <= keeps the original order when prices are equal
        if left[0]["price"] <= right[0]["price"]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    return result + left + right


# Products originally ordered by popularity
store_items = [
    {"name": "Wireless Mouse", "price": 799},
    {"name": "Laptop Stand", "price": 1299},
    {"name": "USB-C Cable", "price": 299},
    {"name": "Keyboard", "price": 799},
    {"name": "Phone Holder", "price": 299},
]

sorted_items = sort_products(store_items)

for item in sorted_items:
    print(f"₹{item['price']} - {item['name']}")