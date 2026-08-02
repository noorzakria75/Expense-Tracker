# 💸 Expense Tracker (CLI)

A clean, professional **Command-Line Expense Tracker** built in pure Python. It lets you add, view, search, summarize, and delete daily expenses — all persisted locally in a JSON file, with no external dependencies or database required.

This project was built as a portfolio piece to demonstrate solid Python fundamentals, clean project architecture, and a polished command-line user experience.

---

## 📖 Project Overview

Managing daily expenses shouldn't require a spreadsheet. This CLI tool provides a fast, distraction-free way to log spending, categorize it, and get instant summaries — directly from the terminal.

The codebase is intentionally split into three focused modules (`main.py`, `expense_manager.py`, `utils.py`) to keep **business logic**, **data persistence**, and **user interface** cleanly separated — a pattern used in real-world production applications.

---

## ✨ Features

- ➕ **Add Expense** — record a title, amount, and category (date is stamped automatically)
- 📄 **View Expenses** — clean, aligned table view of every recorded expense
- 🗑️ **Delete Expense** — remove a record by ID, with a confirmation step
- 🔍 **Search by Category** — filter expenses and see the category subtotal
- 📊 **Summary by Category** — grouped totals across every category, highest spend first
- 💰 **Total Expenses** — running grand total across all records
- 💾 **Automatic JSON persistence** — data loads on startup and saves after every change
- 🛡️ **Robust input validation & error handling** — the app is designed to never crash, even on bad input, a missing file, or corrupted JSON

---

## 🛠️ Technologies Used

- **Python 3** (Standard Library only)
  - `json` — reading/writing the data file
  - `os` — cross-platform screen clearing
  - `datetime` — auto-generating expense dates
  - `pathlib` — safe, OS-independent file paths
  - `typing` — type hints for readability and maintainability
- No external packages, frameworks, or databases

---

## 📁 Folder Structure

```
Expense-Tracker/
│
├── main.py               # CLI entry point — menu & user interaction
├── expense_manager.py     # Business logic — ExpenseManager class
├── utils.py               # Input validation, formatting, UI helpers
│
├── data/
│   └── expenses.json      # Local JSON "database" of expenses
│
├── screenshots/            # App screenshots for this README
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/Expense-Tracker.git
cd Expense-Tracker
```

### 2. Create a virtual environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

This project only uses the Python Standard Library, so there is nothing external to install — but `requirements.txt` is included for a standard, professional workflow:

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python main.py
```

---

## 🎮 Usage

On launch, you'll see the main menu:

```
==============================================
  Expense Tracker
==============================================
  1. Add Expense
  2. View Expenses
  3. Delete Expense
  4. Search by Category
  5. Summary by Category
  6. Total Expenses
  7. Exit
==============================================
```

Simply enter the number of the action you'd like to perform and follow the on-screen prompts. All changes are saved automatically to `data/expenses.json`.

**Example — Summary by Category:**
```
  Food           PKR 6,500.00
  Shopping       PKR 9,000.00
  Transport      PKR 2,200.00
----------------------------------------------
  Grand Total    PKR 17,700.00
```

---

## 🖼️ Screenshots

_Add screenshots of the running application here._

| Main Menu | Add Expense | Summary View |
|-----------|-------------|--------------|
| ![Main Menu](screenshots/main_menu.png) | ![Add Expense](screenshots/add_expense.png) | ![Summary](screenshots/summary.png) |

---

## 🧭 Future Improvements

- [ ] Edit existing expenses
- [ ] Filter expenses by date range
- [ ] Export summaries to CSV or PDF
- [ ] Monthly/yearly spending reports and trends
- [ ] Budget limits with warning alerts
- [ ] Optional migration to SQLite for larger datasets
- [ ] Unit tests with `pytest`

---

## 🎓 Learning Outcomes

Building this project reinforced core Python concepts, including:

- Structuring a multi-file Python application with clear separation of concerns
- Reading, writing, and safely handling JSON files
- Defensive programming with `try`/`except` (including `KeyboardInterrupt` and `JSONDecodeError`)
- Working with `list`, `dict`, and `set` data structures for real use cases
- Writing reusable, well-documented functions with type hints
- Designing a clean, user-friendly command-line interface

---

## 👤 Author

**Syed Noor Zakria**
Software Engineering Student, COMSATS University Islamabad (Wah Campus)
📧 noorzakria2@gmail.com

---

## 📄 License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT) — free to use, modify, and distribute.
