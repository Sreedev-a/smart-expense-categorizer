# Ledgerly — Smart Expense Categorizer

A local-first expense tracker that recognizes everyday transaction descriptions, assigns explainable categories, and turns spending history into useful monthly insights.

## Overview

Ledgerly was built for people who want lightweight personal analytics without linking a bank account or sending transaction data to a cloud service. It accepts quick entries such as `Uber 320`, suggests a category, and persists records in a local SQLite database.

## Features

- Keyword-based automatic categorization across eight spending groups
- Editable category suggestion before saving
- Local SQLite persistence with parameterized queries
- Monthly totals, transaction count, daily average, and category chart
- Filterable expense history
- Validated CSV import, full-history export, and downloadable template
- Helpful empty states and responsive premium dark interface

## Demo

Run the dashboard locally using the commands below. No hosted deployment is currently claimed.

## Tech Stack

Python, Streamlit, pandas, SQLite, pytest

## Project Structure

```text
.
├── app.py              # Streamlit dashboard
├── core.py             # Parsing and categorization rules
├── storage.py          # SQLite and CSV persistence
├── tests/test_core.py  # Core behavior tests
├── requirements.txt
└── LICENSE
```

## How It Works

```mermaid
flowchart LR
  A[Quick entry or CSV] --> B[Validate and parse]
  B --> C[Keyword category scoring]
  C --> D[User confirmation]
  D --> E[(Local SQLite)]
  E --> F[Monthly analytics]
  E --> G[CSV export]
```

The categorizer tokenizes a description and scores its overlap with readable category dictionaries. The strongest category is suggested; unmatched descriptions become `Other`. Users always retain control before an entry is saved.

## Installation

```bash
git clone https://github.com/Sreedev-a/smart-expense-categorizer.git
cd smart-expense-categorizer
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
streamlit run app.py
```

Enter a description followed by an amount, confirm the suggested category, and save. The database is created automatically at `data/expenses.db` and is intentionally ignored by Git.

## Example

```text
Uber 320            → Travel
Starbucks 250       → Food
Amazon 1499         → Shopping
Electricity bill 1800 → Utilities
```

CSV files must include `spent_on`, `description`, `amount`, and `category` columns.

## Architecture

The interface, domain logic, and persistence code are separated into small modules. `core.py` contains pure, testable categorization behavior; `storage.py` owns database boundaries; `app.py` coordinates user interaction and charts.

## Limitations

- Rule-based categorization may require manual correction for unfamiliar merchants.
- Currency formatting defaults to Indian rupees.
- Data is local to the machine running Streamlit and is not synchronized.

## Future Improvements

- Custom categories and merchant rules
- Recurring-expense detection and budgets
- Multi-currency formatting
- Optional encrypted backups

## Contributing

Fork the repository, create a focused feature branch, include tests for behavior changes, and open a pull request.

## License

Licensed under the MIT License. See `LICENSE`.

## Author

Sreedev A — [@Sreedev-a](https://github.com/Sreedev-a)
