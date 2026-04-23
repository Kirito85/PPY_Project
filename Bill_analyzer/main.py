from storage import load_bills_from_csv, save_report
from analyzer import *
from utils import log_action
from exceptions import InvalidBillFormat



@log_action
def load_data():
    global bills
    try:
        bills = []
        bills = load_bills_from_csv("data/bills.csv")
        print(f"Bills loaded successfully. {len(bills)}")
    except Exception as e:
        print("Error loading file:", e)

def show_summary():
    if not bills:
        print("No bills loaded.")
        return
    
    print("Total spent:", total_spent(bills))
    print("By category:", category_summary(bills))
    print("Categories:", unique_categories(bills))
    print("Top category:", top_categories(bills))

def show_anomalies():
    if not bills:
        print("No data loaded!")
        return
    
    anomalies = list(large_expenses(bills, 150))
    print("Anomalies:")
    for a in anomalies:
        print(a)

def save():
    report = {
        "total": total_spent(bills),
        "categories": category_summary(bills)
    }
    save_report(report, "data/report.json")
    print("Report saved.")

def menu():
    while True:
        print("\n1. Load bills")
        print("2. Show summary")
        print("3. Show anomalies")
        print("4. Save report")
        print("5. Show all bills sorted by amount")
        print("6. Show monthly trend")
        print("7. Exit")

        choice = input("Choose: ")

        if choice == "1":
            load_data()
        elif choice == "2":
            show_summary()
        elif choice == "3":
            show_anomalies()
        elif choice == "4":
            save_report(bills, "data/report.json")
        elif choice == "5":
            for b in sort_by_amount(bills):
                print(b)
        elif choice == "6":
            print_monthly_trend(bills)
        elif choice == "7":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()