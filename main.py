expenses = [
    {
        "title": "Food",
        "amount": 150000,
        "category": "Daily"
    },
    {
        "title": "Transport",
        "amount": 80000,
        "category": "Daily"
    },
    {
        "title": "Internet",
        "amount": 250000,
        "category": "Bills"
    },
    {
        "title": "Clothes",
        "amount": 500000,
        "category": "Shopping"
    }
]

def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total

def show_expenses(expenses):
    for expense in expenses:
        print(
            f"{expense['title']:<12} | "
            f"{expense['amount']:>8} | "
            f"{expense['category']}"
        )

def calculate_category_total(expenses, category):
    total = 0

    for expense in expenses:
        if expense['category'] == category:
            total +=  expense['amount']

    return total

def find_largest_expense(expenses):
    largest = expenses[0]

    for expense in expenses:
        if expense['amount'] > largest['amount']:
            largest = expense

    return largest

print("Total:", calculate_total(expenses))

show_expenses(expenses)

print("Daily Total:", calculate_category_total(expenses, "Daily"))

print("Largest Expense:", find_largest_expense(expenses))