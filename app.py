import streamlit as st

# Page Config
st.set_page_config(page_title="Sudoku Propositional Logic Validator", page_icon="🧮", layout="centered")

st.title("🧮 Discrete Math: Propositional Logic Sudoku Validator")
st.markdown("""
*An interactive application demonstrating how Sudoku constraints are modeled as **Constraint Satisfaction Problems (CSP)**, 
translated into **Conjunctive Normal Form (CNF)** using **De Morgan's Laws**, and evaluated via Boolean Satisfiability.*
""")

# --- 1. PROPOSITIONAL LOGIC ENGINE (4x4 Grid) ---
# Grid size N = 4
N = 4

def get_var(r, c, val):
    """Maps row, col, val (1-indexed) to a unique proposition ID."""
    return (r - 1) * 16 + (c - 1) * 4 + val

def generate_base_cnf_rules():
    """Generates all baseline CNF rules for a 4x4 Sudoku grid."""
    clauses = []
    
    # Rule 1: Cell Completeness (At least one number per cell)
    for r in range(1, 5):
        for c in range(1, 5):
            clauses.append([get_var(r, c, val) for val in range(1, 5)])
            
    # Rule 2: Cell Uniqueness (At most one number per cell using De Morgan's equivalence)
    for r in range(1, 5):
        for c in range(1, 5):
            for v1 in range(1, 5):
                for v2 in range(v1 + 1, 5):
                    # Equivalent to ¬P(r,c,v1) ∨ ¬P(r,c,v2)
                    clauses.append([-get_var(r, c, v1), -get_var(r, c, v2)])
                    
    # Rule 3: Row Uniqueness (No repeating numbers in any row)
    for r in range(1, 5):
        for val in range(1, 5):
            for c1 in range(1, 5):
                for c2 in range(c1 + 1, 5):
                    clauses.append([-get_var(r, c1, val), -get_var(r, c2, val)])
                    
    # Rule 4: Column Uniqueness (No repeating numbers in any column)
    for c in range(1, 5):
        for val in range(1, 5):
            for r1 in range(1, 5):
                for r2 in range(r1 + 1, 5):
                    clauses.append([-get_var(r1, c, val), -get_var(r2, c, val)])
                    
    # Rule 5: 2x2 Subgrid Uniqueness
    subgrids = [(1,1), (1,3), (3,1), (3,3)]
    for sr, sc in subgrids:
        for val in range(1, 5):
            cells = []
            for dr in range(2):
                for dc in range(2):
                    cells.append(get_var(sr + dr, sc + dc, val))
            # Generate pairwise exclusions for subgrid
            for i in range(len(cells)):
                for j in range(i + 1, len(cells)):
                    clauses.append([-cells[i], -cells[j]])
                    
    return clauses

def evaluate_cnf(clauses, assignment):
    """
    Evaluates whether the CNF formula is satisfied given a partial or full truth assignment.
    Returns (True/False, explanation_string)
    """
    for clause in clauses:
        clause_satisfied = False
        for lit in clause:
            var = abs(lit)
            val = assignment.get(var, None)
            if val is None:
                # Unassigned variable means clause is still open/pending
                clause_satisfied = True
                break
            # If literal matches assignment sign
            if (lit > 0 and val == True) or (lit < 0 and val == False):
                clause_satisfied = True
                break
        if not clause_satisfied:
            return False, f"Contradiction found in clause: {clause}"
    return True, "All active constraints satisfied!"

# --- 2. FRONTEND UI ---
st.subheader("Interactive 4×4 Sudoku Grid")
st.markdown("Enter digits **1 to 4** into the grid below. Leave cells blank if empty.")

# Initialize board state in session
if "board" not in st.session_state:
    st.session_state.board = [[0, 0, 0, 0] for _ in range(4)]

# Render input grid
col1, col2, col3, col4 = st.columns(4)
new_board = []

for r in range(4):
    row_vals = []
    for c in range(4):
        with [col1, col2, col3, col4][c]:
            val = st.text_input(
                f"R{r+1}C{c+1}", 
                value=str(st.session_state.board[r][c]) if st.session_state.board[r][c] != 0 else "", 
                key=f"cell_{r}_{c}",
                max_chars=1
            )
            if val.isdigit() and 1 <= int(val) <= 4:
                row_vals.append(int(val))
            else:
                row_vals.append(0)
    new_board.append(row_vals)

st.session_state.board = new_board

# --- 3. VALIDATION ACTION ---
if st.button("🔍 Run Propositional Logic Validation", type="primary"):
    with st.spinner("Compiling rules into Conjunctive Normal Form (CNF)..."):
        base_clauses = generate_base_cnf_rules()
        
        # Build assignment dictionary from current board
        assignment = {}
        for r in range(1, 5):
            for c in range(1, 5):
                val = st.session_state.board[r-1][c-1]
                if val != 0:
                    # Set the chosen proposition to True, others in that cell to False
                    for v in range(1, 5):
                        var_id = get_var(r, c, v)
                        assignment[var_id] = (v == val)

        # Evaluate formula
        is_valid, message = evaluate_cnf(base_clauses, assignment)
        
        st.divider()
        st.subheader("Logical Evaluation Result")
        
        # Mathematical metrics display
        m1, m2, m3 = st.columns(3)
        m1.metric("Propositional Atoms ($P$)", "64")
        m2.metric("CNF Clauses Generated", len(base_clauses))
        m3.metric("Logical Status", "Consistent" if is_valid else "Contradiction")
        
        if is_valid:
            st.success("✅ **VALID STATE:** The current grid configuration satisfies all propositional constraints without any logical contradictions.")
        else:
            st.error(f"❌ **CONSTRAINT VIOLATION:** {message}")

st.markdown("---")
st.markdown("### 📚 Syllabus Mapping Refresher")
st.markdown("""
* **Atomic Propositions:** $P(i, j, n)$ representing cell coordinates and digits.
* **Conjunctive Normal Form (CNF):** Conjunction ($\\land$) of disjunctive ($\\lor$) clauses.
* **De Morgan’s Laws:** Used to transform negated conjunctions into clauses of negated literals (`¬A ∨ ¬B`).
""")