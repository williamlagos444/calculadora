import streamlit as st
import pandas as pd

st.title("💰 Calculadora de Ingresos y Gastos Personales")

# Formulario para ingresar datos
with st.form("formulario_finanzas"):
    ingreso = st.number_input("Ingrese sus ingresos ($)", min_value=0.0, step=1.0)
    gasto = st.number_input("Ingrese sus gastos ($)", min_value=0.0, step=1.0)
    enviar = st.form_submit_button("Calcular")

# Validación y cálculo
if enviar:
    if ingreso <= 0 or gasto < 0:
        st.error("❌ Los valores no pueden estar vacíos ni ser negativos.")
    else:
        balance = ingreso - gasto

        # Crear DataFrame con pandas
        datos = {
            "Ingresos ($)": [ingreso],
            "Gastos ($)": [gasto],
            "Balance ($)": [balance]
        }

        df = pd.DataFrame(datos)

        # Mostrar tabla
        st.subheader("📊 Resumen financiero")
        st.dataframe(df)

        # Mensaje interpretativo
        if balance > 0:
            st.success("✅ Estás gastando menos de lo que ingresas. ¡Buen control financiero!")
        elif balance == 0:
            st.warning("⚠️ Tus ingresos y gastos están equilibrados.")
        else:
            st.error("🚨 Estás gastando más de lo que ingresas. Considera reducir gastos.")