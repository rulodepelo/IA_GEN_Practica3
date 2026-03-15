from services.bedrock_images import generar_imagen
import base64
from PIL import Image
import io
from services.moderation import contenido_permitido

import streamlit as st

st.title("Generador de imágenes")

prompt = st.text_area(
    "Describe la imagen",
    height=150
)

estilos = {
    "Realismo": "photographic",
    "Anime": "anime",
    "Pintura al óleo": "fantasy-art",
    "Arte digital": "digital-art",
    "Cinemático": "cinematic"
}

estilo_nombre = st.selectbox(
    "Estilo",
    list(estilos.keys())
)

estilo = estilos[estilo_nombre]

col1, col2 = st.columns(2)

with col1:
    resolucion = st.selectbox(
        "Resolución",
        ["512x512", "768x768", "1024x1024"]
    )

with col2:
    num_imagenes = st.slider(
        "Número de imágenes",
        1,4,1
    )

if st.button("Generar imagen"):
    with st.spinner("Generando imagen..."):
        try:
            if not contenido_permitido(prompt):
                st.error("El prompt contiene contenido no permitido.")
            else:
                imagen_base64 = generar_imagen(prompt, estilo)
            image_bytes = base64.b64decode(imagen_base64)
            image = Image.open(io.BytesIO(image_bytes))
            st.image(image, caption="Imagen generada")

        except Exception as e:
            st.error(f"Error generando imagen: {e}")

st.subheader("Galería")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("https://placehold.co/400x400")

with col2:
    st.image("https://placehold.co/400x400")

with col3:
    st.image("https://placehold.co/400x400")