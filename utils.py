from datetime import datetime

# Function to get valid float amount from user
def get_valid_amount(prompt):
    while True:
        user_input = input(prompt).strip()
        try:
            val = float(user_input)
            if val <= 0:
                print("--> [ERROR]: Invalid monetary value. Please enter a valid numerical decimal amount.")
            else:
                return val
        except ValueError:
            print("--> [ERROR]: Invalid monetary value. Please enter a valid numerical decimal amount.")

# Function to get valid date in DD-MM-YYYY format or fallback to today
def get_valid_date(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input == "":
            today_str = datetime.now().strftime("%d-%m-%Y")
            print(f"--> [SYSTEM]: Blank detected. Auto-assigned current timestamp date: {today_str}")
            return today_str
        
        try:
            parsed_date = datetime.strptime(user_input, "%d-%m-%Y")
            return parsed_date.strftime("%d-%m-%Y")
        except ValueError:
            print("--> [ERROR]: Invalid date format. Please enter date in DD-MM-YYYY format.")

# Function to display expenses in tabular format
def display_table(expense_list):
    if not expense_list:
        print("No expenses recorded yet.")
        return
    
    print("=" * 80)
    print(f"{'ID':<6} {'Title':<28} {'Amount':<14} {'Category':<16} {'Date':<12}")
    print("=" * 80)
    for exp in expense_list:
        amount_str = f"₹{exp.amount:,.2f}"
        print(f"{exp.id:<6} {exp.title:<28} {amount_str:<14} {exp.category:<16} {exp.date:<12}")
    print("=" * 80)
