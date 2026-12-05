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
Puente: antes del dato incómodo, pongámonos de acuerdo en qué es un agente.
-->

---
block: Bases
minute: 2–3
---

# ¿Qué es un agente?

<img src="./diagrams/agent-loop.svg" class="diagram sm" alt="Diagrama: el modelo decide una acción, llama una herramienta, recibe la observación y repite hasta responder" />

<div v-click class="grid grid-cols-3 gap-4 mt-4 text-center">
  <div class="kind"><b>Chat</b><br>responde una vez</div>
  <div class="kind"><b>Workflow</b><br>el código decide los pasos</div>
  <div class="kind hot"><b>Agente</b><br>el modelo elige el paso</div>
</div>

<style>
.kind { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: .45rem .6rem; font-size: .9em; line-height: 1.35; }
.kind.hot { border-color: var(--accent); }
.kind.hot b { color: var(--accent); }
</style>

<!--
Definición en una frase: un modelo que, en un ciclo, elige qué herramienta usar hasta cumplir un objetivo.
Recorrer el diagrama: el cliente pregunta, el modelo decide llamar consultar_pedido, lee la observación y recién ahí responde.
El estado es lo que ya sabe entre vuelta y vuelta: ahí empieza el Pilar 1.
En ADK esto es un LlmAgent con tools; en LangGraph, un nodo con tool calling. El ciclo es el mismo.
Puente: ¿y si un solo agente no alcanza?
-->

---
block: Bases
minute: 3–4
---

# ¿Y multiagente?

<img src="./diagrams/multi-agent.svg" class="diagram xs" alt="Diagrama: un orquestador reparte el reclamo entre agentes especialistas y une sus resultados en la respuesta" />

<div v-click class="grid grid-cols-3 gap-4 mt-4 text-center">
  <div class="kind"><b>Secuencial</b><br>A → B → C</div>
  <div class="kind"><b>Paralelo</b><br>A ∥ B, luego se unen</div>
  <div class="kind"><b>Orquestador</b><br>uno reparte y une</div>
</div>

<v-click>

> Sumar agentes compra **especialización y paralelismo**. Se paga en **coordinación**.

</v-click>

<style>
.kind { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: .45rem .6rem; font-size: .9em; line-height: 1.35; }
</style>

<!--
Por qué partir: cada agente tiene un rol acotado, sus herramientas y su propio contexto, más corto que uno que lo hace todo.
Los tres patrones de abajo existen en ADK como agentes de flujo: SequentialAgent, ParallelAgent y LoopAgent; el orquestador es un LlmAgent con sub_agents. La demo combina los tres.
Contrapunto honesto: si un agente con buenas herramientas alcanza, no lo partas.
La coordinación es justo donde aparecen los tres pilares: quién escribe el estado, cuánto contexto viaja, cómo seguimos el rastro.
Puente: y esa coordinación falla más de lo que creemos.
-->

---
block: Gancho
minute: 4–5
---

# ¿Por qué fallan los sistemas multiagente?

<p class="src">MAST · UC Berkeley · NeurIPS 2025 · 7 frameworks analizados · <b>14 modos de falla</b></p>

<div class="grid grid-cols-3 gap-5 mt-6">
  <div v-click class="fail">
    <div class="tag">Especificación y diseño</div>
    <p class="ex">“Un agente ignora su rol o repite pasos que ya hizo”</p>
    <div class="fix">→ Estado explícito y roles acotados</div>
  </div>
  <div v-click class="fail">
    <div class="tag">Desalineación entre agentes</div>
    <p class="ex">“Un agente se guarda información o ignora lo que dijo otro”</p>
    <div class="fix">→ Traspaso como contrato, no como charla</div>
  </div>
  <div v-click class="fail">
    <div class="tag">Verificación</div>
    <p class="ex">“Termina antes de tiempo o nadie revisa el resultado”</p>
    <div class="fix">→ El backend confirma, la traza lo demuestra</div>
  </div>
</div>

<v-click>

> Estas fallas no se arreglan con **más prompt**. Se arreglan con **diseño**.

</v-click>

<style>
.src { opacity: .75; margin-top: .25rem; }
.fail { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 1.1rem 1.2rem; display: flex; flex-direction: column; gap: .6rem; }
.fail .tag { font-weight: 800; color: var(--accent); font-size: 1.05rem; }
.fail .ex { font-style: italic; margin: 0; flex: 1; }
.fail .fix { font-weight: 600; font-size: .9rem; }
</style>

