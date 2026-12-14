import csv
import os
from datetime import datetime

try:
    import yfinance as yf
except ImportError:
    print("Please install yfinance using: pip install yfinance")
    raise SystemExit(1)


portfolio = {}


def add_stock():
    print("\n--- Add Stock to Portfolio ---")
    ticker = input("Enter stock ticker (Example: AAPL): ").strip().upper()

    if not ticker:
        print("Ticker cannot be empty.")
        return

    try:
        buy_price = float(input("Enter buying price: "))
        quantity = int(input("Enter number of shares: "))

        if buy_price <= 0 or quantity <= 0:
            print("Price and quantity must be positive.")
            return

        portfolio[ticker] = {
            "buy_price": buy_price,
            "quantity": quantity
        }
        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid price and whole-number quantity.")


def track_portfolio():
    if not portfolio:
        print("\nPortfolio is empty. Add stocks first.")
        return

    total_investment = 0.0
    total_value = 0.0
    results = []

    print("\n========== STOCK PORTFOLIO ==========")

    for ticker, details in portfolio.items():
        buy_price = details["buy_price"]
        quantity = details["quantity"]

        try:
            stock = yf.Ticker(ticker)
            current_price = stock.fast_info.get("lastPrice")

            if current_price is None:
                print(f"Price unavailable for {ticker}. Skipping.")
                continue

            current_price = float(current_price)
            investment = buy_price * quantity
            market_value = current_price * quantity
            profit_loss = market_value - investment
            percentage = (profit_loss / investment) * 100

            total_investment += investment
            total_value += market_value

            print(f"\nStock: {ticker}")
            print(f"Buy Price:       ${buy_price:,.2f}")
            print(f"Current Price:   ${current_price:,.2f}")
            print(f"Quantity:        {quantity}")
            print(f"Investment:      ${investment:,.2f}")
            print(f"Market Value:    ${market_value:,.2f}")
            print(f"Profit/Loss:     ${profit_loss:,.2f}")
            print(f"Return:          {percentage:.2f}%")

            results.append({
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Ticker": ticker,
                "Buy Price": round(buy_price, 2),
                "Current Price": round(current_price, 2),
                "Quantity": quantity,
                "Investment": round(investment, 2),
                "Market Value": round(market_value, 2),
                "Profit/Loss": round(profit_loss, 2),
                "Return (%)": round(percentage, 2)
            })

        except Exception as error:
            print(f"Could not fetch {ticker}: {error}")

    if results:
        overall_profit = total_value - total_investment
        overall_return = (
            overall_profit / total_investment * 100
            if total_investment else 0
        )

        print("\n========== TOTAL PORTFOLIO ==========")
        print(f"Total Investment:  ${total_investment:,.2f}")
        print(f"Current Value:     ${total_value:,.2f}")
        print(f"Total Profit/Loss: ${overall_profit:,.2f}")
        print(f"Overall Return:    {overall_return:.2f}%")

        save_to_csv(results)


def save_to_csv(results):
    filename = "portfolio_summary.csv"
    fieldnames = [
        "Date", "Ticker", "Buy Price", "Current Price",
        "Quantity", "Investment", "Market Value",
        "Profit/Loss", "Return (%)"
    ]

    file_is_empty = not os.path.exists(filename) or os.path.getsize(filename) == 0

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if file_is_empty:
            writer.writeheader()
        writer.writerows(results)

    print(f"\nPortfolio summary saved to {filename}")


def main():
    while True:
        print("\n===== STOCK PORTFOLIO TRACKER =====")
        print("1. Add Stock")
        print("2. View Portfolio Performance")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_stock()
        elif choice == "2":
            track_portfolio()
        elif choice == "3":
            print("Thank you for using Stock Portfolio Tracker!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
