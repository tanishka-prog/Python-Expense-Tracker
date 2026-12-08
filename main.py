import csv

def load_expenses(path):

    with open(path, 'r') as file:

        reader = csv.DictReader(file)

        expenses = []

        for row in reader:

            row['amount'] = float(row['amount'])

            expenses.append(row)

    return expenses


def total_spent(expenses):

    total = 0

    for expense in expenses:

        total += expense['amount']

    return total

def totals_by_category(expenses):

    totals = {}

    for expense in expenses:

        category = expense['category']

        amount = expense['amount']

        totals[category] = totals.get(category, 0) + amount

    return totals

def biggest_expense(expenses):

    biggest = max(
        expenses,
        key=lambda expense: expense['amount']
    )

    return biggest

def show_expenses(expenses):

    print(f"{'DATE':<12} {'CATEGORY':<15} {'DESCRIPTION':<20} {'AMOUNT':>10}")

    print("-" * 60)

    for expense in expenses:

        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<15} "
            f"{expense['description']:<20} "
            f"{expense['amount']:>10.2f}"
        )

def main():

    expenses = load_expenses('data/expenses.csv')

    while True:

        print("\n===== EXPENSE TRACKER =====")

        print("1. Show All Expenses")
        print("2. Total Spent")
        print("3. Totals By Category")
        print("4. Biggest Expense")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == '1':

            show_expenses(expenses)

        elif choice == '2':

            print("Total Expenses:", total_spent(expenses))

        elif choice == '3':

            totals = totals_by_category(expenses)

            for category, amount in totals.items():

                print(f'{category:<15} {amount:>8.2f}')

        elif choice == '4':

            print("Biggest Expense:")
            print(biggest_expense(expenses))

        elif choice == '5':

            print("Thank you for using Expense Tracker!")
            break

        else:

            print("Invalid choice. Please try again.")


data = load_expenses('data/expenses.csv')

print("All Expenses:")
print(data)

print("Total Expenses:")
print(total_spent(data))

print("Category Wise Expenses:")

category_totals = totals_by_category(data)

for category, amount in category_totals.items():

    print(f'{category:<15} {amount:>8.2f}')

print("\nBiggest Expense:")

biggest = biggest_expense(data)

print(biggest)

print("\nAll Expenses in Table Format:")

show_expenses(data)

if __name__ == '__main__':
    main()