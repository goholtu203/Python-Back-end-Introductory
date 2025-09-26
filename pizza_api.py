# A simple API EXAMPLE
def order_pizza(size, toppings):
    print(f"Making {size} pizza with {toppings}")
    return f"Your {size} pizza with {toppings} is ready"



#Using the API
result = order_pizza("large", "Onions")

print(result)

result2 = order_pizza("Small", "Mushrooms")
print(result2)