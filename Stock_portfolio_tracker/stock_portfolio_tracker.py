import csv

STOCK_PRICES = {"AAPL": 180, "TSLA": 250, "GOOGL": 140,
                "MSFT": 410, "AMZN": 175}


def get_portfolio():
    portfolio = {}  # user stocks are save here
    print("Available stocks:", ", ".join(STOCK_PRICES))
    while True:
        symbol = input("\nStock symbol (or 'done'): ").strip().upper()
        if symbol == "DONE":
            return portfolio
        if symbol not in STOCK_PRICES:
            print("Unknown stock.")
            continue
        try:
            quantity = int(input(f"Quantity of {symbol}: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity


def build_rows(portfolio):
    #stock: name, qty, price, value
    rows = [(s, q, STOCK_PRICES[s], q * STOCK_PRICES[s])
            for s, q in portfolio.items()]
    total = sum(row[3] for row in rows)
    return rows, total


def format_report(rows, total):
    lines = [f"{'Stock':<8}{'Qty':>6}{'Price':>8}{'Value':>10}"]
    for s, q, p, v in rows:
        lines.append(f"{s:<8}{q:>6}{p:>8}{v:>10}")
    lines.append(f"Total investment: ${total:,}")
    return "\n".join(lines)


def save_report(rows, total):
    choice = input("\nSave result? (txt/csv/no): ").strip().lower()
    if choice == "txt":
        with open("portfolio.txt", "w") as f:
            f.write(format_report(rows, total) + "\n")
        print("Saved to portfolio.txt")
    elif choice == "csv":
        with open("portfolio.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            writer.writerows(rows)
            writer.writerow(["TOTAL", "", "", total])
        print("Saved to portfolio.csv")
    else:
        print("Not saved.")


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return
    rows, total = build_rows(portfolio)
    print("\n" + format_report(rows, total))
    save_report(rows, total)


if __name__ == "__main__":
    main()