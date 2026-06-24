# Quiz Generator Tool

Generador de cuestionarios a partir de archivos Markdown. Convierte preguntas formateadas en Markdown a un JSON estructurado y permite practicar o cargar respuestas correctas mediante una interfaz web.

## Requisitos

- Python 3.11+
- [Streamlit](https://streamlit.io/)
- [markdown-it-py](https://github.com/executablebooks/markdown-it-py)
- [Pydantic](https://docs.pydantic.dev/)

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate
pip install streamlit markdown-it-py pydantic
```

## Uso

### 1. Preparar preguntas (opcional)

Coloca tus preguntas en bruto en `preguntas.md` (raíz del proyecto) y ejecuta el estandarizador:

```bash
python estandarizar.py
```

Esto genera `entrada/preguntas.md` con el formato esperado.

### 2. Ejecutar la aplicación

```bash
streamlit run app.py
```

Abre `http://localhost:8501` en el navegador. La app tiene dos modos:

- **Cargar respuestas correctas**: el docente selecciona la opción correcta de cada pregunta y las guarda en `salida/cuestionario.json`.
- **Practicar**: el alumno responde las preguntas y obtiene una puntuación contra las respuestas guardadas.

### 3. Formato de preguntas

```markdown
## 1. Texto de la pregunta
A. Opción A
B. Opción B
C. Opción C
```

Se admiten secciones agrupadas con `# Título de sección`.

## Estructura del proyecto

```
├── app.py                 # Aplicación Streamlit (punto de entrada)
├── models.py              # Modelos Pydantic (Pregunta, Cuestionario)
├── parser.py              # Parseador de Markdown a JSON
├── estandarizar.py        # Conversor de Markdown bruto a formato estandarizado
├── entrada/preguntas.md   # Archivo de entrada estandarizado
├── salida/cuestionario.json # Archivo de salida con respuestas correctas
└── preguntas.md           # Archivo bruto de entrada para estandarizar
```
