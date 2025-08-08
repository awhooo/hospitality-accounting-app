# daily income and expense
daily_income = [400, 350, 500, 200, 380, 420, 390, 410, 430, 450,400, 350, 500, 200, 380, 420, 390, 410, 430, 450]
daily_expense = [150, 170, 200, 120, 160, 180, 170, 175, 190, 200,150, 170, 200, 120, 160, 180, 170, 175, 190, 200]
def calculate_profit(income, expense):
    return income - expense
print("📅 January Financial Report\n")
total_profit = 0
for day in range(len(daily_income)):
    profit = calculate_profit(daily_income[day], daily_expense[day])
    print(f"Day {day + 1}: Profit = ${profit}")
    total_profit += profit

print("\n📈 Total Profit for January:", f"${total_profit}"")