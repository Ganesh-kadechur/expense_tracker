import csv

class Expense:
    def __init__(self,date,amount, category):
        self.date = date
        self.amount = amount
        self.category = category


class Tracker:
    def __init__(self):
            self.expenses = []



    def addExpense(self,expense):
            self.expenses.append(expense)
            with open("expenses.csv","a",newline="") as file:
                writer = csv.writer(file)
                writer.writerow([expense.date, expense.amount, expense.category])

    def loadExpenses(self):
        try:
            with open("expenses.csv", "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if len(row) == 3:
                        date, amount, category = row
                        self.expenses.append(Expense(date, float(amount), category))
        except FileNotFoundError:
            pass

    def deleteExpense(self, expense):
        if expense in self.expenses:
            self.expenses.remove(expense)

            with open("expenses.csv", "w", newline="") as file:
                writer = csv.writer(file)
                for exp in self.expenses:
                    writer.writerow([exp.date, exp.amount, exp.category])

    def viewExpense(self,):
        for expense in self.expenses:
            print(f"date: {expense.date}"
                  f" amount: {expense.amount}"
                  f" category: {expense.category}")

    def totalSpent(self):
        total = sum(exp.amount for exp in self.expenses)
        print(f"Total spent: ₹{total}")


def show_menu():
    print("\n=== Expense Tracker ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Delete Expense")
    print("4. show Total spent")
    print("5. Exit")
    choice = input("Choose an option (1-5): ")
    return choice


def main():
    tracker = Tracker() # creation of the object called tracker
    tracker.loadExpenses()


    while True:
        choice = show_menu()

        if choice == "1":
            date = input("enter the date: ")
            amount = float(input("enter the amount: "))
            category = input("enter the category: ")
            expense = Expense(date,amount,category)
            tracker.addExpense(expense)

        elif choice == "3":
            if not tracker.expenses:
                print("No expenses to delete.")
            else:
                for index, expense in enumerate(tracker.expenses):
                    print(f"{index}. {expense.date} - {expense.amount} - {expense.category}")

                try:
                    to_delete = int(input("Enter the index of the expense to delete: "))
                    if 0 <= to_delete < len(tracker.expenses):
                        tracker.deleteExpense(tracker.expenses[to_delete])
                        print("Expense deleted.")
                    else:
                        print("Invalid index.")
                except ValueError:
                    print("Please enter a valid number.")
        elif choice == "2":
            tracker.viewExpense()

        elif choice == "4":
            tracker.totalSpent()


        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

main()