<!--
Cada tarjeta: leer el ejemplo como si te hubiera pasado a vos. Preguntar: "¿a quién le pasó alguna?".
Ejemplos tomados de los modos de MAST: disobey role specification / step repetition; information withholding / ignored other agent's input; premature termination / no or incomplete verification.
Fuente: arXiv 2503.13657; 7 frameworks analizados, acuerdo entre anotadores κ = 0.88.
Dato de color: ChatDev logra 33.33 % de corrección en ProgramDev.
Puente: y además, cada agente extra cuesta.
-->

---
block: Gancho
minute: 5–6
---

# Cada agente que sumás multiplica algo

<p class="src">Tokens consumidos, comparados con una conversación de chat · Anthropic, 2025</p>

<div class="bars">
  <div class="row"><span class="lbl">Chat</span><div class="track"><div class="bar" style="width:6%"></div><b>1×</b></div></div>
  <div v-click class="row"><span class="lbl">Un agente</span><div class="track"><div class="bar" style="width:24%"></div><b>~4×</b></div></div>
  <div v-click class="row"><span class="lbl">Multiagente</span><div class="track"><div class="bar hot" style="width:88%"></div><b>~15×</b></div></div>
</div>

<div v-click class="grid grid-cols-3 gap-4 mt-8 text-center">
  <div class="mult"><b>Más tokens</b><br>más costo por tarea</div>
  <div class="mult"><b>Más estado</b><br>más escrituras que coordinar</div>
  <div class="mult"><b>Más pasos</b><br>más lugares donde perder el rastro</div>
</div>

<style>
.src { opacity: .75; margin-top: .25rem; }
.bars { display: flex; flex-direction: column; gap: .9rem; margin-top: 1.8rem; }
.row { display: grid; grid-template-columns: 8rem 1fr; align-items: center; gap: 1rem; }
.track { display: flex; align-items: center; gap: .8rem; }
.row .bar { height: 1.6rem; border-radius: 6px; background: var(--line); }
.row .bar.hot { background: var(--accent); }
.row b { font-size: 1.4rem; color: var(--accent); }
.mult { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: .9rem; }
</style>

<!--
Fuente: Anthropic, "How we built our multi-agent research system" (jun 2025).
Matiz: en BrowseComp, el uso de tokens explica 80 % de la varianza de desempeño; esa cifra es de ese benchmark, no de todo sistema.
Pregunta al chat: "¿cuántos agentes tiene el sistema más grande que operaron?" (un número).
Las tres tarjetas de abajo son los tres pilares de la charla: tokens, estado, trazabilidad.
Puente: veamos el anti-patrón.
-->

---
block: Problema
minute: 6–8
---

# Anti-patrón: todo compartido, nada con dueño

<img src="./diagrams/antipattern.svg" class="diagram sm" alt="Diagrama: dos agentes en paralelo escriben el mismo campo y reciben todo el historial" />

<v-clicks>

- **Mismo campo para dos agentes:** el último pisa al primero y nadie se entera
- **Todo el historial a cada agente:** más tokens en cada llamada, sin mejorar la respuesta

</v-clicks>

<!--
CLIP 1 (≈2 min, video mudo): dos corridas con resultados distintos y un contador de tokens que se dispara.
Caso: mesa de ayuda de un e-commerce. El agente de políticas pisa lo que encontró el de pedidos: el cliente recibe una respuesta sin datos de su pedido.
Para quien pregunte por ADK: la documentación lo dice textual: "No atomic read-modify-write ... the last event appended wins".
Pasa igual en cualquier framework con estado compartido mutable.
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
Stack agnóstico: Python + ADK + LiteLLM, SQLite, OpenTelemetry → Phoenix, Ollama. Sin cuenta en ninguna nube.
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

# Cuatro tipos de estado, cuatro dueños

| Tipo | Qué guarda | Dónde vive |
|---|---|---|
| **Ejecución** | en qué paso va la tarea | registro durable de eventos |
| **Conversación** | qué pidió el usuario | sesión |
| **Memoria** | preferencias y aprendizajes | almacén buscable |
| **Sistema** | pedidos, pagos, inventario | tu backend: **fuente de verdad** |

<v-click>

> El agente **propone**, el backend **confirma**. Ningún framework cambia eso.

</v-click>

<!--
Error común: guardar toda la conversación y llamarla "estado". Son cuatro cosas distintas, con dueños y durabilidad distintas.
Equivalencias para preguntas: en ADK son Session/State/Memory (el estado es durable solo si viaja en un evento); en LangGraph, checkpointer por hilo y store de largo plazo. El concepto es el mismo.
Puente: si el estado de ejecución es un registro de eventos, ¿cómo evitamos que dos agentes se pisen?
-->

