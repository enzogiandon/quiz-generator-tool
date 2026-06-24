import re

from markdown_it import MarkdownIt

from models import Cuestionario, Pregunta


def parsear_markdown(texto_md: str) -> Cuestionario:
    md = MarkdownIt()
    tokens = md.parse(texto_md)

    preguntas: list[Pregunta] = []
    numero = 0

    i = 0
    while i < len(tokens):
        token = tokens[i]

        if token.type == "heading_open" and token.tag == "h2":
            i += 1
            inline_token = tokens[i] if i < len(tokens) else None
            texto = inline_token.content.strip() if inline_token else ""

            match = re.match(r"(\d+)[.)]\s*(.*)", texto)
            if match:
                numero = int(match.group(1))
                texto_pregunta = match.group(2).strip()
            else:
                numero += 1
                texto_pregunta = texto

            i += 1
            if i < len(tokens) and tokens[i].type == "heading_close":
                i += 1

            opciones: dict[str, str] = {}
            while i < len(tokens):
                t = tokens[i]
                if t.type == "heading_open":
                    break
                if t.type == "inline" and t.content.strip():
                    for linea in t.content.strip().split("\n"):
                        linea = linea.strip()
                        if linea and not linea.startswith("---"):
                            m = re.match(r"^([A-Z])[.)]\s*(.+)", linea)
                            if m:
                                opciones[m.group(1)] = m.group(2).strip()
                i += 1

            preguntas.append(
                Pregunta(
                    numero=numero,
                    texto=texto_pregunta,
                    opciones=opciones,
                )
            )
        else:
            i += 1

    return Cuestionario(preguntas=preguntas)
