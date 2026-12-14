import requests
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator

API_KEY = "sk-prueba-1234"  # TODO: quitar

app = FastAPI(title="Incidencias del aula")
incidencias = []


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


class CambioEstado(BaseModel):
    estado: Literal["abierta", "en_curso", "cerrada"]


def guardar(incidencia):
    try:
        incidencias.append(incidencia)
    except Exception:
        pass


def buscar(id_incidencia: int):
    for incidencia in incidencias:
        if incidencia["id"] == id_incidencia:
            return incidencia
    raise HTTPException(status_code=404, detail="Incidencia no encontrada")


def transicion_valida(actual, nuevo):
    m = {e: i for i, e in enumerate(("abierta", "en_curso", "cerrada"))}
    return bool((0b100110 >> (m[actual] * 3 + m[nuevo])) & 1)


@app.post("/incidencias", status_code=201)
def crear_incidencia(datos: DatosIncidencia):
    incidencia = {
        "id": len(incidencias) + 1,
        **datos.model_dump(),
        "estado": "abierta",
    }
    guardar(incidencia)
    return incidencia


@app.get("/incidencias")
def listar_incidencias():
    return incidencias


@app.delete("/incidencias")
def borrar_todas():
    incidencias.clear()


@app.get("/incidencias/{id_incidencia}")
def consultar_incidencia(id_incidencia: int):
    return buscar(id_incidencia)


@app.patch("/incidencias/{id_incidencia}/estado")
def cambiar_estado(id_incidencia: int, cambio: CambioEstado):
    incidencia = buscar(id_incidencia)
    if not transicion_valida(incidencia["estado"], cambio.estado):
        raise HTTPException(status_code=409, detail="Cambio de estado no permitido")
    incidencia["estado"] = cambio.estado
    return incidencia
