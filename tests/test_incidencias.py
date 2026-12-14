"""Tests de la API de incidencias: uno por cada escenario de spec.md."""


def crear(client, aula="12", descripcion="El proyector no enciende", prioridad="alta"):
    """Envia la peticion de alta y devuelve la respuesta."""
    datos = {"aula": aula, "descripcion": descripcion, "prioridad": prioridad}
    return client.post("/incidencias", json=datos)


def cambiar_estado(client, id_incidencia, estado):
    """Envia el cambio de estado y devuelve la respuesta."""
    return client.patch(f"/incidencias/{id_incidencia}/estado", json={"estado": estado})


def crear_cerrada(client):
    """Deja creada una incidencia en estado cerrada y devuelve su id."""
    alta = crear(client, prioridad="baja")
    assert alta.status_code == 201
    id_incidencia = alta.json()["id"]
    cierre = cambiar_estado(client, id_incidencia, "cerrada")
    assert cierre.status_code == 200
    return id_incidencia


def test_crear_una_incidencia(client):
    respuesta = crear(client)

    assert respuesta.status_code == 201
    incidencia = respuesta.json()
    assert isinstance(incidencia["id"], int)
    assert incidencia["estado"] == "abierta"


def test_crear_una_incidencia_con_descripcion_vacia(client):
    respuesta = crear(client, descripcion="")

    assert respuesta.status_code == 422
    assert client.get("/incidencias").json() == []


def test_crear_una_incidencia_con_una_prioridad_que_no_existe(client):
    respuesta = crear(client, descripcion="No hay red", prioridad="urgente")

    assert respuesta.status_code == 422
    assert client.get("/incidencias").json() == []


def test_consultar_una_incidencia_que_no_existe(client):
    respuesta = client.get("/incidencias/999")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Incidencia no encontrada"


def test_reabrir_una_incidencia_cerrada(client):
    id_incidencia = crear_cerrada(client)

    respuesta = cambiar_estado(client, id_incidencia, "abierta")

    assert respuesta.status_code == 409
    assert client.get(f"/incidencias/{id_incidencia}").json()["estado"] == "cerrada"


def test_cerrar_dos_veces_la_misma_incidencia(client):
    id_incidencia = crear_cerrada(client)

    respuesta = cambiar_estado(client, id_incidencia, "cerrada")

    assert respuesta.status_code == 409


def test_crear_una_incidencia_con_un_aula_que_solo_tiene_espacios(client):
    respuesta = crear(client, aula="   ", descripcion="No hay red")

    assert respuesta.status_code == 422
    assert client.get("/incidencias").json() == []


def test_pasar_una_incidencia_de_abierta_a_en_curso(client):
    alta = crear(client)
    assert alta.status_code == 201
    id_incidencia = alta.json()["id"]

    respuesta = cambiar_estado(client, id_incidencia, "en_curso")

    assert respuesta.status_code == 200
    assert respuesta.json() == {
        "id": id_incidencia,
        "aula": "12",
        "descripcion": "El proyector no enciende",
        "prioridad": "alta",
        "estado": "en_curso",
        "comentario": None,
    }


def test_listar_las_incidencias_en_orden_de_creacion(client):
    assert crear(client, aula="12").status_code == 201
    assert crear(client, aula="14").status_code == 201

    respuesta = client.get("/incidencias")

    assert respuesta.status_code == 200
    assert [incidencia["aula"] for incidencia in respuesta.json()] == ["12", "14"]


def test_cambiar_el_estado_de_una_incidencia_que_no_existe(client):
    respuesta = cambiar_estado(client, 999, "en_curso")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Incidencia no encontrada"


def test_cerrar_una_incidencia_de_prioridad_alta_sin_comentario(client):
    id_incidencia = crear(client, prioridad="alta").json()["id"]

    respuesta = cambiar_estado(client, id_incidencia, "cerrada")

    assert respuesta.status_code == 422
    assert client.get(f"/incidencias/{id_incidencia}").json()["estado"] == "abierta"


def test_cerrar_una_incidencia_de_prioridad_alta_con_comentario(client):
    id_incidencia = crear(client, prioridad="alta").json()["id"]

    respuesta = client.patch(
        f"/incidencias/{id_incidencia}/estado",
        json={"estado": "cerrada", "comentario": "Cambiada la lámpara"},
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "cerrada"
    assert respuesta.json().get("comentario") == "Cambiada la lámpara"
    guardada = client.get(f"/incidencias/{id_incidencia}").json()
    assert guardada.get("comentario") == "Cambiada la lámpara"


def test_cerrar_una_incidencia_de_prioridad_baja_sin_comentario(client):
    id_incidencia = crear(client, prioridad="baja").json()["id"]

    respuesta = cambiar_estado(client, id_incidencia, "cerrada")

    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "cerrada"
