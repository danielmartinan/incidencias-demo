---
name: tests-bdd
description: Escribe tests de pytest a partir de escenarios Dado/Cuando/Entonces
  de spec.md. Usar cuando se pidan tests nuevos o convertir escenarios en tests.
---

# Tests a partir de escenarios BDD

1. Lee spec.md y localiza los escenarios que no tienen test.
2. Escribe un test por escenario en tests/test_incidencias.py.
3. Nombre del test: test_ y el título del escenario, en español y sin tildes.
4. Estructura de cada test, con una línea en blanco entre partes:
   - Dado: preparar los datos con las funciones auxiliares que ya hay en tests/.
   - Cuando: una sola petición al cliente.
   - Entonces: comprobar el código de estado Y el contenido de la respuesta.
5. No escribas nada en app/.
6. Ejecuta pytest y confirma que los tests nuevos FALLAN (fase roja). Si alguno
   pasa ya, di por qué.
7. Si la spec nueva contradice un test o una función auxiliar que ya existía,
   avisa y espera: no los cambies por tu cuenta.
