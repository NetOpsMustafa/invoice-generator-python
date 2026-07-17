
TAX_RATE = 0.15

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

subtotal = sum(prices)            
total_tax = subtotal * TAX_RATE    
final_price = subtotal + total_tax 


print("\n" + "="*30)
print("         FINAL BILL         ")
print("="*30)
print(f"Subtotal (before tax): {subtotal:.2f}")
print(f"Total Tax ({TAX_RATE * 100:.0f}%): {total_tax:.2f}")
print("-"*30)
print(f"Grand Total:           {final_price:.2f}")
print("="*30)
