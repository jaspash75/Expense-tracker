#Expense Tracker Project

expenses = [] #list of expenses
print("Welcome to the Expense Tracker!")

while True:
    print("=====MENU=====")
    print("\nOptions:")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. View Spending by Category")
    print("5. Exit")

    choice = input("Please Enter your choice (1/2/3/4/5): ")

#Add Expense
    if choice == "1":
        date = input("Enter the date of the expense (DD-MM-YYYY):   ")
        category = input("Enter the category of the expense:  (Food, Travel, Makeup, Books, etc.)")
        description = input("Enter a brief description of the expense: ")
        amount = float(input("Enter the expense amount:  "))
        if amount < 0:
           print("Amount cannot be negative.")
           continue

        expense ={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        print("\nExpense added successfully!")

# 2. View All Expenses 

    elif choice == "2":
        if len(expenses) == 0:
            print("\n No expenses recorded yet.")
        else:
            print("\n====Expense List====")
            count = 1
            for e in expenses:
                print(f"Expense {count} -> {e['date']}, {e['category']}, {e['description']}, ${e['amount']:.2f}")
                count += 1

# 3. View Total Spending
    elif choice == "3":
        total = 0
        for e in expenses:
            total += e['amount']
        print(f"\nTotal Spending: ${total:.2f}")

# 4. View Spending by Category
    elif choice == "4":
        if len(expenses) == 0:
            print("\n No expenses recorded yet.")
        else:
            summary ={}
            for e in expenses:
                cat = e['category']
                if cat in summary:
                    summary[cat] += e['amount']
                else:
                    summary[cat] = e['amount']
            print("\n====Spending by Category====")
            for cat, total in summary.items():
                print(f"{cat}: ${total:.2f}")
# 5. Exit
    elif choice == "5":
        print("\nThank you for using the Expense Tracker! Bye!")
        break
    else:
        print("\nInvalid choice. Please try again.")