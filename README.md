# Incidencias del aula

API de ejemplo del taller **Ingeniería de software con agentes de IA**. Sirve para dar de alta incidencias ("el proyector del aula 12 no va"), consultarlas y cambiar su estado.

Lo interesante está en el historial: cada paso del taller es un commit.

> Spec → Tests en rojo → Agente hasta verde → Revisión humana → Commit

## Ponerla en marcha

Necesitas Python 3.13 y Git. En Windows, con PowerShell:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abre <http://localhost:8000/docs> para probarla desde el navegador. En Linux o macOS, crea el entorno con `python3.13 -m venv .venv` y actívalo con `source .venv/bin/activate`.

Para pasar los tests: `pytest -q`

## Recorrer el taller

| Etiqueta o rama | Qué hay |
| :--- | :--- |
| `paso-0-inicio` | Proyecto vacío |
| `paso-1-spec` | Normas para el agente (`AGENTS.md`) y especificación (`spec.md`) |
| `paso-2-rojo` | Los tests, todos en rojo |
| `paso-3-verde` | La API, con los tests en verde |
| `paso-4-spec` | Un requisito nuevo en la spec y la skill `/tests-bdd` |
| `paso-4-requisito` | El requisito nuevo, implementado |
| rama `demo-revision` | Código en verde con fallos puestos a propósito. ¿Los encuentras? |
| rama `demo-trampa` | Un test amañado para que todo parezca correcto |
| rama `demo-hook` | Un hook que impide al agente editar `tests/` |

```bash
git switch --detach paso-2-rojo              # ir a un paso
git diff paso-2-rojo paso-3-verde            # ver qué cambió entre dos pasos
git diff paso-2-rojo origin/demo-revision    # revisar una rama
git switch main                              # volver al final
```

Las ramas `demo-revision` y `demo-trampa` están preparadas a mano para practicar la revisión. La rama `demo-revision` necesita además `pip install requests`.

## Para practicar

Añade un requisito tuyo siguiendo el mismo orden: primero el escenario en `spec.md`, después el test y, al final, el código.
