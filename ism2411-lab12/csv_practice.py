#Reflection
#1. Compared with building an ETL pipeline in Excel, Python makes it easy to repeat the same steps for reading, filtering, and exporting data without manual clicks or the chance of accidentally changing raw cells. Python also works well with large datasets, custom logic, and automated pipelines. Excel is better suited for quick visual checks, one-off formatting, and interactive pivot-table analysis.
#2. An order-processing or nightly billing job could benefit from an append-mode log file that records the run time and the totals or counts processed each time it runs. Append mode ('a') is the right choice because it keeps earlier entries instead of replacing them.

import csv
from datetime import datetime
from pathlib import Path
DATA_DIR = Path("data")
SALES_CSV = DATA_DIR / "sales.csv"
CLEANED_CSV = DATA_DIR / "cleaned.csv"
RUN_LOG = DATA_DIR / "run_log.txt"


def main() -> None:
    # Exercise 1 & 2
    print("--- Exercise 2: Raw rows ---")
    with open(SALES_CSV, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

    # Exercise 3
    print("\n--- Exercise 3: Header and data rows ---")
    with open(SALES_CSV, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        header = next(reader)
        print("Header:", header)
        for row in reader:
            print(row)

    # Exercise 4
    print("\n--- Exercise 4: Line totals & overall revenue ---")
    total_revenue = 0.0
    total_rows = 0
    with open(SALES_CSV, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            if not row:
                continue
            total_rows += 1
            product = row[0].strip()
            price = float(row[1])
            quantity = int(float(row[2]))
            line_total = price * quantity
            total_revenue += line_total
            print(f"{product}: {quantity} units x ${price:.2f} = ${line_total:.2f}")

    print(f"Overall Total Revenue: ${total_revenue:.2f}")

    # Exercise 5
    print("\n--- Exercise 5: Filter & write data/cleaned.csv ---")
    qualifying_rows = 0
    with open(SALES_CSV, mode="r", newline="", encoding="utf-8") as infile, open(
        CLEANED_CSV, mode="w", newline="", encoding="utf-8"
    ) as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        next(reader)  # Skip input header
        writer.writerow(["Product", "Price", "Qty", "Total"])

        for row in reader:
            if not row:
                continue
            product = row[0].strip()
            price = float(row[1])
            quantity = int(float(row[2]))
            line_total = price * quantity
            if line_total > 100:
                writer.writerow([product, f"{price:.2f}", quantity, f"{line_total:.2f}"])
                qualifying_rows += 1

    print(f"Wrote {qualifying_rows} qualifying rows out of {total_rows} original rows to {CLEANED_CSV}.")

    # Exercise 6
    # Prefer csv.DictReader when column names are clear and order might shift;
    # prefer csv.reader when working with positional data or headerless files.
    print("\n--- Exercise 6: csv.DictReader totals ---")
    dict_total_revenue = 0.0
    with open(SALES_CSV, mode="r", newline="", encoding="utf-8") as file:
        dict_reader = csv.DictReader(file)
        for row in dict_reader:
            price = float(row["price"])
            quantity = int(float(row["quantity"]))
            dict_total_revenue += price * quantity

    print(f"DictReader Total Revenue: ${dict_total_revenue:.2f} (matches Exercise 4: {abs(dict_total_revenue - total_revenue) < 1e-9})")

    # Exercise 7
    print("\n--- Exercise 7: Sales summary by product ---")
    product_totals: dict[str, float] = {}
    with open(SALES_CSV, mode="r", newline="", encoding="utf-8") as file:
        dict_reader = csv.DictReader(file)
        for row in dict_reader:
            product = row["product"].strip()
            line_total = float(row["price"]) * int(float(row["quantity"]))
            product_totals[product] = product_totals.get(product, 0.0) + line_total

    for product_name in sorted(product_totals):
        print(f"{product_name}: ${product_totals[product_name]:.2f}")

    # Exercise 8
    print("\n--- Exercise 8: Append mode log ---")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} | Total Revenue: ${total_revenue:.2f}\n"
    with open(RUN_LOG, mode="a", encoding="utf-8") as log_file:
        log_file.write(log_entry)

    print(f"Appended log entry to {RUN_LOG}: {log_entry.strip()}")


if __name__ == "__main__":
    main()