
expenses = []

choice = "yes"

while choice == "yes":

    amount = int(input("Enter expense amount: "))
    categories = input("Enter category: ")

    expense = {
        "amount": amount,
        "category": categories
    }

    expenses.append(expense)

    choice = input("Add another expense? Yes or No: ").lower()

print("\nAll Expenses:")
print(expenses)   
