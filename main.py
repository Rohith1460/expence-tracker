import sys
from datetime import datetime
from tracker import ExpenseTracker
from utils import get_valid_amount, get_valid_date, display_table

# Configure UTF-8 output encoding for Windows console compatibility
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Main program loop
def main():
    tracker = ExpenseTracker()

    while True:
        print("\n=== PERSONAL EXPENSE TRACKER ===")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. View Summary Metrics")
        print("7. Exit & Save Data")

        choice = input("Choose option (1-7): ").strip()

        if choice == "1":
            title = input("Enter Expense Title: ").strip()
            while title == "":
                print("--> [ERROR]: Title cannot be empty. Please enter a title.")
                title = input("Enter Expense Title: ").strip()
                
            amount = get_valid_amount("Enter Expense Amount: ")
            category = input("Enter Expense Category: ").strip()
            while category == "":
                print("--> [ERROR]: Category cannot be empty. Please enter a category.")
                category = input("Enter Expense Category: ").strip()
                
            date = get_valid_date("Enter Expense Date (DD-MM-YYYY) or leave blank for today: ")

            generated_id = tracker.add_expense(title, amount, category, date)
            print(f"Success: New record securely appended! [Generated ID: {generated_id}]")

        elif choice == "2":
            print("\n--- ALL RECORDED EXPENSES ---")
            display_table(tracker.expenses)

        elif choice == "3":
            try:
                exp_id = int(input("Enter Expense ID to search: ").strip())
                exp = tracker.search_expense(exp_id)
                if exp:
                    print("\n--- RECORD FOUND ---")
                    display_table([exp])
                else:
                    print(f"--> [ERROR]: Expense with ID {exp_id} not found.")
            except ValueError:
                print("--> [ERROR]: Invalid ID. Please enter a numerical ID.")

        elif choice == "4":
            try:
                exp_id = int(input("Enter Expense ID to update: ").strip())
                exp = tracker.search_expense(exp_id)
                if exp:
                    print(f"Updating Expense ID {exp.id}: (Leave blank to keep existing value)")
                    
                    new_title = input(f"Enter New Title [{exp.title}]: ").strip()
                    if new_title != "":
                        exp.title = new_title

                    new_amount_input = input(f"Enter New Amount [{exp.amount}]: ").strip()
                    if new_amount_input != "":
                        while True:
                            try:
                                val = float(new_amount_input)
                                if val <= 0:
                                    print("--> [ERROR]: Invalid monetary value. Please enter a valid numerical decimal amount.")
                                    new_amount_input = input("Enter New Amount: ").strip()
                                else:
                                    exp.amount = val
                                    break
                            except ValueError:
                                print("--> [ERROR]: Invalid monetary value. Please enter a valid numerical decimal amount.")
                                new_amount_input = input("Enter New Amount: ").strip()

                    new_category = input(f"Enter New Category [{exp.category}]: ").strip()
                    if new_category != "":
                        exp.category = new_category

                    new_date_input = input(f"Enter New Date (DD-MM-YYYY) [{exp.date}]: ").strip()
                    if new_date_input != "":
                        while True:
                            try:
                                parsed_date = datetime.strptime(new_date_input, "%d-%m-%Y")
                                exp.date = parsed_date.strftime("%d-%m-%Y")
                                break
                            except ValueError:
                                print("--> [ERROR]: Invalid date format. Please enter date in DD-MM-YYYY format.")
                                new_date_input = input("Enter New Date (DD-MM-YYYY): ").strip()

                    print("Success: Expense record updated successfully!")
                else:
                    print(f"--> [ERROR]: Expense with ID {exp_id} not found.")
            except ValueError:
                print("--> [ERROR]: Invalid ID. Please enter a numerical ID.")

        elif choice == "5":
            try:
                exp_id = int(input("Enter Expense ID to delete: ").strip())
                if tracker.delete_expense(exp_id):
                    print(f"Success: Expense record {exp_id} deleted successfully!")
                else:
                    print(f"--> [ERROR]: Expense with ID {exp_id} not found.")
            except ValueError:
                print("--> [ERROR]: Invalid ID. Please enter a numerical ID.")

        elif choice == "6":
            print("\n=================== FINANCIAL TELEMETRY DASHBOARD ===================")
            print("--- COMPREHENSIVE STATUS SUMMARY ---")
            
            total_amount = 0.0
            categories = {}

            for exp in tracker.expenses:
                total_amount += exp.amount
                cat = exp.category.capitalize()
                if cat in categories:
                    categories[cat] += exp.amount
                else:
                    categories[cat] = exp.amount

            print(f"Grand Combined Total Expenditures : ₹{total_amount:,.2f}")
            print(f"Total Active Unique Tracked Items : {len(tracker.expenses)} Records")
            print("--- DYNAMIC CATEGORY-WISE BREAKDOWN ---")
            
            if not categories:
                print("No category spending records available.")
            else:
                for cat_name, cat_total in categories.items():
                    print(f"{cat_name:<16} : ₹{cat_total:,.2f}")
                    
            print("=====================================================================")

        elif choice == "7":
            tracker.save_to_csv()
            print("Data saved successfully. Goodbye!")
            break

        else:
            print("--> [ERROR]: Invalid option. Please select a number from 1 to 7.")

if __name__ == "__main__":
    main()
