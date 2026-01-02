# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0
portfolio = []

# User input
n = int(input("Enter number of stocks: "))

for i in range(n):
    stock = input("Enter stock name (AAPL/TSLA/GOOGL/MSFT): ").upper()
    quantity = int(input("Enter quantity: "))

    if stock in stock_prices:
        value = stock_prices[stock] * quantity
        total_investment += value
        portfolio.append((stock, quantity, value))
    else:
        print("❌ Stock not available")

# Display output
print("\n--- STOCK PORTFOLIO ---")
for item in portfolio:
    print(f"Stock: {item[0]} | Quantity: {item[1]} | Value: ₹{item[2]}")

print("\nTotal Investment Value: ₹", total_investment)

# Save to file
with open("portfolio.txt", "w",encoding="utf-8") as file:
    file.write("Stock Portfolio Details\n")
    for item in portfolio:
        file.write(f"{item[0]} - Qty: {item[1]} - Value: ₹{item[2]}\n")
    file.write(f"\nTotal Investment: ₹{total_investment}")

print("\n✅ Data saved in portfolio.txt")