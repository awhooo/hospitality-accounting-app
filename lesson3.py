import csv

# Sample daily data
daily_income = [400, 350, 500, 200, 380, 420, 390, 410, 430, 450]
daily_expenses = [150, 170, 200, 120, 160, 180, 170, 175, 190, 200]

# Step 1: Save data to CSV
with open('january_report.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Day", "Income", "Expenses", "Profit"])  # header row

    for day in range(len(daily_income)):
        profit = daily_income[day] - daily_expenses[day]
        writer.writerow([day + 1, daily_income[day], daily_expenses[day], profit])

print("✅ Data saved to january_report.csv")

# Step 2: Read data back and show it
print("\n📊 January Financial Report (from file):\n")

with open('january_report.csv', mode='r') as file:
    reader = csv.reader(file)
    next(reader)  # skip header
    for row in reader:
        print(f"Day {row[0]}: Income = ${row[1]}, Expenses = ${row[2]}, Profit = ${row[3]}")
