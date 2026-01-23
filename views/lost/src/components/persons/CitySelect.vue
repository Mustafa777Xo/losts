<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { loadCities } from '@/lib/cities/cities.loader'
import { useUiStore } from '@/stores/ui.store'

const model = defineModel<string>()

const props = defineProps<{
  errorMessages?: string[]
  hideLabel?: boolean
  label?: string
}>()

const { t } = useI18n()
const uiStore = useUiStore()

const cities = loadCities()

const selectLabel = computed(() =>
  props.hideLabel ? undefined : props.label ?? t('form.city')
)
const ariaLabel = computed(() => props.label ?? t('form.city'))

const cityItems = computed(() =>
  cities.map((city) => ({
    value: city.code,
    title: uiStore.locale === 'ar' ? city.name_ar : city.name_en,
  }))
)
</script>

<template>
  <v-select
    v-model="model"
    :items="cityItems"
    :label="selectLabel"
    :aria-label="ariaLabel"
    :placeholder="t('form.selectCity')"
    :error-messages="errorMessages"
    item-value="value"
    item-title="title"
    variant="outlined"
    prepend-inner-icon="mdi-city"
  />
</template>
