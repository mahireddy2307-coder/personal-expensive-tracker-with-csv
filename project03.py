import csv
import os
from datetime import date

file_name = "expenses.csv"

# Create file if not exists
if not os.path.exists(file_name):
    with open(file_name, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Category", "Description", "Amount"])

while True:
    print("\n--- Personal Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total by Category")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        d = input("Date (YYYY-MM-DD) [Enter for today]: ")
        if d == "":
            d = str(date.today())
        category = input("Category (Food/Travel/Books/Other): ")
        desc = input("Description: ")
        amount = float(input("Amount: "))

        with open(file_name, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([d, category, desc, amount])
        print("Saved!")

    elif choice == "2":
        with open(file_name, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)

    elif choice == "3":
        total = {}
        with open(file_name, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cat = row["Category"]
                total[cat] = total.get(cat, 0) + float(row["Amount"])
        print("\nCategory-wise Total:")
        for cat, amt in total.items():
            print(cat, ":", amt)

    elif choice == "4":
        break

    else:
        print("Invalid choice")