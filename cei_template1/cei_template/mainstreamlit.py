import streamlit as st
import requests
import pandas as pd
from io import BytesIO

#comando: streamlit run mainstreamlit.py
# Configuración de la URL de la API (ajusta el puerto si es necesario)
API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Gestión de Taller", layout="wide")

st.title("🚗 Panel de Control - Fachada Taller")

# Sidebar para navegación
st.sidebar.header("Opciones")
menu = st.sidebar.radio("Ir a:", ["Ver Inventario", "Visualizaciones"])

if menu == "Ver Inventario":
    st.subheader("Listado de Vehículos")
    
    if st.button("Cargar/Actualizar Datos"):
        try:
            # Llamada al endpoint de vehículos
            response = requests.get(f"{API_URL}/vehiculos")
            
            if response.status_code == 200:
                data = response.json()
                if data:
                    df = pd.DataFrame(data)
                    st.dataframe(df, use_container_width=True)
                    st.success(f"Se han cargado {len(df)} vehículos.")
                else:
                    st.warning("La base de datos está vacía.")
            else:
                st.error("Error al obtener datos de la API.")
        except Exception as e:
            st.error(f"No se pudo conectar con la API: {e}")

elif menu == "Visualizaciones":
    st.subheader("Análisis Gráfico")
    
    if st.button("Generar Gráfico"):
        try:
            # Llamada al endpoint del gráfico
            response = requests.get(f"{API_URL}/grafico")
            
            if response.status_code == 200:
                # Leemos los bytes de la imagen recibida
                imagen_bytes = BytesIO(response.content)
                st.image(imagen_bytes, caption="Gráfico de Vehículos del Taller", use_container_width=True)
            else:
                st.error("La API no pudo generar el gráfico.")
        except Exception as e:
            st.error(f"Error de conexión: {e}")

# Pie de página
st.sidebar.info("Conectado a FastAPI Backend")