import csv

FILENAME = "accounting_data.csv"

# Step 1: Create file with headers if not exists
def initialize_file():
    try:
        with open(FILENAME, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Income", "Expenses", "Profit"])
    except FileExistsError:
        pass  # File already exists

# Step 2: Add a new entry
def add_entry():
    date = input("Enter date (e.g. 2025-01-15): ")
    income = float(input("Enter income: "))
    expenses = float(input("Enter expenses: "))
    profit = income - expenses

    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, income, expenses, profit])
    print("✅ Entry added.\n")

# Step 3: View all entries
def view_entries():
    print("\n📊 Financial Records:\n")
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))
    print()

# Step 4: Run the menu
def run_app():
    initialize_file()

    while True:
        print("📋 Hospitality Accounting System")
        print("1. Add new entry")
        print("2. View all entries")
        print("3. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid option. Try again.\n")

# Run the app
run_app()
