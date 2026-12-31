# Sudoku Move Validator

An interactive 4×4 Sudoku validator built with Streamlit. It models Sudoku rules as propositional logic, converts them into conjunctive normal form (CNF), and checks whether the entered digits create a logical contradiction.

## Try it

**[Open the deployed Sudoku Move Validator](https://sudoku-move-validator.streamlit.app/)**

## What it checks

- Each filled cell contains a digit from 1 to 4.
- A digit does not repeat in a row or column.
- A digit does not repeat in a 2×2 subgrid.
- Blank cells are allowed, so you can check a partially completed puzzle.

The app reports whether the current board is **consistent** with these constraints. It does not solve the puzzle or check whether it has a unique solution.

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

## How the logic works

The grid has 64 propositional atoms, one for each possible digit in each of the 16 cells: `P(row, column, digit)`. The app generates CNF clauses for cell completeness and uniqueness, row and column uniqueness, and 2×2 subgrid uniqueness. When you validate the board, the entered digits become a partial truth assignment; the clauses are checked for contradictions.

## Tech

- Python
- Streamlit
- Propositional logic and CNF

## Project files

- `app.py` — Streamlit interface and validation logic
- `requirements.txt` — Python dependency
