import csv
from pathlib import Path


csv_path = Path(__file__).with_name("inventory_data.csv")
products_to_reorder = []
invalid_stock_levels = []
invalid_reorder_thresholds = []

with csv_path.open(newline="", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    for row in reader:
        product_id = row.get("product_id") or "(unknown product)"
        category = row.get("category") or "(unknown category)"
        product_label = f"{product_id} ({category})"
        stock_text = (row.get("stock_level") or "").strip()
        threshold_text = (row.get("reorder_threshold") or "").strip()

        if not stock_text:
            invalid_stock_levels.append(f"{product_label}: missing stock_level")
            continue

        if stock_text.casefold() == "out of stock":
            stock_level = 0
        else:
            try:
                stock_level = int(stock_text)
            except ValueError:
                invalid_stock_levels.append(
                    f"{product_label}: invalid stock_level {stock_text!r}"
                )
                continue

        try:
            reorder_threshold = int(threshold_text)
        except ValueError:
            invalid_reorder_thresholds.append(
                f"{product_label}: invalid reorder_threshold {threshold_text!r}"
            )
            continue

        if stock_level < reorder_threshold:
            products_to_reorder.append(product_label)

print("Products needing reordering:")
for product_id in products_to_reorder:
    print(product_id)

print("\nMissing or invalid stock levels:")
for issue in invalid_stock_levels:
    print(issue)

if invalid_reorder_thresholds:
    print("\nMissing or invalid reorder thresholds:")
    for issue in invalid_reorder_thresholds:
        print(issue)