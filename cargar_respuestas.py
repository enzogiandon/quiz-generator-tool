import sys
import json
import os

from parser import parsear_markdown
from models import Cuestionario

SALIDA_DIR = os.path.join(os.path.dirname(__file__), "salida")


def cargar_respuestas(archivo_respuestas: str, archivo_preguntas: str, salida_json: str) -> None:
    with open(archivo_respuestas, encoding="utf-8") as f:
        respuestas = [linea.strip().lower() for linea in f]

    with open(archivo_preguntas, encoding="utf-8") as f:
        texto_md = f.read()

    cuestionario = parsear_markdown(texto_md)

    if len(respuestas) != len(cuestionario.preguntas):
        print(f"Advertencia: {len(respuestas)} respuestas para {len(cuestionario.preguntas)} preguntas")

    for i, pregunta in enumerate(cuestionario.preguntas):
        if i >= len(respuestas):
            break
        letra = respuestas[i].upper()
        if letra in pregunta.opciones:
            pregunta.respuesta_correcta = letra
        elif respuestas[i]:
            print(f"Pregunta {pregunta.numero}: '{respuestas[i]}' ignorada (no es una opción: {list(pregunta.opciones.keys())})")

    os.makedirs(SALIDA_DIR, exist_ok=True)
    ruta = os.path.join(SALIDA_DIR, salida_json)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(cuestionario.model_dump(), f, indent=2, ensure_ascii=False)

    guardadas = sum(1 for p in cuestionario.preguntas if p.respuesta_correcta is not None)
    print(f"Guardadas {guardadas}/{len(cuestionario.preguntas)} respuestas en {ruta}")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        cargar_respuestas(
            "entrada/respuestas_arboles.md",
            "entrada/preguntas_arboles.md",
            "cuestionario_árboles.json",
        )
    elif len(sys.argv) == 4:
        cargar_respuestas(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        print("Uso: python cargar_respuestas.py [respuestas.md preguntas.md salida.json]")
        sys.exit(1)
