"""Simple Stock Portfolio Tracker
Concepts: dictionary, input/output, basic arithmetic, file handling
"""

# Hardcoded stock prices (manually defined)
STOCK_PRICES = {
    "AAPL": 190.50,
    "GOOGL": 140.25,
    "MSFT": 370.80,
    "TSLA": 245.60,
    "AMZN": 150.30,
}


def get_portfolio():
    """Take stock names and quantities from the user."""
    portfolio = {}
    print("Available stocks:", ", ".join(STOCK_PRICES))
    print("Enter stock name and quantity. Type 'done' to finish.\n")

    while True:
        name = input("Stock name: ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("  Stock not found. Try again.")
            continue
        try:
            qty = int(input("Quantity: "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("  Enter a valid positive whole number.")
            continue
        portfolio[name] = portfolio.get(name, 0) + qty
    return portfolio


def calculate(portfolio):
    """Return per-stock values and the total investment."""
    rows = []
    total = 0
    for name, qty in portfolio.items():
        price = STOCK_PRICES[name]
        value = price * qty
        rows.append((name, qty, price, value))
        total += value
    return rows, total


def display(rows, total):
    print("\n" + "=" * 50)
    print(f"{'Stock':<8}{'Qty':>6}{'Price':>12}{'Value':>14}")
    print("-" * 50)
    for name, qty, price, value in rows:
        print(f"{name:<8}{qty:>6}{price:>12.2f}{value:>14.2f}")
    print("-" * 50)
    print(f"{'TOTAL INVESTMENT':<26}{total:>24.2f}")
    print("=" * 50)


def save_txt(rows, total, filename="portfolio.txt"):
    with open(filename, "w") as f:
        f.write(f"{'Stock':<8}{'Qty':>6}{'Price':>12}{'Value':>14}\n")
        for name, qty, price, value in rows:
            f.write(f"{name:<8}{qty:>6}{price:>12.2f}{value:>14.2f}\n")
        f.write(f"\nTotal Investment: {total:.2f}\n")
    print(f"Saved to {filename}")


def save_csv(rows, total, filename="portfolio.csv"):
    with open(filename, "w") as f:
        f.write("Stock,Quantity,Price,Value\n")
        for name, qty, price, value in rows:
            f.write(f"{name},{qty},{price:.2f},{value:.2f}\n")
        f.write(f"TOTAL,,,{total:.2f}\n")
    print(f"Saved to {filename}")


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return

    rows, total = calculate(portfolio)
    display(rows, total)

    choice = input("\nSave result? (txt / csv / no): ").strip().lower()
    if choice == "txt":
        save_txt(rows, total)
    elif choice == "csv":
        save_csv(rows, total)
    else:
        print("Not saved.")


if __name__ == "__main__":
    main()
    