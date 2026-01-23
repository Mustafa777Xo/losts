<script setup lang="ts">
import { useUiStore } from '@/stores/ui.store'

const uiStore = useUiStore()
</script>

<template>
  <button
    class="language-toggle"
    @click="uiStore.toggleLocale"
    :aria-label="uiStore.locale === 'en' ? 'Switch to Arabic' : 'Switch to English'"
  >
    {{ uiStore.locale === 'en' ? 'العربية' : 'English' }}
  </button>
</template>

<style scoped>
.language-toggle {
  background: none;
  border: 2px solid #0b0c0c;
  padding: 8px 16px;
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.5;
  color: #0b0c0c;
  cursor: pointer;
}

.language-toggle:hover {
  background: #f3f2f1;
}

.language-toggle:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
}
</style>
