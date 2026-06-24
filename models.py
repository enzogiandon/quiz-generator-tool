from pydantic import BaseModel, Field, model_validator


class Pregunta(BaseModel):
    numero: int = Field(ge=1)
    texto: str
    opciones: dict[str, str]
    respuesta_correcta: str | None = None

    @model_validator(mode="after")
    def validar_letra_opcion(self):
        if self.respuesta_correcta is not None and self.respuesta_correcta not in self.opciones:
            raise ValueError(
                f"La letra '{self.respuesta_correcta}' no está entre las opciones disponibles"
            )
        return self


class Cuestionario(BaseModel):
    titulo: str = "Cuestionario"
    preguntas: list[Pregunta]
