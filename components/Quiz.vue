<script setup lang="ts">
// Usage in slides.md (slide frontmatter `clicks: 1`):
// <Quiz :options="['A text', 'B text', 'C text']" :answer="1" why="One line." :reveal="$clicks > 0" />
defineProps<{
  options: string[]
  /** Index into `options`. */
  answer: number
  why?: string
  reveal?: boolean
}>()

const letter = (i: number) => String.fromCharCode(65 + i)
</script>

<template>
  <ol class="quiz">
    <li
      v-for="(option, i) in options"
      :key="i"
      :class="{ right: reveal && i === answer, wrong: reveal && i !== answer }"
    >
      <span class="letter">{{ letter(i) }}</span>
      <span>{{ option }}</span>
    </li>
  </ol>
  <p v-if="reveal && why" class="why">{{ why }}</p>
</template>

<style scoped>
.quiz {
  list-style: none;
  padding: 0;
  margin: 1.5rem 0 0;
  display: grid;
  gap: 0.75rem;
}
.quiz li {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.75rem 1rem;
  border: 1px solid var(--line);
  border-radius: 10px;
  background: var(--panel);
  color: var(--fg);
  transition: opacity 0.2s, border-color 0.2s;
}
.quiz li::marker { content: none; }
.letter {
  display: grid;
  place-items: center;
  width: 2rem;
  height: 2rem;
  border-radius: 999px;
  background: var(--accent-dim);
  color: var(--accent);
  font-weight: 700;
  flex-shrink: 0;
}
.right { border-color: var(--ok) !important; }
.right .letter { background: var(--ok); color: var(--on-accent); }
.wrong { opacity: 0.45; }
.why { margin-top: 1rem; color: var(--muted); }
</style>
