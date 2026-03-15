import streamlit as st
from datetime import datetime

st.title("Colaboración")

# Inicializar estado si no existe
if "comentarios" not in st.session_state:
    st.session_state.comentarios = []

if "actividad" not in st.session_state:
    st.session_state.actividad = []

# Crear proyecto
proyecto = st.text_input("Nombre del proyecto")

usuarios = st.multiselect(
    "Usuarios del proyecto",
    [
        "Diseñador",
        "Redactor",
        "Aprobador"
    ]
)

estado = st.selectbox(
    "Estado del contenido",
    [
        "Borrador",
        "En revisión",
        "Aprobado"
    ]
)

st.subheader("Comentarios")

comentario = st.text_area("Añadir comentario")

if st.button("Guardar comentario"):

    if comentario.strip() != "":

        nuevo_comentario = {
            "texto": comentario,
            "fecha": datetime.now().strftime("%H:%M:%S")
        }

        st.session_state.comentarios.append(nuevo_comentario)

        st.session_state.actividad.append(
            f"{datetime.now().strftime('%H:%M:%S')} - Nuevo comentario añadido"
        )

        st.success("Comentario guardado")

# Mostrar comentarios guardados
st.subheader("Lista de comentarios")

for c in st.session_state.comentarios[::-1]:
    st.write(f"🗨 {c['texto']}  ({c['fecha']})")

# Historial de actividad
st.subheader("Historial de actividad")

for a in st.session_state.actividad[::-1]:
    st.write(a)