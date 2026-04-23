import json
from bill import Bill
from analyzer import total_spent, category_summary, unique_categories, top_categories, large_expenses, detect_anomalies

def load_bills_from_csv(path):
    bills = []
    with open(path, "r") as f:
        next(f)
        for line in f:
            parts = [x.strip() for x in line.strip().split(",")]
            if len(parts) != 4:
                continue # Skip invalid lines

            date, category, amount, desc = parts
            bills.append(Bill(date, category, amount, desc))

    return bills

def save_report(bills, path):
    report = {
        "total_spent": total_spent(bills),
        "category_summary": category_summary(bills),
        "categories": list(unique_categories(bills)),
        "anomalies": [
            {
                "date": b.date,
                "category": b.category,
                "amount": b.amount,
                "description": b.description
            }
            for b in detect_anomalies(bills)
        ]
    }

    with open(path, "w") as f:
        json.dump(report, f, indent=4)

    print("Detailed report saved.")
        