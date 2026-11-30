---
theme: default
title: "Diseño y control de estado para arquitecturas agénticas escalables"
info: "Estado, tokens y trazabilidad en sistemas multiagente. DevFest Ecuador 2026."
author: "[Tu nombre]"
colorSchema: auto
fonts:
  sans: Inter
  mono: JetBrains Mono
htmlAttrs:
  lang: es
transition: slide-left
exportFilename: devfest-ecuador-2026-agentes
layout: cover
block: Apertura
minute: 0–1
---

# Diseño y control de estado para arquitecturas agénticas escalables

Estado, tokens y trazabilidad: tres pilares para que tus agentes no escalen el caos

DevFest Ecuador 2026

<!--
Presentate en 30 segundos. Promesa: te llevás un checklist de 8 preguntas para revisar cualquier sistema multiagente.
Puente: "¿por qué fallan estos sistemas?"
-->

---
block: Apertura
minute: 1–2
---

# Quién soy

<SpeakerCard name="[Tu nombre]" role="[Tu rol]" :facts="['[Dato 1]', '[Dato 2]']" contact="[@handle]" />

<!--
Una frase de por qué te importa este tema. Completá los placeholders antes del evento.
Puente: arrancamos con un dato incómodo.
-->

---
block: Gancho
minute: 2–4
---

# ¿Por qué fallan los sistemas multiagente?

**MAST** (UC Berkeley, NeurIPS 2025): 14 modos de falla en 3 categorías

<v-clicks>

1. Diseño del sistema
2. Desalineación entre agentes
3. Verificación de la tarea

</v-clicks>

> Muchas fallas vienen del **diseño del sistema**, no del modelo. Se arreglan con rediseño, no con más prompt.

<!--
Fuente: arXiv 2503.13657; 7 frameworks analizados, acuerdo entre anotadores κ = 0.88.
Dato de color: ChatDev logra 33.33 % de corrección en ProgramDev.
Puente: y además, cada agente extra cuesta.
-->

---
block: Gancho
minute: 4–5
---

# Más agentes = más tokens = más estado

<div class="grid grid-cols-3 gap-6 mt-10 text-center">
  <div class="stat"><div class="n">1×</div><div>chat</div></div>
  <div class="stat"><div class="n">~4×</div><div>un agente</div></div>
  <div class="stat"><div class="n">~15×</div><div>multiagente</div></div>
</div>

> Sin diseño, escala el caos.

<style>
.stat { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 1.5rem; }
.stat .n { font-size: 3rem; font-weight: 800; color: var(--accent); }
</style>

<!--
Fuente: Anthropic, "How we built our multi-agent research system" (jun 2025).
Matiz: en BrowseComp, el uso de tokens explica 80 % de la varianza de desempeño; esa cifra es de ese benchmark, no de todo sistema.
Pregunta al chat: "¿cuántos agentes tiene el sistema más grande que operaron?" (un número).
Puente: veamos el anti-patrón.
-->

---
block: Problema
minute: 5–8
---

# Anti-patrón: dict compartido + historial completo

```python {all|1-2|3|4}
inv_orders = LlmAgent(name="orders", ..., output_key="findings")
inv_policy = LlmAgent(name="policy", ..., output_key="findings")
investigate = ParallelAgent(name="investigate", sub_agents=[inv_orders, inv_policy])
# + cada agente recibe TODO el historial
```

<v-click>

> *"No atomic read-modify-write ... the last event appended wins."* (docs de ADK)

</v-click>

<!--
CLIP 1 (≈2 min, video mudo): dos corridas con `findings` distinto y un contador de tokens que se dispara.
PAUSA: leer la cita en voz alta.
Fuente: documentación de ADK, estado de sesión.
Puente: tres pilares para arreglarlo.
-->

---
block: Problema
minute: 8–10
---

# Los tres pilares

<div class="grid grid-cols-3 gap-6 mt-10">
  <div class="pil"><h2>1. Estado</h2><p>Consistencia y durabilidad</p></div>
  <div class="pil"><h2>2. Tokens</h2><p>Contexto mínimo, costo por tarea</p></div>
  <div class="pil"><h2>3. Trazabilidad</h2><p>Saber qué y por qué</p></div>
</div>

<style>
.pil { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 1.5rem; }
.pil h2 { color: var(--accent); margin: 0 0 .5rem; }
</style>

<!--
Escenario de la demo: un reclamo de cliente pasa por Clasificador → Investigadores en paralelo → Redactor → Revisor.
Stack agnóstico: Python + ADK + LiteLLM, SQLite, OpenTelemetry → Jaeger, Ollama. Sin cuenta en ninguna nube.
Aclarar: "cada patrón funciona igual sin ADK".
-->

