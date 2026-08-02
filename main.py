"""
main.py
-------
Entry point for the Expense Tracker CLI application.

This module is responsible ONLY for the user interface: displaying the
menu, reading input, and calling into `ExpenseManager` for business
logic. Keeping UI and logic separate makes the codebase easier to read,
test, and extend.

Run with:
    python main.py
"""

from pathlib import Path

from expense_manager import ExpenseManager
import utils

DATA_FILE = Path(__file__).parent / "data" / "expenses.json"


# ----------------------------------------------------------------------
# Menu action handlers
# ----------------------------------------------------------------------

def handle_add_expense(manager: ExpenseManager) -> None:
    utils.print_header("➕  Add Expense")

    title = utils.get_non_empty_string("Expense Title: ")
    amount = utils.get_valid_amount("Amount: ")
    category = utils.get_valid_category("Select Category (number or name): ")

    new_expense = manager.add_expense(title, amount, category)
    utils.print_success(
        f"Expense #{new_expense['id']} added successfully "
        f"({utils.format_currency(new_expense['amount'])})."
    )


def handle_view_expenses(manager: ExpenseManager) -> None:
    utils.print_header("📄  All Expenses")
    expenses = manager.get_all_expenses()
    utils.print_table(expenses)

    if expenses:
        print("-" * 66)
        print(f"Total records: {len(expenses)}")


def handle_delete_expense(manager: ExpenseManager) -> None:
    utils.print_header("🗑️   Delete Expense")

    if not manager.get_all_expenses():
        utils.print_warning("There are no expenses to delete.")
        return

    utils.print_table(manager.get_all_expenses())
    expense_id = utils.get_valid_id("\nEnter the ID of the expense to delete: ")

    expense = manager.find_expense_by_id(expense_id)
    if expense is None:
        utils.print_error(f"No expense found with ID {expense_id}.")
        return

    print(
        f"\nYou are about to delete: '{expense['title']}' "
        f"({utils.format_currency(expense['amount'])}, {expense['category']})"
    )
    if utils.confirm_action("Are you sure you want to delete this expense?"):
        manager.delete_expense(expense_id)
        utils.print_success("Expense deleted successfully.")
    else:
        utils.print_info("Deletion cancelled.")


def handle_search_by_category(manager: ExpenseManager) -> None:
    utils.print_header("🔍  Search by Category")

    category = utils.get_valid_category("Select Category to search (number or name): ")
    results = manager.search_by_category(category)

    if not results:
        utils.print_warning(f"No expenses found in category '{category}'.")
        return

    utils.print_table(results)
    total = round(sum(expense["amount"] for expense in results), 2)
    print("-" * 66)
    print(f"Total for {category}: {utils.format_currency(total)}")


def handle_summary_by_category(manager: ExpenseManager) -> None:
    utils.print_header("📊  Summary by Category")

    summary = manager.get_summary_by_category()
    if not summary:
        utils.print_warning("No expenses recorded yet.")
        return

    # Sort categories by total spent, highest first, for a more useful summary.
    for category, total in sorted(summary.items(), key=lambda item: item[1], reverse=True):
        print(f"  {category:<15}{utils.format_currency(total)}")

    print("-" * 46)
    grand_total = round(sum(summary.values()), 2)
    print(f"  {'Grand Total':<15}{utils.format_currency(grand_total)}")


def handle_total_expenses(manager: ExpenseManager) -> None:
    utils.print_header("💰  Total Expenses")
    total = manager.get_total_expenses()
    print(f"  {utils.format_currency(total)}  across {len(manager.expenses)} expense(s).")


# ----------------------------------------------------------------------
# Main menu loop
# ----------------------------------------------------------------------

MENU_ACTIONS = {
    "1": handle_add_expense,
    "2": handle_view_expenses,
    "3": handle_delete_expense,
    "4": handle_search_by_category,
    "5": handle_summary_by_category,
    "6": handle_total_expenses,
}


def print_menu() -> None:
    print(f"\n{utils.DIVIDER}")
    print("  Expense Tracker")
    print(utils.DIVIDER)
    print("  1. Add Expense")
    print("  2. View Expenses")
    print("  3. Delete Expense")
    print("  4. Search by Category")
    print("  5. Summary by Category")
    print("  6. Total Expenses")
    print("  7. Exit")
    print(utils.DIVIDER)


def main() -> None:
    manager = ExpenseManager(DATA_FILE)

    print(utils.DIVIDER)
    print("   Welcome to the Command-Line Expense Tracker")
    print(utils.DIVIDER)

    while True:
        try:
            print_menu()
            choice = input("Choose an option (1-7): ").strip()

            if choice == "7":
                if utils.confirm_action("Are you sure you want to exit?"):
                    print("\n👋  Thank you for using Expense Tracker. Goodbye!")
                    break
                continue

            action = MENU_ACTIONS.get(choice)
            if action is None:
                utils.print_error("Invalid option. Please choose a number between 1 and 7.")
                continue

            action(manager)

        except KeyboardInterrupt:
            print("\n")
            utils.print_warning("Interrupted by user.")
            if utils.confirm_action("Do you want to exit the application?"):
                print("\n👋  Goodbye!")
                break
        except Exception as error:  # noqa: BLE001 - top-level safety net
            # This is the application's last line of defense: no matter
            # what goes wrong, the program should never crash outright.
            utils.print_error(f"An unexpected error occurred: {error}")


if __name__ == "__main__":
    main()
