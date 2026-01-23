<script setup lang="ts">
import { useI18n } from 'vue-i18n'

const { t } = useI18n()
</script>

<template>
  <v-container class="d-flex flex-column align-center justify-center py-16">
    <v-progress-circular indeterminate color="black" size="48" />
    <p class="mt-4 text-body-1">{{ t('common.loading') }}</p>
  </v-container>
</template>