---
layout: section
block: Pilar 1
minute: 10
---

# Pilar 1: estado y consistencia

---
block: Pilar 1
minute: 10–13
---

# Modelo de estado en ADK

| Capa | Qué es |
|---|---|
| **Session** | log ordenado de eventos |
| **State** | datos de trabajo de la sesión |
| **Memory** | almacén buscable entre sesiones |

<v-click>

El estado es durable **solo si viaja en un evento** (`EventActions.state_delta`).
Prefijos: sin prefijo · `user:` · `app:` · `temp:` (nunca se persiste)

</v-click>

<!--
Fuente: documentación oficial de ADK (state, sessions).
Puente: si el estado es un log, ¿cómo evitamos que dos agentes se pisen?
-->

---
block: Pilar 1
minute: 13–16
---

# Patrones de consistencia

| Patrón | Resuelve |
|---|---|
| **Una clave por agente** | carreras en paralelo |
| **Event log append-only** | replay, auditoría |
| **Saga + compensación** | fallas a mitad de flujo |
| **Clave de idempotencia** (`run_id:step`) | reintentos sin duplicar efectos |
| **Escalar a un humano** | agentes con acciones opuestas |

> La compensación es un *undo de negocio*, no un rollback de bytes.

<!--
Fuentes: ADK docs [oficial]; SagaLLM arXiv 2503.11951 [paper]. Event sourcing, snapshots inmutables y escalar a humano vienen de blogs: presentarlos como prácticas, no como estándar.
Trade-off de una clave por agente: hace falta un paso de merge explícito.
-->

---
block: Pilar 1
minute: 16–19
---

# Checkpoint y reanudación

```python
app = App(
    name="complaints",
    root_agent=orchestrator,
    resumability_config=ResumabilityConfig(is_resumable=True),
)
session_service = DatabaseSessionService(db_url="sqlite+aiosqlite:///sessions.db")
# efectos externos: idempotency key f"{run_id}:{step}"
```

<v-click>

Ctrl+C a mitad del flujo → `run_async(..., invocation_id=...)` **sin** `new_message` → los pasos terminados no se repiten.

</v-click>

<!--
CLIP 2 (≈3 min): correr, Ctrl+C, reanudar, mostrar tabla `events` de SQLite.
PAUSA antes del Ctrl+C: preguntar al público "¿qué pasa ahora?".
Aviso: con InMemorySessionService un reinicio pierde todo; la durabilidad depende del session store.
Fuente: ADK docs + blog Google Developers (12 mayo 2026).
-->

---
clicks: 1
block: Pilar 1
minute: 19–20
---

# Quiz 1

Dos agentes en un `ParallelAgent` escriben la **misma** `output_key`. ¿Qué pasa?

<Quiz :options="['Se fusionan los dos resultados', 'Gana el último evento agregado', 'ADK lanza una excepción']" :answer="1" why="No hay read-modify-write atómico: last event appended wins." :reveal="$clicks > 0" />

<!--
Esperá 5–10 respuestas en el chat (A/B/C), después click para revelar.
Puente: ahora el segundo pilar, el que más se siente en la factura.
-->

---
layout: section
block: Pilar 2
minute: 20
---

# Pilar 2: control de tokens

---
block: Pilar 2
minute: 20–23
---

# El contexto es una vista compilada

> *"Throwing more tokens at the problem buys time, but it doesn't change the shape of the curve."* (Google)

<v-clicks>

- **Separate storage from presentation**
- **Explicit transformations**
- **Scope by default:** cada llamada ve el mínimo contexto necesario
- Archivos grandes como *handles* (`LoadArtifactsTool`), no en el prompt

</v-clicks>

<!--
Fuente: Google Developers Blog, "Architecting efficient context-aware multi-agent framework for production" (4 dic 2025).
Dato sobre costo cuadrático de un loop ingenuo: viene de blogs de proveedor; verificar antes de citar con cifras.
-->

---
block: Pilar 2
minute: 23–26
---

# Palancas concretas

```python
class Classification(BaseModel):          # handoff tipado, no historial
    category: str
    priority: Literal["low", "medium", "high"]
    summary: str

classifier = LlmAgent(model=LiteLlm(model="ollama_chat/<modelo-chico>"),
                      output_schema=Classification, output_key="classification", ...)
```

<v-clicks>

- Handoff estructurado + **modelo chico** para pasos rutinarios
- `EventsCompactionConfig` y `ContextCacheConfig` (ojo: compactar rompe el caché)
- **Presupuesto por agente y por run**, con corte

</v-clicks>

<!--
Fuentes: Microsoft Learn (handoff estructurado, esquemas por agente); ADK docs (compactación, caché).
Presupuesto/corte: patrón común, no estándar.
-->

