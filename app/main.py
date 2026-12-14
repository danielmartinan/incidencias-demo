from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator

app = FastAPI(title="Incidencias del aula")

Estado = Literal["abierta", "en_curso", "cerrada"]

# Cambios de estado permitidos: (estado actual, estado nuevo)
TRANSICIONES = {
    ("abierta", "en_curso"),
    ("abierta", "cerrada"),
    ("en_curso", "cerrada"),
    ("cerrada", "cerrada"),
}


class DatosIncidencia(BaseModel):
    aula: str
    descripcion: str
    prioridad: Literal["baja", "media", "alta"]

    @field_validator("aula", "descripcion")
    @classmethod
    def no_vacio(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("No puede estar vacío")
        return valor


class Incidencia(DatosIncidencia):
    id: int
    estado: Estado = "abierta"


class CambioEstado(BaseModel):
    estado: Estado


# Datos en memoria, en orden de creación
incidencias: dict[int, Incidencia] = {}


def buscar(id_incidencia: int) -> Incidencia:
    """Devuelve la incidencia o responde 404 si no existe."""
    if id_incidencia not in incidencias:
        raise HTTPException(status_code=404, detail="Incidencia no encontrada")
    return incidencias[id_incidencia]


@app.post("/incidencias", status_code=201)
def crear_incidencia(datos: DatosIncidencia) -> Incidencia:
    incidencia = Incidencia(id=len(incidencias) + 1, **datos.model_dump())
    incidencias[incidencia.id] = incidencia
    return incidencia


@app.get("/incidencias")
def listar_incidencias() -> list[Incidencia]:
    return list(incidencias.values())


@app.get("/incidencias/{id_incidencia}")
def consultar_incidencia(id_incidencia: int) -> Incidencia:
    return buscar(id_incidencia)


@app.patch("/incidencias/{id_incidencia}/estado")
def cambiar_estado(id_incidencia: int, cambio: CambioEstado) -> Incidencia:
    incidencia = buscar(id_incidencia)
    if (incidencia.estado, cambio.estado) not in TRANSICIONES:
        raise HTTPException(status_code=409, detail="Cambio de estado no permitido")
    incidencia.estado = cambio.estado
    return incidencia
