import streamlit as st
from services.bedrock_text import editar_texto

st.title("Editor de contenido con IA")
st.warning(
    "No introduzcas datos personales o sensibles. "
    "El contenido puede ser procesado por modelos de IA."
)

texto = st.text_area(
    "Introduce el texto",
    height=250
)

accion = st.selectbox(
    "Acción",
    [
        "Resumir",
        "Expandir",
        "Corregir gramática",
        "Reescribir profesionalmente",
        "Generar variaciones"
    ]
)

if st.button("Procesar"):

    if texto.strip() == "":
        st.warning("Introduce texto primero")
    else:

        with st.spinner("Claude está procesando el texto..."):

            resultado = editar_texto(texto, accion)

            st.subheader("Resultado")

            st.text_area(
                "Texto generado",
                resultado,
                height=250
            )