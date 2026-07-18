def calculate_total_bill(prices_list, tax_rate=0.15):
    subtotal = sum(prices_list)
    total_tax = subtotal * tax_rate
    final_price = subtotal + total_tax
    return subtotal, total_tax, final_price

prices = []
print("Welcome! Please enter the prices for 5 products:")

for i in range(1, 6):
    while True:
        try:
            price = float(input(f"Enter the price for product {i}: "))
            if price < 0:
                print("Please enter a valid price (0 or greater)!")
                continue
            prices.append(price)
            break  
        except ValueError:
            print("Invalid input! Please enter a valid number.")

sub, tax, grand_total = calculate_total_bill(prices)

print("\n" + "="*30)
print("         FINAL BILL         ")
print("="*30)
print(f"Subtotal (before tax): {sub:.2f}")
print(f"Total Tax (15%):       {tax:.2f}")
print("-"*30)
print(f"Grand Total:           {grand_total:.2f}")
print("="*30)
