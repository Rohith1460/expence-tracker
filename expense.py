# Expense class to store individual transaction details
class Expense:
    def __init__(self, exp_id, title, amount, category, date):
        self.id = exp_id
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date
