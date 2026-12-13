
# Stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 190
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

# User input
n = int(input("\nHow many stocks do you own? "))

for i in range(n):

    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        print("Investment:", investment)

    else:
        print("Stock not available!")

print("\nTotal Investment:", total_investment)
