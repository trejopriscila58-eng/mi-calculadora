import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

st.title("Calculadora 🧮")

# Esto es lo que arregla el error de Borrar
def borrar():
    st.session_state["funcion"] = ""
    st.session_state["resultado"] = ""
    st.session_state["grafica"] = False

if "funcion" not in st.session_state:
    st.session_state["funcion"] = ""
if "resultado" not in st.session_state:
    st.session_state["resultado"] = ""
if "grafica" not in st.session_state:
    st.session_state["grafica"] = False

x = sp.Symbol('x')

funcion_texto = st.text_input("Escribe tu función:", key="funcion")

col1, col2, col3 = st.columns(3)
with col1:
    btn_derivar = st.button("Derivar")
with col2:
    btn_integrar = st.button("Integrar")
with col3:
    st.button("Borrar 🧹", on_click=borrar)

if btn_derivar and funcion_texto:
    try:
        f = sp.sympify(funcion_texto)
        derivada = sp.diff(f, x)
        st.session_state["resultado"] = f"Derivada: {derivada}"
        st.session_state["grafica"] = True
    except:
        st.session_state["resultado"] = "Error, revisa tu función"

if btn_integrar and funcion_texto:
    try:
        f = sp.sympify(funcion_texto)
        integral = sp.integrate(f, x)
        st.session_state["resultado"] = f"Integral: {integral}"
        st.session_state["grafica"] = True
    except:
        st.session_state["resultado"] = "Error, revisa tu función"

if st.session_state["resultado"]:
    st.success(st.session_state["resultado"])

# Grafica
if st.session_state["grafica"] and funcion_texto:
    try:
        f = sp.sympify(funcion_texto)
        f_num = sp.lambdify(x, f, "numpy")
        xs = np.linspace(-10, 10, 400)
        ys = f_num(xs)
        fig, ax = plt.subplots()
        ax.plot(xs, ys)
        ax.grid(True)
        ax.axhline(0, color='black', linewidth=0.8)
        ax.axvline(0, color='black', linewidth=0.8)
        st.pyplot(fig)
    except:
        pass
