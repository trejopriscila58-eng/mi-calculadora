import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

st.title("Calculadora 🧮")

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

# Selector para el botón Resolver
opcion = st.selectbox("¿Qué quieres resolver?", ["Derivar", "Integrar", "Límite", "Ecuación Diferencial"])

# BOTON GRANDE RESOLVER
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

# Si le da en Resolver, lo convertimos al botón que eligió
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
        st.session_state["resultado"] = f"Derivada: {derivada}"
        st.session_state["procedimiento"] = f"""
        **Procedimiento para derivar:**
        1. Función original: f(x) = {f}
        2. Aplicamos la regla de derivación (potencia / cadena / producto según sea el caso)
        3. Derivamos término por término: d/dx [{f}]
        4. Simplificamos el resultado
        5. Resultado final: f'(x) = {derivada}
        """
        st.session_state["grafica"] = True
    except:
        st.session_state["resultado"] = "Error, revisa tu función"

if btn_integrar and funcion_texto:
    try:
        f = sp.sympify(funcion_texto)
        integral = sp.integrate(f, x)
        st.session_state["resultado"] = f"Integral: {integral} + C"
        st.session_state["procedimiento"] = f"""
        **Procedimiento para integrar:**
        1. Función original: f(x) = {f}
        2. Buscamos la antiderivada: ∫ {f} dx
        3. Aplicamos la regla de integración (potencia / sustitución / por partes)
        4. Sumamos la constante C
        5. Resultado final: F(x) = {integral} + C
        6. Comprobación: si derivas {integral} + C te da {f}
        """
        st.session_state["grafica"] = True
    except:
        st.session_state["resultado"] = "Error, revisa tu función"

if btn_limite and funcion_texto:
    try:
        f = sp.sympify(funcion_texto)
        lim = sp.limit(f, x, punto)
        valor_directo = f.subs(x, punto)
        st.session_state["resultado"] = f"Límite cuando x -> {punto}: {lim}"
        st.session_state["procedimiento"] = f"""
        **Procedimiento para el límite:**
        1. Función: f(x) = {f}
        2. Queremos: lim x->{punto} {f}
        3. Sustitución directa: x = {punto} -> {valor_directo}
        4. Si sale un número, ese es el límite. Si sale 0/0, hay que factorizar.
        5. Resultado final: {lim}
        """
        st.session_state["grafica"] = True
    except Exception as e:
        st.session_state["resultado"] = f"Error en el límite: {e}"

if btn_edo and funcion_texto:
    try:
        lado = sp.sympify(funcion_texto, locals={"y": y(x)})
        ecuacion = sp.Eq(y(x).diff(x), lado)
        sol = sp.dsolve(ecuacion, y(x))
        st.session_state["resultado"] = f"Ecuación: dy/dx = {funcion_texto} -> Solución: {sol.rhs}"
        st.session_state["procedimiento"] = f"""
        **Procedimiento para la EDO:**
        1. Ecuación: dy/dx = {funcion_texto}
        2. Es una ecuación diferencial de primer orden
        3. Separamos variables: dy = ({funcion_texto}) dx
        4. Integramos ambos lados: ∫ dy = ∫ ({funcion_texto}) dx
        5. Despejamos y(x)
        6. Solución general: y(x) = {sol.rhs} (incluye la constante C1)
        """
        st.session_state["grafica"] = False
    except Exception as e:
        st.session_state["resultado"] = f"Error en EDO: {e}"

if st.session_state["resultado"]:
    st.success(st.session_state["resultado"])
    if st.session_state["procedimiento"]:
        with st.expander("📝 Ver procedimiento paso a paso"):
            st.markdown(st.session_state["procedimiento"])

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

st.info("Para usar Resolver: 1) Escribe tu función 2) Elige qué quieres resolver arriba 3) Dale en Resolver ✅")
