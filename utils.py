"""
utils.py
--------
Reusable helper functions for the Expense Tracker application.

This module keeps presentation/formatting/validation logic separate
from the core business logic in `expense_manager.py`, following the
principle of separation of concerns.
"""

import os
from typing import List, Set

# --------------------------------------------------------------------
# Constants
# --------------------------------------------------------------------

# Using a set here because categories must be a collection of unique,
# unordered values -- a perfect real-world use case for Python's `set`.
VALID_CATEGORIES: Set[str] = {
    "Food",
    "Transport",
    "Shopping",
    "Education",
    "Bills",
    "Entertainment",
    "Health",
    "Other",
}

CURRENCY_SYMBOL = "PKR"

DIVIDER = "=" * 46


# --------------------------------------------------------------------
# Screen / message helpers
# --------------------------------------------------------------------

def clear_screen() -> None:
    """Clear the terminal screen (cross-platform)."""
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title: str) -> None:
    """Print a consistent, professional section header."""
    print(f"\n{DIVIDER}")
    print(f"  {title}")
    print(f"{DIVIDER}")


def print_success(message: str) -> None:
    print(f"✅  {message}")


def print_error(message: str) -> None:
    print(f"❌  {message}")


def print_warning(message: str) -> None:
    print(f"⚠️   {message}")


def print_info(message: str) -> None:
    print(f"ℹ️   {message}")


# --------------------------------------------------------------------
# Formatting helpers
# --------------------------------------------------------------------

def format_currency(amount: float) -> str:
    """Format a numeric amount as a currency string, e.g. 'PKR 1,250.00'."""
    return f"{CURRENCY_SYMBOL} {amount:,.2f}"


def print_table(rows: List[dict]) -> None:
    """
    Print a list of expense dictionaries as a clean, aligned table.

    Each dict is expected to contain: id, title, category, amount, date.
    """
    if not rows:
        print_warning("No expenses to display.")
        return

    id_w, title_w, cat_w, amt_w, date_w = 6, 20, 14, 14, 12

    header = (
        f"{'ID':<{id_w}}{'Title':<{title_w}}{'Category':<{cat_w}}"
        f"{'Amount':<{amt_w}}{'Date':<{date_w}}"
    )
    print(header)
    print("-" * len(header))

    for row in rows:
        title = str(row["title"])[:title_w - 1]
        category = str(row["category"])[:cat_w - 1]
        amount_str = format_currency(row["amount"])
        print(
            f"{row['id']:<{id_w}}{title:<{title_w}}{category:<{cat_w}}"
            f"{amount_str:<{amt_w}}{row['date']:<{date_w}}"
        )


# --------------------------------------------------------------------
# Input validation helpers
# --------------------------------------------------------------------

def get_non_empty_string(prompt: str) -> str:
    """Keep prompting until the user enters a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print_error("This field cannot be empty. Please try again.")


def get_valid_amount(prompt: str) -> float:
    """Keep prompting until the user enters a valid positive number."""
    while True:
        raw_value = input(prompt).strip()
        try:
            amount = float(raw_value)
            if amount <= 0:
                print_error("Amount must be greater than zero.")
                continue
            return amount
        except ValueError:
            print_error("Invalid amount. Please enter a numeric value (e.g. 250 or 99.50).")


def get_valid_category(prompt: str) -> str:
    """
    Show the list of valid categories and keep prompting until the
    user selects one (case-insensitive match).
    """
    categories_list = sorted(VALID_CATEGORIES)
    print("\nAvailable Categories:")
    for index, category in enumerate(categories_list, start=1):
        print(f"  {index}. {category}")

    while True:
        raw_value = input(prompt).strip()

        # Allow selection either by number or by typing the category name.
        if raw_value.isdigit():
            choice_index = int(raw_value) - 1
            if 0 <= choice_index < len(categories_list):
                return categories_list[choice_index]
            print_error("Invalid category number. Please try again.")
            continue

        for category in categories_list:
            if raw_value.lower() == category.lower():
                return category

        print_error("Invalid category. Please choose from the list above.")


def get_valid_id(prompt: str) -> int:
    """Keep prompting until the user enters a valid integer ID."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return int(raw_value)
        except ValueError:
            print_error("Invalid ID. Please enter a whole number.")


def confirm_action(prompt: str) -> bool:
    """Ask a yes/no question and return True only for an explicit 'y'."""
    answer = input(f"{prompt} (y/n): ").strip().lower()
    return answer in {"y", "yes"}
