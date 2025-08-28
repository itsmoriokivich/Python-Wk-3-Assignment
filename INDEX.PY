# function to calculate the final price after discount
def calculate_discount(price, discount_percent):
    # check if discount is 20% or more
    if discount_percent >= 20:
        # calculate how much to reduce
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price  # give back the discounted price
    else:
        return price  # discount too low, just return original price

# ask the user for the original price
original_price = float(input("Enter the original price of the item: "))

# ask the user for discount percent
discount_percent = float(input("Enter the discount percentage: "))

# calculate final price using the function
final_price = calculate_discount(original_price, discount_percent)

# print the result nicely
if discount_percent >= 20:
    print("The final price after applying the discount is:", final_price)
else:
    print("No discount applied. The price stays:", final_price)
