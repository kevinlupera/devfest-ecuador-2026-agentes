---
theme: default
title: "Diseño y control de estado para arquitecturas agénticas escalables"
info: "Estado, tokens y trazabilidad en sistemas multiagente. DevFest Ecuador 2026."
author: "Kevin Lupera"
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

Kevin Lupera · DevFest Ecuador 2026

<!--
Presentate en 30 segundos. Promesa: te llevás un checklist de 8 preguntas para revisar cualquier sistema multiagente.
Puente: "¿por qué fallan estos sistemas?"
-->

---
block: Apertura
minute: 1–2
---

# Quién soy

<SpeakerCard name="Kevin Lupera" role="Engineering Manager en Alegra" :facts="['AWS Community Builder', 'AWS Certified x4', 'En las comunidades encuentras personas increíbles, aprendizaje y oportunidades', 'Comparte tus errores en charlas y posts: pueden ayudar a alguien más o a tu yo más joven']" contact="LinkedIn · @kevinlupera" />

<!--
Una frase de por qué te importa este tema.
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

<img src="./diagrams/antipattern.svg" class="diagram sm" alt="Diagrama: antipattern" />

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
minute: 13–15
---

# Patrón: una clave por agente + merge explícito

<img src="./diagrams/one-key.svg" class="diagram sm" alt="Diagrama: one-key" />

> Nadie pisa a nadie: cada escritura es un evento, y el log permite **replay y auditoría**.

<!--
Fuentes: ADK docs [oficial]; SagaLLM arXiv 2503.11951 [paper]. Event sourcing, snapshots inmutables y escalar a humano vienen de blogs: presentarlos como prácticas, no como estándar.
Trade-off de una clave por agente: hace falta un paso de merge explícito.
-->

---
block: Pilar 1
minute: 15–16
---

# Patrón: saga + compensación + idempotencia

<img src="./diagrams/saga.svg" class="diagram sm" alt="Diagrama: saga" />

<v-clicks>

- Compensación en **orden inverso**: es un *undo de negocio*, no un rollback de bytes
- Clave `run_id:step`: reintentar un paso **no duplica** el efecto

</v-clicks>

<!--
Fuente: SagaLLM, arXiv 2503.11951 [paper]. Idempotencia: práctica estándar de sistemas distribuidos.
Escalar a humano: AAIF (blog, verificar).
Puente: ¿y si el proceso entero se cae?
-->

---
block: Pilar 1
minute: 16–19
---

# Checkpoint y reanudación

<img src="./diagrams/checkpoint.svg" class="diagram" alt="Diagrama: checkpoint" />

<!--
Config: App(resumability_config=ResumabilityConfig(is_resumable=True)) + DatabaseSessionService("sqlite+aiosqlite:///sessions.db").
Sin esa config, reanudar un root SequentialAgent solo con invocation_id lanza ValueError.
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

<img src="./diagrams/handoff.svg" class="diagram xs" alt="Diagrama: handoff" />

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

<img src="./diagrams/budget.svg" class="diagram sm" alt="Diagrama: budget" />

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

<img src="./diagrams/otel.svg" class="diagram" alt="Diagrama: otel" />

Estado de la spec: **Development**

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

<img src="./diagrams/run-id.svg" class="diagram xs" alt="Diagrama: run-id" />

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

<img src="./diagrams/architecture.svg" class="diagram" alt="Diagrama: architecture" />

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
block: Q&A
minute: 40–45
---

# Preguntas

<div class="qa">
  <div>
    <p class="big">¡Gracias!</p>
    <p>Kevin Lupera · Engineering Manager en Alegra</p>
    <p><a href="https://linktr.ee/kevinlupera">linktr.ee/kevinlupera</a></p>
  </div>
  <img src="./images/linktree-qr.svg" alt="QR a linktr.ee/kevinlupera" class="qr" />
</div>

<style>
.qa { display: flex; align-items: center; justify-content: space-between; gap: 2rem; margin-top: 1rem; }
.qa .big { font-size: 2.2rem; font-weight: 800; color: var(--fg); margin: 0 0 .5rem; }
.qa .qr { width: 190px; height: 190px; background: #fff; padding: 10px; border-radius: 12px; }
</style>

<!--
Leé las preguntas acumuladas en el chat. Cerrá con el contacto.
-->
