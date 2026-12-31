# 🧩 Sudoku Move Validator

**A small Sudoku puzzle, expressed as propositional logic.**

[![Open the live app](https://img.shields.io/badge/▶%20PLAY%20THE%20PUZZLE-Launch%20Streamlit-FF4B4B?style=for-the-badge)](https://sudoku-move-validator.streamlit.app/)

[![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)

> Enter a move, run the check, and see whether it fits the rules.

| 🧩 Grid | 🧠 Propositions | 📜 CNF clauses |
|:---:|:---:|:---:|
| **4 × 4** | **64** | **400** |

## 🎮 Try the app

Open the [live Sudoku Move Validator](https://sudoku-move-validator.streamlit.app/) and enter digits **1–4** in the grid. Leave cells blank to check a partial board, then click **Run Propositional Logic Validation**.

## 🔎 What it checks

- No repeated digit in a row
- No repeated digit in a column
- No repeated digit in a 2×2 subgrid
- Only one digit in each filled cell

A **Consistent** result means no contradiction was found among the digits you entered. It does not prove that the puzzle can be completed or has a unique solution. The app checks the generated clauses directly in Python; it does not use an external SAT solver or solve the puzzle.

## 🧩 Example board

Here’s one valid completed 4×4 board:

| 1 | 2 | 3 | 4 |
|:--:|:--:|:--:|:--:|
| 3 | 4 | 1 | 2 |
| 2 | 1 | 4 | 3 |
| 4 | 3 | 2 | 1 |

## 🧠 How the logic works

Each possible digit in each cell is represented by a Boolean proposition, `P(row, column, digit)`. For a 4×4 grid, that gives **64 propositional atoms**.

The app generates **400 CNF clauses** for cell completeness and uniqueness, row uniqueness, column uniqueness, and 2×2 subgrid uniqueness. Pairwise exclusions use negative literals, following De Morgan’s law.

When a digit is entered, its proposition is set to true and the other digit propositions for that cell are set to false. The evaluator scans the clauses and reports a contradiction if an entered assignment violates a constraint.

## 💻 Run locally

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

## 🛠️ Tech

- Python 3
- Streamlit
- Propositional logic and CNF

## 📁 Project files

- `app.py` — Streamlit interface, CNF generation, and validation logic
- `requirements.txt` — Python dependency
