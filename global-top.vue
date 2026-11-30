<!-- Persistent footer character; global-top because global-bottom sits under the slide background. -->
<template>
  <CloudBuddy
    v-if="$nav.currentLayout !== 'cover'"
    class="absolute bottom-1 left-0 right-0 pointer-events-none"
    :step="$nav.currentPage"
    :finale="$nav.currentPage === $nav.total"
  />
</template>
