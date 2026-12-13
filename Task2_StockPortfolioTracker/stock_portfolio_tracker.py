import csv
import os

# Sample prices in Indian Rupees. Hardcoded examples, not live market data.
STOCK_PRICES = {
    "RELIANCE": 1250.00,
    "TCS": 3500.00,
    "INFY": 1800.00,
    "HDFCBANK": 1700.00,
    "ITC": 450.00,
}

# Column widths of the on-screen summary table; LINE_WIDTH is their sum.
COL_STOCK, COL_QTY, COL_PRICE, COL_VALUE = 15, 10, 18, 20
LINE_WIDTH = COL_STOCK + COL_QTY + COL_PRICE + COL_VALUE


def money(amount):
    """Format a number as rupees, e.g. 1250 -> ₹1,250.00."""
    return f"₹{amount:,.2f}"


def ask_yes_no(prompt):
    """Keep asking until the user answers yes or no. Returns True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please enter yes or no.")


def ask_file_format():
    """Keep asking until the user picks txt or csv."""
    while True:
        file_type = input("Choose file format (txt/csv): ").strip().lower()
        if file_type in ("txt", "csv"):
            return file_type
        print("Invalid format. Please choose txt or csv.")


def display_stocks():
    """Show the stocks the user can choose from."""
    print("\nAVAILABLE STOCKS")
    print("-" * 35)
    for stock, price in STOCK_PRICES.items():
        print(f"{stock:<12} {money(price)}")
    print("-" * 35)


def get_quantity():
    """Ask for a quantity until a positive whole number is entered."""
    while True:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity > 0:
                return quantity
            print("Quantity must be greater than zero.")
        except ValueError:
            print("Please enter a valid whole number.")


def add_stocks():
    """Collect purchases from the user. Returns a list of portfolio rows."""
    quantities = {}  # buying the same stock twice adds to one entry

    display_stocks()

    while True:
        stock = input("\nEnter stock name: ").strip().upper()

        if stock not in STOCK_PRICES:
            print("Stock not available. Please try again.")
            continue

        quantities[stock] = quantities.get(stock, 0) + get_quantity()

        if not ask_yes_no("\nDo you want to add another stock? (yes/no): "):
            break

    return [
        {
            "stock": stock,
            "quantity": quantity,
            "price": STOCK_PRICES[stock],
            "value": STOCK_PRICES[stock] * quantity,
        }
        for stock, quantity in quantities.items()
    ]


def display_summary(portfolio):
    """Print the summary table and return the total investment."""
    total = sum(item["value"] for item in portfolio)

    print("\n" + "=" * LINE_WIDTH)
    print("STOCK PORTFOLIO SUMMARY".center(LINE_WIDTH))
    print("=" * LINE_WIDTH)

    print(
        f"{'STOCK':<{COL_STOCK}}{'QUANTITY':>{COL_QTY}}"
        f"{'PRICE':>{COL_PRICE}}{'VALUE':>{COL_VALUE}}"
    )
    print("-" * LINE_WIDTH)

    for item in portfolio:
        print(
            f"{item['stock']:<{COL_STOCK}}"
            f"{item['quantity']:>{COL_QTY}}"
            f"{money(item['price']):>{COL_PRICE}}"
            f"{money(item['value']):>{COL_VALUE}}"
        )

    print("-" * LINE_WIDTH)
    # Same widths as the table, so the total lines up with the VALUE column
    label_width = COL_STOCK + COL_QTY
    print(
        f"{'TOTAL INVESTMENT:':<{label_width}}"
        f"{money(total):>{LINE_WIDTH - label_width}}"
    )
    print("=" * LINE_WIDTH)

    return total


def get_unique_filename(extension):
    """Return stock_portfolio_N.<extension> with the first unused N."""
    counter = 1
    filename = f"stock_portfolio_{counter}.{extension}"

    # Never overwrite a report the user saved earlier
    while os.path.exists(filename):
        counter += 1
        filename = f"stock_portfolio_{counter}.{extension}"

    return filename


def display_file_location(filename):
    """Tell the user exactly where the saved file is."""
    full_path = os.path.abspath(filename)

    print("\nReport saved successfully!")
    print("File name:", os.path.basename(full_path))
    print("Folder location:", os.path.dirname(full_path))
    print("Full file path:", full_path)


def format_txt_report(portfolio, total):
    """Build the text report as one string, with columns sized to the data."""
    headers = ["STOCK", "QUANTITY", "PRICE", "VALUE"]
    rows = [
        [
            item["stock"],
            str(item["quantity"]),
            money(item["price"]),
            money(item["value"]),
        ]
        for item in portfolio
    ]

    widths = [
        max(len(headers[i]), *(len(row[i]) for row in rows))
        for i in range(4)
    ]
    separator = "-+-".join("-" * width for width in widths)

    def line(cells):
        return (
            f"{cells[0]:<{widths[0]}} | {cells[1]:>{widths[1]}} | "
            f"{cells[2]:>{widths[2]}} | {cells[3]:>{widths[3]}}"
        )

    lines = [
        "STOCK PORTFOLIO REPORT",
        "=" * len(separator),
        "",
        line(headers),
        separator,
        *(line(row) for row in rows),
        separator,
        "",
        f"Total Investment: {money(total)}",
    ]
    return "\n".join(lines) + "\n"


def save_to_txt(portfolio, total):
    """Save the portfolio as a readable text report."""
    filename = get_unique_filename("txt")

    with open(filename, "w", encoding="utf-8") as file:
        file.write(format_txt_report(portfolio, total))

    display_file_location(filename)


def save_to_csv(portfolio, total):
    """Save the portfolio as a CSV file that opens as a table in Excel."""
    filename = get_unique_filename("csv")

    # newline="" stops the csv module adding blank lines on Windows
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price (INR)", "Value (INR)"])

        for item in portfolio:
            writer.writerow([
                item["stock"],
                item["quantity"],
                f"{item['price']:.2f}",
                f"{item['value']:.2f}",
            ])

        writer.writerow([])
        writer.writerow(["TOTAL INVESTMENT", "", "", f"{total:.2f}"])

    display_file_location(filename)


def main():
    print("\nWELCOME TO STOCK PORTFOLIO TRACKER")

    portfolio = add_stocks()
    total = display_summary(portfolio)

    if not ask_yes_no("\nWould you like to save your portfolio? (yes/no): "):
        print("Portfolio was not saved.")
        return

    if ask_file_format() == "txt":
        save_to_txt(portfolio, total)
    else:
        save_to_csv(portfolio, total)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or Ctrl+D: exit cleanly instead of showing a traceback
        print("\n\nProgram interrupted. Session ended safely.")
