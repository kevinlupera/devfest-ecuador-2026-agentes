<script setup lang="ts">
// Illustrative "ideal trace" of the demo pipeline: every span shares the run_id,
// LLM spans carry token counts, and the refund tool shows the backend confirmation.
// ponytail: hardcoded spans on purpose; this is a teaching picture, not a trace viewer.
defineProps<{ step?: number }>()

const TOTAL = 4700
const spans = [
  { name: 'flujo_reclamo', depth: 0, start: 0, end: 4200, kind: 'wf', note: '' },
  { name: 'agente clasificador', depth: 1, start: 50, end: 700, kind: 'llm', note: '312 tok' },
  { name: 'agentes en paralelo', depth: 1, start: 720, end: 2100, kind: 'wf', note: '' },
  { name: 'agente investigador_pedidos', depth: 2, start: 740, end: 2000, kind: 'llm', note: '488 tok' },
  { name: 'herramienta consultar_pedido', depth: 3, start: 1100, end: 1180, kind: 'tool', note: 'A-1042' },
  { name: 'agente investigador_politicas', depth: 2, start: 740, end: 1700, kind: 'llm', note: '401 tok' },
  { name: 'herramienta politica_reembolso', depth: 3, start: 1050, end: 1100, kind: 'tool', note: '' },
  { name: 'agente reembolsador', depth: 1, start: 2120, end: 3300, kind: 'llm', note: '620 tok' },
  { name: 'herramienta emitir_reembolso', depth: 2, start: 2700, end: 2850, kind: 'confirm', note: 'confirmado · RF-91c2' },
  { name: 'agente redactor', depth: 1, start: 3320, end: 4150, kind: 'llm', note: '540 tok' },
]
const pct = (ms: number) => `${(ms / TOTAL) * 100}%`
</script>

<template>
  <div class="tw">
    <div class="head">
      <span class="pill">ID de ejecución = ejec-7f3a</span>
      <span class="muted">en todas las trazas · 4.2 s · 2 361 tokens</span>
      <span class="ill">ilustrativo</span>
    </div>
    <div v-for="s in spans" :key="s.name" class="row" :class="{ dim: (step ?? 0) >= 2 && s.kind !== 'confirm' && s.kind !== 'tool' }">
      <div class="lbl" :style="{ paddingLeft: `${s.depth * 0.9}rem` }">{{ s.name }}</div>
      <div class="lane">
        <div class="bar" :class="s.kind" :style="{ left: pct(s.start), width: pct(s.end - s.start) }" />
        <span v-if="s.note && (step ?? 0) >= 1" class="note" :style="{ left: `calc(${pct(s.end)} + .4rem)` }">{{ s.note }}</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.tw { font-family: var(--font-mono); font-size: .62rem; border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: .7rem .9rem; }
.head { display: flex; gap: .7rem; align-items: center; margin-bottom: .5rem; font-family: var(--font-body); font-size: .75rem; }
.pill { background: var(--accent); color: var(--on-accent); border-radius: 999px; padding: .1rem .6rem; font-weight: 700; }
.muted { color: var(--muted); }
.ill { margin-left: auto; border: 1px dashed var(--muted); color: var(--muted); border-radius: 6px; padding: 0 .4rem; }
.row { display: grid; grid-template-columns: 15.5rem 1fr; align-items: center; height: 1.35rem; transition: opacity .3s; }
.row.dim { opacity: .3; }
.lbl { color: var(--fg); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.lane { position: relative; height: .8rem; }
.bar { position: absolute; top: 0; height: 100%; border-radius: 3px; min-width: 4px; }
.bar.wf { background: #a78bfa; }
.bar.llm { background: #60a5fa; }
.bar.tool { background: #f59e0b; }
.bar.confirm { background: var(--ok); }
.note { position: absolute; top: -.1rem; white-space: nowrap; color: var(--muted); }
</style>
