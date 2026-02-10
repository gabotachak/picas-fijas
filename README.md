# Picas y Fijas — Agente (README)

Descripción
- Este repositorio contiene un agente que juega "Picas y Fijas" (similar a Mastermind) con números de 4 dígitos sin repetir (ej. 0123).

Reglas usadas
- Largo fijo: 4 dígitos.
- Dígitos del 0 al 9, sin repeticiones en el secreto.
- Feedback: `(picas, fijas)` donde:
  - `fijas`: dígitos correctos en la posición correcta.
  - `picas`: dígitos correctos en posición distinta.

Cómo funciona `Agent` (resumen)
- Genera todas las combinaciones posibles (5040) de 4 dígitos sin repetir.
- Primer intento fijo: `0123` (intento informativo).
- Tras cada feedback, filtra las posibilidades dejando sólo las consistentes con la respuesta recibida.
- Selección de la siguiente jugada: estrategia Minimax (tipo Knuth):
  - Para cada candidato `g` computa las "particiones": cuántos secretos darían cada posible feedback si adivináramos `g`.
  - Calcula el "peor caso" (el tamaño de la partición más grande).
  - Elige el `g` que minimiza ese peor caso (es decir, el que garantiza el mejor "corte" de posibilidades en el peor escenario).

Archivos importantes
- `agent.py`: implementación del agente (cálculo de feedback, filtrado y Minimax).
- `environment.py`: entorno sencillo que enfrenta dos agentes y muestra el progreso.

Detalles de `environment.py`
- El archivo crea dos instancias de `Agent` (A y B) y un `Environment` que los conecta.
- Mezcla el orden de los agentes para decidir quién empieza.
- En cada turno, por cada agente:
  - Llama a `agent.compute(percept)` para obtener la siguiente conjetura.
  - Llama a `env.send(sender, guess)` que invoca `respond(guess)` del otro agente y devuelve `(picas, fijas)`.
  - Actualiza el `percept` del agente con el feedback recibido.
  - Si `fijas == 4`, ese agente gana y el juego termina.

Ejemplo de flujo (simplificado):
1. Agent A y B eligen secretos aleatorios.
2. Se elige aleatoriamente quién empieza.
3. Turno 1: agente X hace `guess = compute(None)` (primer intento), recibe feedback y lo guarda.
4. Turno 1: agente Y hace lo mismo.
5. Turnos siguientes: cada agente pasa su `percept` (feedback del último intento) a `compute`.
6. El juego termina cuando un agente obtiene `(picas, fijas) = (0, 4)`.

Cómo ejecutar
Desde la raíz del proyecto ejecuta:

```bash
python3 environment.py
```

Notas y mejoras posibles
- El algoritmo actual prioriza exactitud (mínimo peor caso). Se puede hacer una versión más rápida usando heurísticas (entropía, muestreo) si necesitas rendimiento en simulaciones masivas.
- El `environment.py` no debe modificarse si quieres mantener la integración actual.

Si quieres, puedo añadir ejemplos de ejecución, estadísticas de rendimiento o una versión que permita dígitos repetidos.
