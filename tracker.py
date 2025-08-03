from datetime import datetime
import csv
import os

class Transaction:
    def __init__(self, date, trans_type, category, amount):
        self.date = date
        self.type = trans_type
        self.category = category
        self.amount = amount

    def __str__(self):
        return f"{self.date} | {self.type} | {self.category} | {self.amount:.2f}"


class ExpenseTracker:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def view_transactions(self):
        if not self.transactions:
            print("No transactions to show.")
            return

        print("\n--- All Transactions ---")
        for t in self.transactions:
            print(t)

    def view_summary(self):
        income = sum(t.amount for t in self.transactions if t.type == "income")
        expense = sum(t.amount for t in self.transactions if t.type == "expense")
        balance = income - expense

        print("\n--- Summary ---")
        print(f"Total Income : ${income:.2f}")
        print(f"Total Expense: ${expense:.2f}")
        print(f"Balance      : ${balance:.2f}")

    def save_file(self):
        file_name = "finance.csv"
        write_header = not os.path.exists(file_name) or os.stat(file_name).st_size == 0

        try:
            with open(file_name, mode="a", newline="") as file:
                writer = csv.writer(file)
                if write_header:
                    writer.writerow(["Date", "Transaction Type", "Category", "Amount"])
                for t in self.transactions:
                    writer.writerow([t.date, t.type, t.category, t.amount])
            print("✅ Transactions saved successfully.")
            self.transactions.clear()  # Clear after saving to avoid duplicate saves
        except Exception as e:
            print(f"❌ Error saving file: {e}")

    def load_file(self):
        self.transactions = []
        file_name = "finance.csv"

        if not os.path.exists(file_name):
            print("❌ File not found.")
            return

        try:
            with open(file_name, mode="r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    date = datetime.strptime(row["Date"], "%Y-%m-%d").date()
                    trans_type = row["Transaction Type"]
                    category = row["Category"]
                    amount = float(row["Amount"])
                    transaction = Transaction(date, trans_type, category, amount)
                    self.transactions.append(transaction)
            print("✅ Data loaded successfully.")
        except Exception as e:
            print(f"❌ Error loading file: {e}")


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Transaction")
        print("2. View All Transactions")
        print("3. Show Summary")
        print("4. Save to File")
        print("5. Load from File")
        print("6. Exit")

        try:
            option = int(input("Choose an option: "))
        except ValueError:
            print("❌ Invalid input. Please enter a number.")
            continue

        if option == 1:
            # Date input
            while True:
                date_input = input("Date (YYYY-MM-DD): ")
                try:
                    date_type = datetime.strptime(date_input.strip(), "%Y-%m-%d").date()
                    break
                except ValueError:
                    print("❌ Invalid date format. Try again.")

            # Type input
            while True:
                trans_type = input("Type (income/expense): ").lower()
                if trans_type in ["income", "expense"]:
                    break
                print("❌ Please enter either 'income' or 'expense'.")

            # Category input
            categories = ["food", "grocery", "transport", "entertainment", "bills", "others"]
            if trans_type == "expense":
                while True:
                    category = input(f"Category {categories}: ").lower()
                    if category in categories:
                        break
                    print("❌ Invalid category. Choose from the list.")
            else:
                category = input("Enter income category: ").lower()

            # Amount input
            while True:
                try:
                    amount = float(input("Amount: "))
                    if amount <= 0:
                        print("❌ Amount must be greater than 0.")
                    else:
                        break
                except ValueError:
                    print("❌ Invalid amount. Please enter a number.")

            transaction = Transaction(date_type, trans_type, category, amount)
            tracker.add_transaction(transaction)
            print("✅ Transaction added successfully.")

        elif option == 2:
            tracker.view_transactions()

        elif option == 3:
            tracker.view_summary()

        elif option == 4:
            tracker.save_file()

        elif option == 5:
            tracker.load_file()

        elif option == 6:
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid option. Please choose between 1 and 6.")


if __name__ == "__main__":
    main()