---
block: Pilar 1
minute: 13–15
---

# Patrón: una clave por agente + unión explícita

<img src="./diagrams/one-key.svg" class="diagram sm" alt="Diagrama: una clave por agente y unión explícita" />

> Nadie pisa a nadie: cada escritura es un evento, y el registro permite **reproducir y auditar**.

<!--
Fuentes: ADK docs [oficial]; SagaLLM arXiv 2503.11951 [paper]. Event sourcing, snapshots inmutables y escalar a humano vienen de blogs: presentarlos como prácticas, no como estándar.
Costo de una clave por agente: hace falta un paso de unión explícito.
-->

---
block: Pilar 1
minute: 15–16
---

# Patrón: saga + compensación + idempotencia

<img src="./diagrams/saga.svg" class="diagram sm" alt="Diagrama: reembolso con compensación en orden inverso" />

<v-clicks>

- Si un paso falla, se deshace lo hecho en **orden inverso**: se anula el negocio, no se revierten bytes
- Reintentar un paso **no repite el efecto**: el backend lo reconoce y devuelve el resultado anterior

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

# Guardar el avance y reanudar sin repetir

<img src="./diagrams/checkpoint.svg" class="diagram" alt="Diagrama: apertura de cuenta bancaria que se reanuda sin repetir pasos" />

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

Dos agentes trabajan en paralelo y guardan su resultado en el **mismo lugar** del estado compartido. ¿Qué pasa?

<Quiz :options="['Los resultados se combinan', 'Gana el último que escribe y el otro se pierde sin error', 'El sistema detecta el conflicto y avisa']" :answer="1" why="Sin dueño por clave ni escritura atómica, uno pisa al otro en silencio. Solución de diseño: una clave por agente + unión explícita." :reveal="$clicks > 0" />

<!--
Esperá 5–10 respuestas en el chat (A/B/C), después click para revelar.
Para quien usa ADK: es el caso de dos agentes en un ParallelAgent con la misma output_key (last event appended wins).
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

> *"Agregar más tokens al problema compra tiempo, pero no cambia la forma de la curva."* (Google, traducido)

<v-clicks>

- **Separar lo que se guarda de lo que ve el modelo**
- **Transformaciones explícitas** del historial al prompt
- **Alcance mínimo por defecto:** cada llamada ve solo lo que necesita
- Archivos grandes como **referencias**, no dentro del prompt

</v-clicks>

<!--
Fuente: Google Developers Blog, "Architecting efficient context-aware multi-agent framework for production" (4 dic 2025).
Dato sobre costo cuadrático de un loop ingenuo: viene de blogs de proveedor; verificar antes de citar con cifras.
-->

---
block: Pilar 2
minute: 23–25
---

# Palancas concretas

<img src="./diagrams/handoff.svg" class="diagram xs" alt="Diagrama: traspaso tipado entre clasificador e investigadores" />

<v-clicks>

- Traspaso estructurado + **modelo chico** para pasos rutinarios
- Compactar el historial viejo y cachear el contexto estable (ojo: compactar invalida el caché)
- **Presupuesto por agente y por ejecución**, con corte

</v-clicks>

<!--
Fuentes: Microsoft Learn (handoff estructurado, esquemas por agente); ADK docs (compactación, caché).
Presupuesto/corte: patrón común, no estándar.
-->

---
block: Pilar 2
minute: 25–27
---

# Corte por presupuesto y contrapunto honesto

<img src="./diagrams/budget.svg" class="diagram sm" alt="Diagrama: corte por presupuesto de tokens en un agente de soporte" />

> Comprimir de más pierde contexto y puede **subir las iteraciones totales**. El objetivo es costo **por tarea resuelta**, no por llamada.

<!--
CLIP 3 (≈3 min): tabla antes/después con tokens por agente y totales, costo estimado, corte en acción.
PAUSA en la tabla antes/después. No inventes el % de reducción: usá el que mida tu demo.
Pendiente de validar al construir la demo: before_model_callback + LlmResponse para el corte.
Fuente del contrapunto: The New Stack, Augment (blogs: verificar).
-->

---
clicks: 1
block: Pilar 2
minute: 27–28
---

# Quiz 2

Tu sistema multiagente cuesta mucho. ¿Qué métrica te dice si el **diseño** mejoró?

