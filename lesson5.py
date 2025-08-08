import csv

FILENAME = "accounting_by_category.csv"

# Step 1: Create the file if it doesn't exist
def initialize_file():
    try:
        with open(FILENAME, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Income", "Expenses", "Profit"])
    except FileExistsError:
        pass

# Step 2: Add a new entry with category
def add_entry():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Room / F&B / Expense / Other): ").strip()
    income = float(input("Enter income: "))
    expenses = float(input("Enter expenses: "))
    profit = income - expenses

    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, income, expenses, profit])

    print("✅ Entry added.\n")

# Step 3: View all entries
def view_all():
    print("\n📊 All Financial Records:\n")
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))
    print()

# Step 4: Filter by category and summarize
def filter_by_category():
    category = input("Enter category to filter by: ").strip()
    total_income = 0
    total_expenses = 0
    total_profit = 0

    print(f"\n📂 Records for Category: {category}\n")
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            if row[1].lower() == category.lower():
                income = float(row[2])
                expense = float(row[3])
                profit = float(row[4])
                print(f"{row[0]} | Income: ${income} | Expenses: ${expense} | Profit: ${profit}")
                total_income += income
                total_expenses += expense
                total_profit += profit

    print("\n📈 Summary:")
    print(f"Total Income: ${total_income}")
    print(f"Total Expenses: ${total_expenses}")
    print(f"Total Profit: ${total_profit}\n")



from datetime import datetime
from collections import defaultdict

def generate_monthly_report():
    print("\n📅 Monthly Summary Report:\n")
    monthly_data = defaultdict(lambda: {"income": 0, "expenses": 0, "profit": 0})

    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # skip header

        for row in reader:
            date_str = row[0]  # e.g. 2025-01-15
            income = float(row[2])
            expenses = float(row[3])
            profit = float(row[4])

            # Extract month name like "January 2025"
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            month_key = date_obj.strftime("%B %Y")

            # Add to totals
            monthly_data[month_key]["income"] += income
            monthly_data[month_key]["expenses"] += expenses
            monthly_data[month_key]["profit"] += profit

    # Print the summary
    for month in sorted(monthly_data.keys()):
        data = monthly_data[month]
        print(f"{month}: Income = ${data['income']} | Expenses = ${data['expenses']} | Profit = ${data['profit']}")
    print()

def run_app():
    initialize_file()

    while True:
        print("📋 Hospitality Accounting System")
        print("1. Add new entry")
        print("2. View all entries")
        print("3. View by category")
        print("4. View monthly summary")   # ✅ NEW OPTION
        print("5. Exit")                   # ✅ Moved Exit to option 5

        choice = input("Select an option: ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_all()
        elif choice == "3":
            filter_by_category()
        elif choice == "4":
            generate_monthly_report()     # ✅ Call the new function
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid option. Try again.\n")
