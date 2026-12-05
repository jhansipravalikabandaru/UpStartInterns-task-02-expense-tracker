
import csv
from datetime import datetime
from collections import defaultdict

# Store expense records
expenses = [
    {"date": "2026-12-01", "category": "Food", "amount": 250},
    {"date": "2026-12-02", "category": "Travel", "amount": 100},
    {"date": "2026-12-03", "category": "Shopping", "amount": 500},
    {"date": "2026-12-04", "category": "Food", "amount": 150}
]

# Validate expenses
valid_expenses = []

for expense in expenses:
    try:
        datetime.strptime(expense["date"], "%Y-%m-%d")

        if not expense["category"].strip():
            raise ValueError("Category cannot be empty")

        if not isinstance(expense["amount"], (int, float)):
            raise ValueError("Amount must be numeric")

        if expense["amount"] <= 0:
            raise ValueError("Amount must be greater than zero")

        valid_expenses.append(expense)

    except ValueError as error:
        print("Invalid expense:", error)

# Create CSV file
filename = "expenses.csv"

with open(filename, "w", newline="", encoding="utf-8") as file:
    fieldnames = ["date", "category", "amount"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(valid_expenses)

# Calculate category-wise totals
category_totals = defaultdict(float)

for expense in valid_expenses:
    category_totals[expense["category"]] += expense["amount"]

# Display expenses
print("===== EXPENSE TRACKER =====")

print("\nRecorded Expenses:")

for expense in valid_expenses:
    print(
        "Date:", expense["date"],
        "| Category:", expense["category"],
        "| Amount:", expense["amount"]
    )

# Display totals
print("\n===== CATEGORY-WISE TOTALS =====")

for category, total in category_totals.items():
    print(category, ":", total)

# Calculate overall spending
total_amount = sum(
    expense["amount"] for expense in valid_expenses
)

print("\nTotal Expenses:", len(valid_expenses))
print("Overall Spending:", total_amount)

print("\nExpenses successfully saved to", filename)


