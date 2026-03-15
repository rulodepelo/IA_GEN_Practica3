import streamlit as st

st.set_page_config(
    page_title="Plataforma IA Generativa - Caso Práctico 3",
    page_icon="🎨",
    layout="wide"
)

st.title("Plataforma de IA Generativa")

st.markdown("""
Bienvenido a la aplicación del Caso Práctico 3.

Desde el menú lateral puedes acceder a:

- Generación de Imágenes
- Edición de Contenido
- Colaboración
""")

st.info(
    "Esta aplicación utiliza modelos de IA generativa. "
    "Las imágenes y textos generados pueden contener errores "
    "y deben ser revisados por humanos."
)