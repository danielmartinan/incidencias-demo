# Especificación: API de incidencias del aula

## Objetivo
Registrar y seguir las incidencias del aula (equipos que no van,
proyector, red...) hasta que se resuelven.

## Entidad: Incidencia
| Campo       | Tipo   | Reglas                                         |
| :---------- | :----- | :--------------------------------------------- |
| id          | entero | Lo asigna el sistema. Único.                   |
| aula        | texto  | Obligatorio. No vacío.                         |
| descripcion | texto  | Obligatorio. No vacío.                         |
| prioridad   | texto  | Uno de: `baja`, `media`, `alta`.               |
| estado      | texto  | Uno de: `abierta`, `en_curso`, `cerrada`.      |
|             |        | Al crearla siempre es `abierta`.               |

## Operaciones
| Operación                | Método y ruta                   |
| :----------------------- | :------------------------------ |
| Crear una incidencia     | `POST /incidencias`             |
| Listar incidencias       | `GET /incidencias`              |
| Consultar una incidencia | `GET /incidencias/{id}`         |
| Cambiar el estado        | `PATCH /incidencias/{id}/estado`|

## Escenarios

### Crear una incidencia
- **Dado** que no hay incidencias
- **Cuando** creo una con aula "12", descripción "El proyector no enciende" y prioridad `alta`
- **Entonces** recibo 201, la incidencia tiene un id y su estado es `abierta`

### Crear una incidencia con descripción vacía
- **Dado** que no hay incidencias
- **Cuando** creo una con aula "12", descripción "" y prioridad `alta`
- **Entonces** recibo 422 y no se crea ninguna incidencia

### Crear una incidencia con una prioridad que no existe
- **Dado** que no hay incidencias
- **Cuando** creo una con aula "12", descripción "No hay red" y prioridad `urgente`
- **Entonces** recibo 422 y no se crea ninguna incidencia

### Consultar una incidencia que no existe
- **Dado** que no hay incidencias
- **Cuando** consulto la incidencia 999
- **Entonces** recibo 404

### Reabrir una incidencia cerrada
- **Dado** una incidencia en estado `cerrada`
- **Cuando** cambio su estado a `abierta`
- **Entonces** recibo 409 y la incidencia sigue `cerrada`

### Cerrar dos veces la misma incidencia
- **Dado** una incidencia en estado `cerrada`
- **Cuando** cambio su estado a `cerrada`
- **Entonces** recibo 409
