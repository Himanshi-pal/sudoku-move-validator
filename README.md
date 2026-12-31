# 🧩 Sudoku Move Validator

**A small Sudoku puzzle, expressed as propositional logic.**

## 🎮 Try the app

[![Open the live app](https://img.shields.io/badge/Live%20demo-Open%20app-FF4B4B?style=for-the-badge)](https://sudoku-move-validator.streamlit.app/)

| 🧩 Grid | 🧠 Propositions | 📜 CNF clauses |
|:---:|:---:|:---:|
| **4 × 4** | **64** | **400** |

## 🔎 What it checks

Enter digits **1–4** in the grid and run validation. Blank cells are allowed.

- No repeated digit in a row
- No repeated digit in a column
- No repeated digit in a 2×2 subgrid
- Only one digit in each filled cell

A **Consistent** result means no contradiction was found among the digits you entered. It does not prove that the puzzle can be completed or has a unique solution. The app checks the generated clauses directly in Python; it does not use an external SAT solver or solve the puzzle.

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

![Python 3](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

## 📁 Project files

- `app.py` — Streamlit interface, CNF generation, and validation logic
- `requirements.txt` — Python dependency
