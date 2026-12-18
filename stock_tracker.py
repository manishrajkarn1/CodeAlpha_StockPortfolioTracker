"""CodeAlpha Task 2: Stock Portfolio Tracker."""
import csv

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}


def get_portfolio():
    portfolio = {}
    print("Available stocks:", ", ".join(f"{s} (${p})" for s, p in STOCK_PRICES.items()))
    print("Enter stock name and quantity. Type 'done' when finished.\n")

    while True:
        name = input("Stock name: ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("Stock not found. Please choose from the list above.")
            continue
        try:
            qty = int(input(f"Quantity of {name}: "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("Please enter a positive whole number.")
            continue
        portfolio[name] = portfolio.get(name, 0) + qty
    return portfolio


def calculate(portfolio):
    rows = [(s, q, STOCK_PRICES[s], q * STOCK_PRICES[s]) for s, q in portfolio.items()]
    total = sum(r[3] for r in rows)
    return rows, total


def show(rows, total):
    print("\n{:<8}{:>6}{:>10}{:>12}".format("Stock", "Qty", "Price", "Value"))
    print("-" * 36)
    for s, q, p, v in rows:
        print("{:<8}{:>6}{:>10}{:>12}".format(s, q, f"${p}", f"${v}"))
    print("-" * 36)
    print(f"Total investment: ${total}")


def save_txt(rows, total, filename="portfolio.txt"):
    with open(filename, "w") as f:
        for s, q, p, v in rows:
            f.write(f"{s}: {q} x ${p} = ${v}\n")
        f.write(f"Total investment: ${total}\n")


def save_csv(rows, total, filename="portfolio.csv"):
    with open(filename, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Stock", "Quantity", "Price", "Value"])
        w.writerows(rows)
        w.writerow(["TOTAL", "", "", total])


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return
    rows, total = calculate(portfolio)
    show(rows, total)

    choice = input("\nSave result? (txt / csv / no): ").strip().lower()
    if choice == "txt":
        save_txt(rows, total)
        print("Saved to portfolio.txt")
    elif choice == "csv":
        save_csv(rows, total)
        print("Saved to portfolio.csv")


if __name__ == "__main__":
    main()
