import json
import os

import streamlit as st

from models import Cuestionario
from parser import parsear_markdown

ENTRADA_DIR = os.path.join(os.path.dirname(__file__), "entrada")
SALIDA_DIR = os.path.join(os.path.dirname(__file__), "salida")

ARCHIVOS_TEMA = {
    "Archivos": "preguntas_archivos.md",
    "Árboles": "preguntas_arboles.md",
    "Hashing": "preguntas_hashing.md",
}


def json_path_tema(tema: str) -> str:
    return os.path.join(SALIDA_DIR, f"cuestionario_{tema.lower()}.json")


def cargar_json(tema: str) -> Cuestionario | None:
    path = json_path_tema(tema)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return Cuestionario.model_validate(data)
    return None


def guardar_json(tema: str, cuestionario: Cuestionario) -> None:
    os.makedirs(SALIDA_DIR, exist_ok=True)
    path = json_path_tema(tema)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cuestionario.model_dump(), f, indent=2, ensure_ascii=False)


def pagina_cargar_respuestas(cuestionario: Cuestionario) -> None:
    st.subheader("Selecciona la respuesta correcta para cada pregunta")

    for i, pregunta in enumerate(cuestionario.preguntas):
        letras = list(pregunta.opciones.keys())
        opciones_con_vacio = ["---"] + letras
        idx_default = (
            letras.index(pregunta.respuesta_correcta) + 1
            if pregunta.respuesta_correcta in letras
            else 0
        )
        seleccion = st.radio(
            f"{pregunta.numero}. {pregunta.texto}",
            options=opciones_con_vacio,
            format_func=lambda l, p=pregunta: f"{l}) {p.opciones[l]}" if l != "---" else "---",
            index=idx_default,
            key=f"resp_{i}",
        )
        if seleccion != "---":
            pregunta.respuesta_correcta = seleccion


def pagina_practicar(cuestionario: Cuestionario) -> None:
    st.subheader("Responde las preguntas")

    if "verificar" not in st.session_state:
        st.session_state.verificar = False

    contenedores = []
    respuestas_usuario: dict[int, str] = {}

    for i, pregunta in enumerate(cuestionario.preguntas):
        letras = list(pregunta.opciones.keys())
        with st.container():
            seleccion = st.radio(
                f"{pregunta.numero}. {pregunta.texto}",
                options=letras,
                format_func=lambda l, p=pregunta: f"{l}) {p.opciones[l]}",
                key=f"prac_{i}",
            )
            respuestas_usuario[pregunta.numero] = seleccion
            feedback = st.empty()
            contenedores.append((pregunta, feedback))

    if st.button("Verificar respuestas"):
        st.session_state.verificar = True

    if st.session_state.verificar:
        aciertos = 0
        total = len(cuestionario.preguntas)

        for pregunta, feedback in contenedores:
            respuesta = respuestas_usuario.get(pregunta.numero)
            if pregunta.respuesta_correcta is None:
                feedback.warning("No tiene respuesta correcta definida")
                continue
            if respuesta == pregunta.respuesta_correcta:
                aciertos += 1
                feedback.success(f"¡Correcto! ({pregunta.opciones[pregunta.respuesta_correcta]})")
            else:
                feedback.error(f"Incorrecto. Correcta: {pregunta.respuesta_correcta}) {pregunta.opciones[pregunta.respuesta_correcta]}")

        st.subheader(f"Resultado: {aciertos}/{total}")


def main() -> None:
    st.set_page_config(
        page_title="Generador de Cuestionarios",
        layout="centered",
    )
    st.title("Generador de Cuestionarios")

    tema = st.selectbox("Seleccionar tema", options=list(ARCHIVOS_TEMA.keys()))

    fuente = st.radio(
        "Fuente de las preguntas",
        options=[f"Usar {tema} por defecto", "Pegar contenido Markdown"],
        horizontal=True,
    )

    texto_md: str | None = None

    if fuente == f"Usar {tema} por defecto":
        md_path = os.path.join(ENTRADA_DIR, ARCHIVOS_TEMA[tema])
        if os.path.exists(md_path):
            with open(md_path, encoding="utf-8") as f:
                texto_md = f.read()
        else:
            st.error(f"No se encontró el archivo {ARCHIVOS_TEMA[tema]}")
        if texto_md:
            with st.expander("Vista previa del Markdown"):
                st.text(texto_md)
    else:
        texto_md = st.text_area("Pega el contenido Markdown aquí", height=300)

    if not texto_md:
        st.stop()

    try:
        cuestionario = parsear_markdown(texto_md)
    except Exception as e:
        st.error(f"Error al parsear el Markdown: {e}")
        st.stop()

    st.info(f"Se encontraron {len(cuestionario.preguntas)} preguntas")

    json_guardado = cargar_json(tema)
    if json_guardado and len(json_guardado.preguntas) == len(cuestionario.preguntas):
        for pg, pg_guardada in zip(
            cuestionario.preguntas, json_guardado.preguntas
        ):
            pg.respuesta_correcta = pg_guardada.respuesta_correcta

    modo = st.sidebar.radio(
        "Modo",
        options=["Cargar respuestas correctas", "Practicar"],
    )

    if modo == "Cargar respuestas correctas":
        pagina_cargar_respuestas(cuestionario)
        with st.sidebar:
            st.divider()
            if st.button("Guardar respuestas correctas", type="primary", use_container_width=True):
                guardar_json(tema, cuestionario)
                st.success("Guardado")
    else:
        pagina_practicar(cuestionario)


if __name__ == "__main__":
    main()
