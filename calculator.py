def calculate_discount(price, discount_percent):
    """
    Calculate the discounted price if discount is 20% or more.
    Otherwise, return the original price.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Prompt user for input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Call the function
    final_price = calculate_discount(original_price, discount_percent)

    # Output result
    if discount_percent >= 20:
        print(f"Discount applied! Final price: {final_price}")
    else:
        print(f"No discount applied. Original price: {original_price}")

except ValueError:
    print("Invalid input. Please enter numeric values only.")
