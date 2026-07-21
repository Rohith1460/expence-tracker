import csv
import os
from expense import Expense

# ExpenseTracker manager class to handle list of expenses and file operations
class ExpenseTracker:
    def __init__(self, filename="expenses.csv"):
        self.filename = filename
        self.expenses = []
        self.load_from_csv()

    # Load expenses from CSV file
    def load_from_csv(self):
        if not os.path.exists(self.filename):
            return
        
        try:
            with open(self.filename, mode='r', newline='', encoding='utf-8') as file:
                reader = csv.reader(file)
                header = next(reader, None)  # Skip header row
                if header:
                    for row in reader:
                        if len(row) == 5:
                            exp_id = int(row[0])
                            title = row[1]
                            amount = float(row[2])
                            category = row[3]
                            date = row[4]
                            expense = Expense(exp_id, title, amount, category, date)
                            self.expenses.append(expense)
        except Exception:
            pass

    # Save all expenses to CSV file
    def save_to_csv(self):
        with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Title", "Amount", "Category", "Date"])
            for exp in self.expenses:
                writer.writerow([exp.id, exp.title, exp.amount, exp.category, exp.date])

    # Generate unique ID starting from 101
    def get_next_id(self):
        if not self.expenses:
            return 101
        max_id = 100
        for exp in self.expenses:
            if exp.id > max_id:
                max_id = exp.id
        return max_id + 1

    # Add new expense to memory
    def add_expense(self, title, amount, category, date):
        new_id = self.get_next_id()
        expense = Expense(new_id, title, amount, category, date)
        self.expenses.append(expense)
        return new_id

    # Get expense by ID
    def search_expense(self, exp_id):
        for exp in self.expenses:
            if exp.id == exp_id:
                return exp
        return None

    # Delete expense by ID
    def delete_expense(self, exp_id):
        exp = self.search_expense(exp_id)
        if exp:
            self.expenses.remove(exp)
            return True
        return False
