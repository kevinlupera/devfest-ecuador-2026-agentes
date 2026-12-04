# Demo: trazabilidad y control de estado en arquitecturas agénticas

Un reclamo de cliente pasa por varios agentes (clasificador, investigadores en paralelo, reembolsador, redactor) y termina en un reembolso que confirma el backend, no el LLM. Todo queda trazado en Arize Phoenix. Además, `patrones/` contiene un kit de patrones independiente del framework, con pruebas que inyectan la falla.

## ¿Qué necesitás?

1. ¿Necesitás un agente o alcanza un workflow? Si los pasos son fijos y conocidos de antemano, usá un workflow (código determinista).
2. ¿Necesitás varios agentes o alcanza uno con herramientas? Si una sola instrucción con herramientas resuelve la tarea, usá un solo agente.
3. Si necesitás varios agentes, aplicá los cinco patrones de abajo.

## Ejecutar

```bash
uvx --from arize-phoenix phoenix serve   # trazas en http://localhost:6006
ollama pull qwen2.5:7b
uv run app.py
```

## Pruebas

```bash
uv run pytest
```

No requieren red, LLM ni Phoenix.

## Fichas de patrones

Referencia de fallas: MAST, arXiv 2503.13657 (categorías: especificación y diseño del sistema, desalineación entre agentes, verificación de la tarea).

### 1. Una clave por agente + unión

- **Problema:** agentes en paralelo que escriben la misma clave del estado se pisan; gana la última escritura.
- **Cuándo usarlo:** agentes paralelos que alimentan a un paso posterior.
- **Cuándo NO:** un único agente, o un flujo secuencial donde solo uno escribe.
- **Falla de MAST que previene:** ignorar el aporte de otro agente (desalineación entre agentes) y pérdida de información.
- **Implementación:** [`patrones/estado_por_agente.py`](patrones/estado_por_agente.py) (`escribir_propio`, `unir`, y `escribir_compartido` como anti-patrón).
- **Test:** [`tests/test_estado_por_agente.py`](tests/test_estado_por_agente.py)

### 2. Checkpoint y reanudación

- **Problema:** una caída a mitad de la ejecución obliga a repetir pasos ya hechos, algunos con costo o efectos.
- **Cuándo usarlo:** ejecuciones largas o con pasos que cobran o escriben.
- **Cuándo NO:** pasos baratos, puros y rápidos; reintentar todo sale más simple.
- **Falla de MAST que previene:** repetición de pasos y pérdida del historial de la conversación.
- **Implementación:** [`patrones/checkpoint.py`](patrones/checkpoint.py) (`Checkpoint`, `reanudar`).
- **Test:** [`tests/test_checkpoint.py`](tests/test_checkpoint.py)

### 3. Idempotencia en el backend

- **Problema:** un reintento o una llamada concurrente repite el efecto (dos reembolsos).
- **Cuándo usarlo:** toda acción con efecto externo que pueda reintentarse.
- **Cuándo NO:** lecturas, o acciones que por naturaleza se pueden repetir sin efecto.
- **Falla de MAST que previene:** repetición de pasos. Además, la confirmación la da el backend y no el LLM, lo que se acerca a la verificación de la tarea.
- **Implementación:** [`patrones/idempotencia.py`](patrones/idempotencia.py) (`Reembolsos.emitir`; clave `"{id_ejecucion}:{paso}"` con restricción UNIQUE).
- **Test:** [`tests/test_idempotencia.py`](tests/test_idempotencia.py)

### 4. Presupuesto de tokens con corte

- **Problema:** un agente en bucle o verboso consume tokens sin límite.
- **Cuándo usarlo:** cualquier ejecución con modelos de pago o latencia acotada.
- **Cuándo NO:** tareas cortas con costo ya acotado por diseño.
- **Falla de MAST que previene:** no corresponde a un modo de MAST; previene costo descontrolado.
- **Implementación:** [`patrones/presupuesto.py`](patrones/presupuesto.py) (`Presupuesto.consumir`, `PresupuestoExcedido`). Al excederse se lanza la excepción y el consumo rechazado no se registra.
- **Test:** [`tests/test_presupuesto.py`](tests/test_presupuesto.py)

### 5. ID de ejecución en cada span

- **Problema:** sin un ID común no se puede reconstruir qué pasó en una ejecución concreta.
- **Cuándo usarlo:** siempre que haya más de un paso o agente.
- **Cuándo NO:** scripts de una sola llamada sin trazas.
- **Falla de MAST que previene:** no corresponde a un modo de MAST; es la condición para poder verificar la tarea y detectar verificación ausente o incompleta.
- **Implementación:** [`patrones/trazas.py`](patrones/trazas.py) (`iniciar_span`, `verificar_id_ejecucion`; atributo `run_id`, tokens en `tokens.entrada` y `tokens.salida`).
- **Test:** [`tests/test_trazas.py`](tests/test_trazas.py)
