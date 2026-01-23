<script setup lang="ts">
import { useI18n } from 'vue-i18n'

defineProps<{
  message?: string
  retryable?: boolean
}>()

const emit = defineEmits<{
  retry: []
}>()

const { t } = useI18n()
</script>

<template>
  <v-alert type="error" variant="outlined" class="mb-4">
    <div class="d-flex align-center justify-space-between">
      <span>{{ message || t('error.generic') }}</span>
      <v-btn
        v-if="retryable"
        variant="text"
        size="small"
        @click="emit('retry')"
      >
        {{ t('common.retry') }}
      </v-btn>
    </div>
  </v-alert>
</template>
