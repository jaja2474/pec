print("="*50)
print (" ~~ Personal Expenses Calculator ~~ ")
print("="*50)

budget = float(input("Enter your starting budget: ₱"))

expense_name = []
expense_amount = []
total_expense = 0

while True:

    print("--------------------------------")

    print("[1] Add Expense")
    print("[2] View Expenses")
    print("[3] View Balance")
    print("[4] Delete Expense")
    print("[5] Edit Expense")
    print("[6] Add/Edit Budget")
    print("[7] Exit")

    while True:
        try:
            choice = int(input("Enter your choice: "))
            break

        except ValueError:
            print("Invalid input, Please enter a number of your choice below")

    choices = [1,2,3,4,5,6,7]

    if choice in choices:
        if choice == 1:

            while True:
                try:
                    amount = float(input("Enter expense amount: ₱"))
                    break
                except ValueError:
                    print("Invalid input, Please eneter a number: ")

            if 0 < amount <= budget - total_expense:

                while True:
                    name = input("Enter expense name: ").strip().lower()

                    if name:
                        break
                    else:
                        print("Expense name cannot be empty. Try again.")

                expense_amount.append(amount)
                total_expense += amount
                expense_name.append(name)
                print("Expense added successfully!")

            else:
                print("Invalid amount or insufficient balance!")
            
        elif choice == 2:
            if len(expense_name) == 0:
                
                print("="*50)
                print("No expenses recorded yet.")

            else:
                print("========== YOUR EXPENSES ==========")

                for i in range(len(expense_name)):
                    print(f"{i + 1}. {expense_name[i]} - ₱{expense_amount[i]:.2f}") 
    
                print(f"Total Expenses: ₱{total_expense:.2f}")

        elif choice == 3:
            print("========== YOUR BALANCE ==========")
            print(f"Starting Budget: ₱{budget:.2f}")
            print(f"Total Expenses: ₱{total_expense:.2f}")
            print(f"Remaining Balance: ₱{budget - total_expense:.2f}")

        elif choice == 4:
            if len(expense_name) == 0:
                print("No expenses to delete.")

            else:
                print("========== YOUR EXPENSES ==========")

                for i in range(len(expense_name)):
                    print(f"{i + 1}. {expense_name[i]} - ₱{expense_amount[i]:.2f}")

                while True:
                    try:
                        expense_delete = int((input("Enter expense number to delete: ")))

                        if expense_delete >= 1 and expense_delete <= len(expense_name):
                            break
                        else:
                            print("Invalid choice, Please enter a number of your choice in the list below.")
                            continue

                    except ValueError:
                        print("Invalid input, Please enter a number of your choice in the list below.")


                if 1 <= expense_delete <= len(expense_name):

                    index = expense_delete - 1

                    deleted_name = expense_name.pop(index)
                    deleted_amount = expense_amount.pop(index)

                    total_expense -= deleted_amount

                    print(f"'{deleted_name}' in your expenses deleted successfully!")

                else:
                    print("Invalid expense number.")

        elif choice == 5:

                if len(expense_name) == 0:
                    print("No expenses to edit.")
                    continue

                else:
                    print("========== YOUR EXPENSES ==========")

                    for i in range(len(expense_name)):
                        print(f"{i + 1}. {expense_name[i]} - ₱{expense_amount[i]:.2f}") 
                    print(f"Total Expenses: ₱{total_expense:.2f}")

                    while True:
                        try:
                            expense_number = int(input("Enter expense number to edit: "))
                            break

                        except ValueError:
                            print("Invalid input, Please put your new amount.")
                            continue

                    if expense_number >= 1 and expense_number <= len(expense_name):
                        index = expense_number - 1
                        old_amount = expense_amount[index]

                        while True:
                            
                            new_expense_name = input("Enter new expense name: ").strip().lower()

                            if new_expense_name:
                                break

                            else:
                                print("Expense name cannot be empty.")
                                continue

                        while True:
                            try:
                                new_expense_amount = float(input ("Enter new amount: ₱"))
                                break

                            except ValueError:
                                print("Invalid input, Please put your new amount.")
                                continue

                    else:
                        print("No recorded expenses.")
                        continue

                    available_balance = budget - (total_expense - old_amount)
                    new_total_expenses = total_expense - old_amount + new_expense_amount

                    if 0 < new_expense_amount <= available_balance:
                        expense_name[index] = new_expense_name
                        expense_amount[index] = new_expense_amount
                        total_expense = total_expense - old_amount + new_expense_amount

                        print(f"\"{expense_name[index]}\" in your list is addedd successfully!")
                        print(f"Your new total expenses is: ₱{new_total_expenses:.2f}")

                    else:
                         print("Invalid amount or insufficient balance!")

        elif choice == 6:
            print("--------------------------------")
            print(" [1] Add Budget")
            print(" [2] Edit Budget")

            choices = [1,2]

            choice = int(input("Enter your choice: "))

            if choice == 1:
                while True:
                    new_budget = float(input("Enter the amount to add to your budget: ₱ "))
                    if new_budget > 0:

                        budget = budget + new_budget
                        print("Your entered amount has been added to your budget.")
                        break

                    else:
                        print("Please enter an amount greater than zero.")
                        continue

            else:
                edit_budget = float(input("Enter the amount to edit your budget ₱ ")) 
                if edit_budget >= total_expense:
                    budget = edit_budget
                    print("Your budget amount has been edited.")
                    continue

                else:
                    print("Your budget cannot be lower than your total expenses.")
 
        else:
            print("Thank you for using Personal Expense Calculator!")
            break
    else:
        print("="*9)
        print("Invalid choice, Try again.")
        print("="*9)