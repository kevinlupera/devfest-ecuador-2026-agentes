<script setup lang="ts">
// Usage: <SpeakerCard name="Ada Lovelace" role="Engineer" :facts="['Fact 1']" contact="@handle" />
// Photo: public/speaker.jpg (square). Falls back to initials when missing.
import { computed, ref } from 'vue'

const props = defineProps<{
  name: string
  role: string
  facts?: string[]
  contact?: string
  photo?: string
}>()

const failed = ref(false)
const src = computed(() => `${import.meta.env.BASE_URL}${props.photo ?? 'speaker.jpg'}`)
const initials = computed(() => props.name.split(' ').map(w => w[0]).join('').slice(0, 2))
</script>

<template>
  <section class="speaker">
    <img v-if="!failed" :src="src" alt="" class="photo" @error="failed = true" />
    <span v-else class="photo initials" aria-hidden="true">{{ initials }}</span>
    <div>
      <h2>{{ name }}</h2>
      <p class="role">{{ role }}</p>
      <ul v-if="facts?.length">
        <li v-for="fact in facts" :key="fact">{{ fact }}</li>
      </ul>
      <p v-if="contact" class="contact">{{ contact }}</p>
    </div>
  </section>
</template>

<style scoped>
.speaker {
  display: flex;
  gap: 2rem;
  align-items: center;
  margin-top: 1.5rem;
}
.photo {
  width: 11rem;
  height: 11rem;
  border-radius: 999px;
  object-fit: cover;
  border: 3px solid var(--accent);
  flex-shrink: 0;
}
.initials {
  display: grid;
  place-items: center;
  background: var(--accent-dim);
  color: var(--accent);
  font-size: 3rem;
  font-weight: 700;
}
h2 { margin: 0; }
.role { margin: 0.25rem 0 0.75rem; color: var(--accent) !important; font-weight: 600; }
.contact { margin-top: 0.75rem; font-family: var(--font-mono); }
</style>
