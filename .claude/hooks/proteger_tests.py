import json
import sys

datos = json.load(sys.stdin)  # qué va a hacer el agente
fichero = datos.get("tool_input", {}).get("file_path", "")

if "/tests/" in fichero.replace("\\", "/"):
    print("Prohibido modificar tests/. Cambia el código.", file=sys.stderr)
    sys.exit(2)  # 2 = bloquear la acción

sys.exit(0)  # 0 = permitir
