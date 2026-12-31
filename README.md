# Sudoku Move Validator

An interactive 4×4 Sudoku validator built with Python and Streamlit. The project models Sudoku rules with propositional logic, expresses them as conjunctive normal form (CNF), and checks entered digits for rule conflicts.

## Try it

**[Open the deployed Sudoku Move Validator](https://sudoku-move-validator.streamlit.app/)**

## What it checks

Enter digits 1–4 in the grid and run validation. The app checks that:

- A digit is not repeated in a row.
- A digit is not repeated in a column.
- A digit is not repeated in a 2×2 subgrid.
- Each filled cell has only one digit.

Blank cells are allowed, so you can validate a partially filled grid. A **Consistent** result means no contradiction was found among the entered values. It does not prove that the puzzle can be completed or has a unique solution. The app checks the generated clauses directly in Python; it does not use an external SAT solver or solve the puzzle.

## Logic model

Each possible digit in each cell is represented by a Boolean proposition, `P(row, column, digit)`. For a 4×4 grid, this gives **64 propositional atoms**. The app generates **400 CNF clauses** covering cell completeness and uniqueness, row uniqueness, column uniqueness, and 2×2 subgrid uniqueness. Pairwise exclusions use negative literals, following De Morgan’s law.

When you enter a digit, the corresponding proposition is set to true and the other digit propositions for that cell are set to false. The evaluator scans the clauses and reports a contradiction when an entered assignment violates a constraint.

## Run locally

You’ll need Python and pip.

```bash
git clone https://github.com/Himanshi-pal/sudoku-move-validator.git
cd sudoku-move-validator
python -m venv .venv
```

Activate the virtual environment:

- **Windows PowerShell:** `.venv\Scripts\Activate.ps1`
- **macOS/Linux:** `source .venv/bin/activate`

Install the dependency and start the app:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will print a local URL to open in your browser.

## Tech

- Python 3
- Streamlit
- Propositional logic and CNF

## Project files

- `app.py` — Streamlit interface, CNF generation, and validation logic
- `requirements.txt` — Python dependency
