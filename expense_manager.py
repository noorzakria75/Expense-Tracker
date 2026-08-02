"""
expense_manager.py
-------------------
Core business logic for the Expense Tracker application.

The `ExpenseManager` class is responsible for:
    * Loading expenses from the JSON data file
    * Saving expenses back to the JSON data file
    * Adding, viewing, deleting, searching and summarizing expenses

Keeping this logic in its own class (separate from `main.py`, which
handles user interaction) follows the single-responsibility principle
and makes the code easier to test, extend, and maintain.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


class ExpenseManager:
    """Manages loading, saving, and manipulating expense records."""

    def __init__(self, data_file: Path) -> None:
        self.data_file: Path = data_file
        self.expenses: List[Dict] = []
        self.load_expenses()

    # ----------------------------------------------------------------
    # File handling / JSON persistence
    # ----------------------------------------------------------------

    def load_expenses(self) -> None:
        """
        Load expenses from the JSON file into memory.

        Handles the case where the file is missing, empty, or contains
        invalid JSON -- the app should never crash on startup because
        of a data file problem.
        """
        try:
            if not self.data_file.exists():
                # Make sure the parent "data" folder exists, then start
                # with an empty list -- the file will be created on save.
                self.data_file.parent.mkdir(parents=True, exist_ok=True)
                self.expenses = []
                return

            with self.data_file.open("r", encoding="utf-8") as file:
                content = file.read().strip()
                self.expenses = json.loads(content) if content else []

        except json.JSONDecodeError:
            print("⚠️   Warning: expenses.json was corrupted or unreadable. "
                  "Starting with an empty expense list.")
            self.expenses = []
        except OSError as error:
            print(f"⚠️   Warning: could not read data file ({error}). "
                  "Starting with an empty expense list.")
            self.expenses = []

    def save_expenses(self) -> bool:
        """
        Save the current in-memory expenses list to the JSON file.

        Returns True on success, False if saving failed for any reason.
        """
        try:
            self.data_file.parent.mkdir(parents=True, exist_ok=True)
            with self.data_file.open("w", encoding="utf-8") as file:
                json.dump(self.expenses, file, indent=4)
            return True
        except OSError as error:
            print(f"❌  Error: could not save data ({error}).")
            return False

    # ----------------------------------------------------------------
    # Core operations
    # ----------------------------------------------------------------

    def _generate_next_id(self) -> int:
        """Generate the next unique expense ID (max existing ID + 1)."""
        if not self.expenses:
            return 1
        existing_ids = [expense["id"] for expense in self.expenses]
        return max(existing_ids) + 1

    def add_expense(self, title: str, amount: float, category: str) -> Dict:
        """Create a new expense record, store it, and persist to disk."""
        new_expense = {
            "id": self._generate_next_id(),
            "title": title,
            "amount": round(amount, 2),
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d"),
        }
        self.expenses.append(new_expense)
        self.save_expenses()
        return new_expense

    def get_all_expenses(self) -> List[Dict]:
        """Return all expenses, sorted by ID."""
        return sorted(self.expenses, key=lambda expense: expense["id"])

    def find_expense_by_id(self, expense_id: int) -> Optional[Dict]:
        """Return a single expense matching the given ID, or None."""
        for expense in self.expenses:
            if expense["id"] == expense_id:
                return expense
        return None

    def delete_expense(self, expense_id: int) -> bool:
        """
        Delete the expense with the given ID.

        Returns True if an expense was found and deleted, False otherwise.
        """
        expense = self.find_expense_by_id(expense_id)
        if expense is None:
            return False

        self.expenses.remove(expense)
        self.save_expenses()
        return True

    def get_total_expenses(self) -> float:
        """Calculate and return the sum of all expense amounts."""
        return round(sum(expense["amount"] for expense in self.expenses), 2)

    def search_by_category(self, category: str) -> List[Dict]:
        """Return all expenses that match the given category (case-insensitive)."""
        matches = [
            expense for expense in self.expenses
            if expense["category"].lower() == category.lower()
        ]
        return sorted(matches, key=lambda expense: expense["id"])

    def get_summary_by_category(self) -> Dict[str, float]:
        """
        Group expenses by category and return a dictionary mapping
        each category to its total amount.
        """
        summary: Dict[str, float] = {}
        for expense in self.expenses:
            category = expense["category"]
            summary[category] = round(summary.get(category, 0) + expense["amount"], 2)
        return summary
