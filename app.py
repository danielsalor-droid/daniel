import streamlit as st
import matplotlib.pyplot as plt

st.title("💰 Presupuesto Mensual")

# Entradas
ingreso = st.number_input("Ingreso mensual", min_value=0)
arriendo = st.number_input("Arriendo", min_value=0)
servicios = st.number_input("Servicios públicos", min_value=0)
transporte = st.number_input("Transporte", min_value=0)
salud = st.number_input("Salud/Seguros", min_value=0)
mercado = st.number_input("Mercado", min_value=0)
entretenimiento = st.number_input("Entretenimiento", min_value=0)
ropa = st.number_input("Ropa", min_value=0)
streaming = st.number_input("Streaming", min_value=0)
cafe = st.number_input("Café/Comidas fuera", min_value=0)
ahorro = st.number_input("Ahorro", min_value=0)

# Botón
if st.button("Calcular Presupuesto"):
    gastos_fijos = arriendo + servicios + transporte + salud
    gastos_variables = mercado + entretenimiento + ropa
    gustos = streaming + cafe
    total_gastos = gastos_fijos + gastos_variables + gustos + ahorro
    balance = ingreso - total_gastos

    # Resultado
    if balance > 0:
        st.success(f"✅ Superávit: {balance:,.0f} COP")
    elif balance == 0:
        st.info("⚖️ Presupuesto equilibrado")
    else:
        st.error(f"❌ Déficit: {balance:,.0f} COP")

    # Gráfico circular
    etiquetas = ["Gastos Fijos", "Gastos Variables", "Gustos", "Ahorro"]
    valores = [gastos_fijos, gastos_variables, gustos, ahorro]

    fig, ax = plt.subplots()
    ax.pie(valores, labels=etiquetas, autopct="%1.1f%%", startangle=90)
    ax.set_title("Distribución de Gastos")
    st.pyplot(fig)

