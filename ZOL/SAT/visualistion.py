import streamlit as st
import sys
import os
import random
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from propositioin_class import Proposition
import pandas as pd

st.set_page_config(layout="wide")

# Inicializar session state
if 'formula' not in st.session_state:
    st.session_state.formula = ""

# Panel de asignación de variables (compacto, solo variables)
if st.session_state.formula.strip():
    try:
        formula = st.session_state.formula
        # Extraer variables en el orden en que aparecen
        variables = []
        for p in formula:
            if p.isupper() and p not in variables:
                variables.append(p)

        if variables:
            model = {}
            cols = st.columns(min(len(variables), 30))
            for i, var in enumerate(variables):
                with cols[i]:
                    model[var] = st.checkbox(var, value=False, key=var)

            # Evaluar automáticamente
            namespace = {'Proposition': Proposition}
            for var in variables:
                namespace[var] = Proposition(model[var])

            result = eval(formula, namespace)
            col1, col2 = st.columns([1, 1])
            with col1:
                if result.value:
                    st.success("VERDADERA")
                else:
                    st.error("FALSA")
            with col2:
                st.write(f"Asignación: {', '.join(f'{var}={int(model[var])}' for var in variables)}")

    except Exception as e:
        st.error(f"Error: {e}")

# Espacio para la fórmula (dimensiones ajustadas)
formula_input = st.text_area("", value=st.session_state.formula, height=700, placeholder="Ingresa fórmula CNF usando + (or), * (and), - (not)")

if st.button("Cargar"):
    st.session_state.formula = formula_input
    st.rerun()

# Generar fórmula aleatoria
with st.expander("Generar Fórmula Aleatoria"):
    num_vars = st.number_input("Número de variables", min_value=1, max_value=26, value=3)
    num_clauses = st.number_input("Número de cláusulas", min_value=1, value=2)
    if st.button("Generar"):
        vars_list = [chr(65 + i) for i in range(num_vars)]  # A, B, C, ...
        clauses = []
        for _ in range(num_clauses):
            literals = []
            for _ in range(random.randint(1, num_vars)):  # at least 1 literal per clause
                var = random.choice(vars_list)
                if random.choice([True, False]):
                    literals.append(f"-{var}")
                else:
                    literals.append(var)
            literals = list(set(literals))  # remove duplicates
            if literals:
                clause = " + ".join(literals)
                clauses.append(f"({clause})")
        formula_gen = " * ".join(clauses)
        st.session_state.formula = formula_gen
        st.rerun()

# Opción para mostrar todas las interpretaciones
if st.session_state.formula.strip():
    if st.button("Mostrar Todas las Interpretaciones"):
        formula = st.session_state.formula
        variables = []
        for p in formula:
            if p.isupper() and p not in variables:
                variables.append(p)

        if variables:
            interpretations = []
            for b in range(2**len(variables)):
                interpretation = [int(d) for d in bin(b)[2:]]
                interpretation_r = [0] * (len(variables) - len(interpretation)) + interpretation
                model = {variables[p]: interpretation_r[p] for p in range(len(variables))}
                namespace = {'Proposition': Proposition}
                for var in variables:
                    namespace[var] = Proposition(model[var])
                result = eval(formula, namespace)
                interpretations.append({**model, 'Resultado': 'Verdadera' if result.value else 'Falsa'})

            df = pd.DataFrame(interpretations)
            st.dataframe(df, use_container_width=True)