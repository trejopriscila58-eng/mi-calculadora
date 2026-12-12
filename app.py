import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

st.title("Calculadora 🧮")

def bonito(texto):
    # Para que ** no se confunda con negritas
    return str(texto).replace("**", "^").replace("*", "·")

def borrar():
    st.session_state["funcion"] = ""
    st.session_state["resultado"] = ""
    st.session_state["procedimiento"] = ""
    st.session_state["grafica"] = False

if "funcion" not in st.session_state:
    st.session_state["funcion"] = ""
if "resultado" not in st.session_state:
    st.session_state["resultado"] = ""
if "procedimiento" not in st.session_state:
    st.session_state["procedimiento"] = ""
if "grafica" not in st.session_state:
    st.session_state["grafica"] = False

x = sp.Symbol('x')
y = sp.Function('y')

funcion_texto = st.text_input("Escribe tu función:", key="funcion", placeholder="Ej: x**2, sin(x), 1/x")
punto = st.number_input("¿Hacia qué valor tiende x para el límite?", value=0.0)
opcion = st.selectbox("¿Qué quieres resolver?", ["Derivar", "Integrar", "Límite", "Ecuación Diferencial"])

btn_resolver = st.button("Resolver ✅", use_container_width=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    btn_derivar = st.button("Derivar")
with col2:
    btn_integrar = st.button("Integrar")
with col3:
    btn_limite = st.button("Límite")
with col4:
    btn_edo = st.button("Ecuación Diferencial")

st.button("Borrar 🧹", on_click=borrar, use_container_width=True)

if btn_resolver:
    if opcion == "Derivar":
        btn_derivar = True
    elif opcion == "Integrar":
        btn_integrar = True
    elif opcion == "Límite":
        btn_limite = True
    elif opcion == "Ecuación Diferencial":
        btn_edo = True

if btn_derivar and funcion_texto:
    try:
        f = sp.sympify(funcion_texto)
        derivada = sp.diff(f, x)
        st.session_state["resultado"] = f"Derivada: f'(x) = {bonito(derivada)}"
        st.session_state["procedimiento"] = f"1. Función: f(x) = {bonito(f)}\n2. Aplicamos regla de derivación\n3. Derivamos término por término\n4. Resultado: f'(x) = {bonito(derivada)}"
        st.session_state["grafica"] = True
    except:
        st.session_state["resultado"] = "Error, revisa tu función"

if btn_integrar and funcion_texto:
    try:
        f = sp.sympify(funcion_texto)
        integral = sp.integrate(f, x)
        st.session_state["resultado"] = f"Integral: F(x) = {bonito(integral)} + C"
        st.session_state["procedimiento"] = f"1. Función: f(x) = {bonito(f)}\n2. Buscamos antiderivada\n3. Aplicamos regla de integración\n4. Sumamos C\n5. Resultado: F(x) = {bonito(integral)} + C"
        st.session_state["grafica"] = True
    except:
        st.session_state["resultado"] = "Error, revisa tu función"

if btn_limite and funcion_texto:
    try:
        f = sp.sympify(funcion_texto)
        lim = sp.limit(f, x, punto)
        st.session_state["resultado"] = f"Límite cuando x -> {punto}: {bonito(lim)}"
        st.session_state["procedimiento"] = f"1. Función: f(x) = {bonito(f)}\n2. Sustituimos x = {punto}\n3. Resultado: {bonito(lim)}"
        st.session_state["grafica"] = True
    except Exception as e:
        st.session_state["resultado"] = f"Error en el límite: {e}"

if btn_edo and funcion_texto:
    try:
        lado = sp.sympify(funcion_texto, locals={"y": y(x)})
        ecuacion = sp.Eq(y(x).diff(x), lado)
        sol = sp.dsolve(ecuacion, y(x))
        st.session_state["resultado"] = f"Ecuación: dy/dx = {bonito(funcion_texto)} -> Solución: y(x) = {bonito(sol.rhs)}"
        st.session_state["procedimiento"] = f"1. Ecuación: dy/dx = {bonito(funcion_texto)}\n2. Separamos variables\n3. Integramos ambos lados\n4. Solución: y(x) = {bonito(sol.rhs)}"
        st.session_state["grafica"] = False
    except Exception as e:
        st.session_state["resultado"] = f"Error en EDO: {e}"

if st.session_state["resultado"]:
    st.code(st.session_state["resultado"])
    if st.session_state["procedimiento"]:
        with st.expander("📝 Ver procedimiento paso a paso"):
            st.code(st.session_state["procedimiento"])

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

st.info("Para usar Resolver: 1) Escribe tu función 2) Elige qué quieres resolver 3) Dale en Resolver")
