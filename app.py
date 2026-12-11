import streamlit as st
import sympy as sp

st.set_page_config(page_title="Calculadora de Cálculo", page_icon="🧮")
st.title("🧮 Mi Calculadora de Cálculo")

x = sp.symbols('x')
y = sp.Function('y')

opcion = st.selectbox("¿Qué quieres calcular?",
    ["Límite", "Derivada", "Integral", "Ecuación Diferencial"])

if opcion in ["Límite", "Derivada", "Integral"]:
    # Aquí está la cajita
    if "funcion" not in st.session_state:
        st.session_state.funcion = "x**2 + 3*x"

    funcion_texto = st.text_input("Escribe tu función:", key="funcion")
    st.caption("Usa ** para potencia. Ejemplo: x**2 + sin(x)")

    col1, col2 = st.columns(2)
    with col1:
        calcular = st.button("Calcular ✨")
    with col2:
        borrar = st.button("Borrar 🧹")

    if borrar:
        st.session_state.funcion = ""
        st.rerun()

    if calcular:
        try:
            f = sp.sympify(funcion_texto)
            st.latex(f"f(x) = {sp.latex(f)}")
            if opcion == "Límite":
                punto = st.number_input("¿Cuando x tiende a qué valor?", value=0)
                res = sp.limit(f, x, punto)
                st.success("Resultado:")
                st.latex(f"limite = {sp.latex(res)}")
            elif opcion == "Derivada":
                res = sp.diff(f, x)
                st.success("Resultado:")
                st.latex(f"f'(x) = {sp.latex(res)}")
            else:
                res = sp.integrate(f, x)
                st.success("Resultado:")
                st.latex(f"integral = {sp.latex(res)} + C")
        except:
            st.error("Oye, revisa tu función, algo escribiste mal")

else:
    if "ecuacion" not in st.session_state:
        st.session_state.ecuacion = "y(x).diff(x) - 2*y(x)"

    ecuacion_texto = st.text_input("Escribe tu ecuación:", key="ecuacion")
    
    col1, col2 = st.columns(2)
    with col1:
        resolver = st.button("Resolver ✨")
    with col2:
        borrar2 = st.button("Borrar 🧹")

    if borrar2:
        st.session_state.ecuacion = ""
        st.rerun()

    if resolver:
        try:
            eq_expr = sp.sympify(ecuacion_texto, locals={'y': y, 'x': x})
            eq = sp.Eq(eq_expr, 0)
            sol = sp.dsolve(eq, y(x))
            st.success("Solución:")
            st.latex(sp.latex(sol))
        except Exception as e:
            st.error(f"No pude resolverla: {e}")