<Quiz :options="['Costo por llamada al modelo', 'Tokens por agente', 'Costo por tarea resuelta']" :answer="2" why="Comprimir de más baja el costo por llamada pero sube las iteraciones. Lo que importa es cuánto cuesta resolver la tarea." :reveal="$clicks > 0" />

<!--
Esperá respuestas en el chat (A/B/C), después click para revelar.
Puente: si no lo podés medir, no lo podés controlar. Tercer pilar.
-->

---
layout: section
block: Pilar 3
minute: 28
---

# Pilar 3: trazabilidad

---
block: Pilar 3
minute: 28–29
---

# Así se ve una traza bien hecha

<TraceWaterfall :step="$clicks" />

<v-clicks>

- Cada llamada al modelo lleva sus **tokens**: el costo se ve por agente, no solo en la factura
- El efecto real (`emitir_reembolso`) lo **confirma el backend**: la traza es la evidencia

</v-clicks>

<p class="src">Basado en las convenciones de OpenTelemetry para IA generativa (todavía en desarrollo)</p>

<style>
.src { font-size: .75rem; opacity: .7; }
</style>

<!--
Ilustrativo: el caso ideal. Después de esto mostrás el trace real en Phoenix.
Click 1: aparecen los tokens por span. Click 2: se apagan los LLM spans y quedan las herramientas: la verdad está en lo que el backend confirmó.
Fuente: repo open-telemetry/semantic-conventions-genai (las convenciones se mudaron ahí; la fecha exacta, 12 jun 2026, es de un blog: verificar).
ADK emite invoke_agent, invoke_workflow, execute_tool y call_llm; exporta a Cloud Trace o cualquier OTLP.
CLIP 4 (≈2–3 min): árbol en Phoenix con atributos gen_ai.usage.* y gen_ai.conversation.id.
-->

---
block: Pilar 3
minute: 29–31
---

# La traza real en Phoenix

<video src="./images/phoenix-trazas.mp4" class="clip" controls muted playsinline></video>

<!--
CLIP 4 (41 s, real): demo/app.py con Ollama (qwen2.5:7b) y Phoenix local. Se ve el árbol de agentes, los tokens por llamada y la herramienta emitir_reembolso.
Cómo reproducirlo: ver demo/README.md.
-->

<style>
.clip { display: block; margin: .5rem auto 0; max-height: 360px; max-width: 100%; border-radius: 12px; border: 1px solid var(--line); }
</style>

---
clicks: 1
block: Pilar 3
minute: 31–32
---

# El agente dice una cosa, el backend otra

<div class="grid grid-cols-2 gap-4 mt-4">
  <div><p class="cap">1.er intento · el backend responde <b>confirmado</b></p><img src="./images/phoenix-confirmado.png" class="shot" alt="Traza en Phoenix: emitir_reembolso responde confirmado" /></div>
  <div><p class="cap">Reintento · el backend responde <b>ya_procesado</b></p><img src="./images/phoenix-ya-procesado.png" class="shot" alt="Traza en Phoenix: emitir_reembolso responde ya_procesado" /></div>
</div>

<div v-click>

> El agente le dijo al cliente *"Se ha emitido el reembolso"*. El backend no lo repitió: **la traza es la prueba**.

</div>

<style>
.cap { font-size: .8rem; margin: 0 0 .3rem; }
.shot { border-radius: 10px; border: 1px solid var(--line); width: 100%; height: 200px; object-fit: cover; object-position: 0 92%; }
</style>

<!--
Esto pasó de verdad corriendo la demo: el modelo inventó también "5 a 7 días hábiles", que el backend nunca dijo.
Mensaje: el LLM propone y redacta; la verdad está en lo que el backend confirmó. Sin la traza no lo sabrías.
-->

---
block: Pilar 3
minute: 32–34
---

# Más allá de las trazas

<img src="./diagrams/run-id.svg" class="diagram xs" alt="Diagrama: el ID de ejecución une estado, registro, trazas y ticket" />

<v-clicks>

- **Correlación:** el mismo ID de ejecución en el estado, en las trazas y en el registro de eventos
- **Reproducción:** con un registro que solo se agrega reconstruís *por qué* decidió, no solo *qué* hizo
- **Evidencia:** el ticket del CRM y el reembolso llevan el mismo ID: auditar sin adivinar

</v-clicks>

<!--
El último punto viene de un blog: verificar contra la documentación de Google Cloud.
Demo: búsqueda por run_id en Phoenix y replay desde el event log.
-->

---
block: Pilar 3
minute: 34–35
---

# Soñar: el agente aprende de su propio registro

