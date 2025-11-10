# Discount Program

# Ask the user for product details
product = input("Enter the product name: ")
price = float(input("Enter the product price: "))

# Determine the discount
if price > 10000:
    discount = 0.20
elif 5000 <= price <= 10000:
    discount = 0.10
else:
    discount = 0.0

# Calculate the discounted price
discounted_price = price - (price * discount)

# Display the result
print(f"The {product} now costs {discounted_price:.2f} KES after discount.")
