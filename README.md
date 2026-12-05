# Diseño y control de estado para arquitecturas agénticas escalables

DevFest Ecuador 2026 · 45 min · estilo Clean · fuente: `../material-charla.md` (a noviembre de 2026)

## Comandos

- `pnpm dev` → http://localhost:3030 (presentador: `/presenter`, nunca abras las notas en la pestaña compartida)
- `pnpm build` → `dist/`
- `pnpm export` → PDF (requiere `playwright-chromium`)

## Guion

| Min | Bloque | Slides | Clip |
|---|---|---|---|
| 0–2 | Apertura | portada, yo | — |
| 2–4 | Bases | qué es un agente, qué es multiagente | — |
| 4–6 | Gancho | MAST, 15× tokens | — |
| 6–10 | Problema | anti-patrón, tres pilares | Clip 1 |
| 10–20 | Pilar 1: estado | modelo, patrones, checkpoint, quiz 1 | Clip 2 |
| 20–28 | Pilar 2: tokens | vista compilada, palancas, presupuesto | Clip 3 |
| 28–36 | Pilar 3: trazabilidad | OTel, run_id/replay, quiz 2 (privacidad) | Clip 4 |
| 36–40 | Cierre | arquitectura, checklist | — |
| 40–45 | Q&A | preguntas | — |

## Antes del evento

- Re-verificar (ver sección 8 del material): nombres y precios de la plataforma Google, traslado de A2A (solo Axios, no está en las slides), fecha de mudanza de semconv, cifras de costo cuadrático, claims de Temporal/DBOS.
- Validar con la demo real: `before_model_callback` + `LlmResponse`, nombre del atributo `gcp.vertex.agent.llm_request`.
- Los clips de video se insertan a mano en las slides marcadas CLIP en las notas.

## Diagramas

Los diagramas son SVG estilo Excalidraw en `diagrams/`. Para editarlos:

1. Cambiá `diagrams/gen.py` y corré `cd diagrams/src && python3 ../gen.py` (genera los JSON de elementos).
2. Exportá cada JSON con `convertToExcalidrawElements` + `exportToSvg` de `@excalidraw/excalidraw` en el navegador, o pegalos en excalidraw.com y exportá a SVG.

El CSS (`.diagram`, `.sm`, `.xs` en `styles/index.css`) limita el ancho al 100 % y el alto máximo, así que nunca se salen de la slide.