<div class="grid grid-cols-3 gap-5 mt-6">
  <div class="step"><div class="tag">1 · Registro</div><p>Sesiones y eventos guardados de forma durable</p></div>
  <div v-click class="step"><div class="tag">2 · Reflexión offline</div><p>Cuando nadie lo usa, relee el registro y detecta errores</p></div>
  <div v-click class="step"><div class="tag">3 · Memoria mejor</div><p>Corrige notas, crea nuevas y decide qué precargar</p></div>
</div>

<v-click>

> **Sin registro durable no hay nada que soñar.** Y cuidado: cuesta cómputo, y una nota equivocada viaja a todas las sesiones futuras.

</v-click>

<p class="src">Conocimiento ≠ memoria: <i>Building Applications with AI Agents</i> (Albada, O'Reilly) · Dreaming: Anthropic, "The components of agent memory" (2026)</p>

<style>
.step { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 1rem 1.2rem; }
.step .tag { font-weight: 800; color: var(--accent); }
.step p { margin: .4rem 0 0; }
.src { font-size: .75rem; opacity: .7; margin-top: 1.2rem; }
</style>

<!--
Idea: el mismo log de eventos del Pilar 1 sirve para que el agente "duerma" y consolide memoria, como el cerebro durante el sueño.
Cita: "reflecting on logs to fix mistakes or produce new notes and representations" (Anthropic, nov 2026).
Riesgos del post: requiere cómputo; notas inyectadas gastan tokens y un error se arrastra a cada sesión; validar notas contra el transcript original.
El libro de Albada separa conocimiento (RAG) de memoria (historia del agente); NO atribuir "dreaming" al libro.
Puente: ¿y qué hay dentro de ese log y de esos spans?
-->

---
clicks: 1
block: Pilar 3
minute: 35–36
---

# Privacidad: ¿qué hay en tus trazas?

Activaste trazas en tu sistema de agentes con la configuración por defecto. ¿Qué viaja en tus trazas?

<Quiz :options="['Solo metadatos: tiempos y tokens', 'El prompt completo, incluido lo que escribió el usuario', 'Nada, hasta que lo configures']" :answer="1" why="Trazabilidad no es volcar PII. Qué se registra es una decisión de diseño, no un default." :reveal="$clicks > 0" />

<!--
PAUSA en el span call_llm de Phoenix con el mensaje visible.
En ADK aparece en gcp.vertex.agent.llm_request y se controla con TelemetryConfig vía RunConfig.telemetry.
Fuente: código de google/adk-python. Verificá el nombre del atributo contra la versión que fijes en pyproject.toml.
-->

---
block: Cierre
minute: 36–38
---

# Arquitectura de referencia

<img src="./diagrams/architecture.svg" class="diagram" alt="Diagrama: arquitectura de referencia" />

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
2. ¿El estado vive en un registro durable?
3. ¿Efectos externos con idempotencia y compensación?
4. ¿El traspaso entre agentes es un contrato tipado, no el historial?
5. ¿Presupuesto de tokens por agente y por run, con corte?
6. ¿Los pasos rutinarios usan un modelo chico?
7. ¿Cada traza lleva el ID de ejecución y el consumo de tokens?
8. ¿Revisaste qué datos sensibles llegan a tus trazas?

</v-clicks>

<!--
Sacá foto de esta slide. Puente: preguntas.
-->

---
block: Cierre
minute: 40
---

# Llevate el kit

<div class="kit">
  <div>
    <ul>
      <li><b>Árbol de decisión:</b> ¿necesitás un agente o alcanza un flujo fijo?</li>
      <li><b>Cinco patrones</b> con un caso real de empresa, cuándo usarlos y cuándo no</li>
      <li><b>Código y tests</b> que rompen el sistema a propósito y prueban que el patrón aguanta</li>
      <li><b>Rúbrica de 0 a 16</b> para evaluar tu propio sistema hoy</li>
    </ul>
  </div>
  <img src="./images/llevate-qr.svg" alt="QR a la página para llevar" class="qr" />
</div>

<style>
.kit { display: flex; align-items: center; justify-content: space-between; gap: 2rem; margin-top: 1.5rem; }
.kit li { margin: .6rem 0; }
.kit .qr { width: 200px; height: 200px; background: #fff; padding: 10px; border-radius: 12px; flex-shrink: 0; }
</style>

<!--
Dejá el QR 20 segundos. La página tiene la rúbrica: proponé que la llenen ahora con su sistema.
Repo: github.com/kevinlupera/devfest-ecuador-2026-agentes (carpeta demo/).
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