---
block: Pilar 2
minute: 26–28
---

# Corte por presupuesto y contrapunto honesto

```python
def enforce_budget(callback_context, llm_request):   # before_model_callback
    if callback_context.state.get("tokens_used", 0) > RUN_BUDGET:
        return LlmResponse(...)   # devolver respuesta salta la llamada al modelo
```

> Comprimir de más pierde contexto y puede **subir las iteraciones totales**. El objetivo es costo **por tarea resuelta**, no por llamada.

<!--
CLIP 3 (≈3 min): tabla antes/después con tokens por agente y totales, costo estimado, corte en acción.
PAUSA en la tabla antes/después. No inventes el % de reducción: usá el que mida tu demo.
Pendiente de validar al construir la demo: before_model_callback + LlmResponse para el corte.
Fuente del contrapunto: The New Stack, Augment (blogs: verificar).
-->

---
layout: section
block: Pilar 3
minute: 28
---

# Pilar 3: trazabilidad

---
block: Pilar 3
minute: 28–32
---

# OpenTelemetry GenAI semconv

- Estado: **Development** (solo atributos genéricos son Stable)
- Spans de agente: `invoke_agent`, `invoke_workflow`, `plan`, `execute_tool`
- Atributos clave: `gen_ai.conversation.id`, `gen_ai.usage.input_tokens` / `output_tokens`, `gen_ai.agent.name`

```python
provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint="http://localhost:4318/v1/traces")))
```

<!--
Fuente: repo open-telemetry/semantic-conventions-genai (las convenciones se mudaron ahí; la fecha exacta, 12 jun 2026, es de un blog: verificar).
ADK emite invoke_agent, invoke_workflow, execute_tool y call_llm; exporta a Cloud Trace o cualquier OTLP.
CLIP 4 (≈2–3 min): árbol en Jaeger con atributos gen_ai.usage.* y gen_ai.conversation.id.
-->

---
block: Pilar 3
minute: 32–34
---

# Más allá de los traces

<v-clicks>

- **Correlación:** un `run_id` en el estado, en los spans y en el log de eventos
- **Replay:** con un log append-only reconstruís *por qué* decidió, no solo *qué* hizo
- Sessions y Memory Bank no escriben logs de runtime en Cloud Logging: apoyate en traces y logs estructurados

</v-clicks>

<!--
El último punto viene de un blog: verificar contra la documentación de Google Cloud.
Demo: búsqueda por run_id en Jaeger y replay desde el event log.
-->

---
clicks: 1
block: Pilar 3
minute: 34–36
---

# Privacidad: ¿qué hay en tu span?

Sin configurar telemetría, ¿dónde aparece el mensaje completo del usuario?

<Quiz :options="['En ningún lado, ADK lo oculta', 'En el span call_llm (gcp.vertex.agent.llm_request)', 'Solo en el log de eventos']" :answer="1" why="Se controla con TelemetryConfig vía RunConfig.telemetry. Trazabilidad no es volcar PII." :reveal="$clicks > 0" />

<!--
PAUSA en el span call_llm de Jaeger con el mensaje visible.
Fuente: código de google/adk-python. Verificá el nombre del atributo contra la versión que fijes en pyproject.toml.
-->

---
block: Cierre
minute: 36–38
---

# Arquitectura de referencia

```text
complaint ► Orchestrator (SequentialAgent)
            Classifier ► ParallelAgent[Inv-A | Inv-B] ► Writer ► Reviewer
              │ state_delta (1 clave/agente)
              │ handoff tipado (Pydantic)
              │ budget callbacks
              ▼
   Event log append-only   Token budget + routing   OTel spans
   (SQLite → Postgres)     (LiteLLM)                (invoke_agent, execute_tool)
              └──────── run_id correlaciona todo ────────► Jaeger / OTLP
```

<!--
Resumí: estado en un log, contexto mínimo tipado, todo con run_id.
-->

---
block: Cierre
minute: 38–40
---

# Checklist final

<v-clicks>

1. ¿Cada agente escribe en su propia clave?
2. ¿El estado vive en un log durable?
3. ¿Efectos externos con idempotencia y compensación?
4. ¿Handoff = contrato tipado, no historial?
5. ¿Presupuesto de tokens por agente y por run, con corte?
6. ¿Pasos rutinarios en modelo chico?
7. ¿Cada span lleva `run_id` y conteo de tokens?
8. ¿Revisaste qué datos sensibles llegan a tus traces?

</v-clicks>

<!--
Sacá foto de esta slide. Puente: preguntas.
-->

---
layout: end
block: Q&A
minute: 40–45
---

# Preguntas

[Tu contacto / QR]

<!--
Leé las preguntas acumuladas en el chat. Cerrá con el contacto.
-->
