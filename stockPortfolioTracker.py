# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130
}

portfolio = {}
total_value = 0

print("📈 Stock Portfolio Tracker")
print("Type 'done' when finished.\n")

# User input loop
while True:
    stock = input("Enter stock symbol: ").upper()
    
    if stock == "DONE":
        break
    
    if stock not in stock_prices:
        print("❌ Stock not found in price list.\n")
        continue
    
    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("❌ Please enter a valid number.\n")
        continue
    
    portfolio[stock] = portfolio.get(stock, 0) + quantity

# Calculate total investment
print("\n📊 Portfolio Summary:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock}: {qty} shares × ${price} = ${value}")

print(f"\n💰 Total Investment Value: ${total_value}")

# Save to file (optional)
save = input("\nDo you want to save to file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("------------------------\n")
        
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            file.write(f"{stock}: {qty} × {price} = {value}\n")
        
        file.write(f"\nTotal Value: {total_value}")
    
    print("✅ Saved to portfolio.txt")