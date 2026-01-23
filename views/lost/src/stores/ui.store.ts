import { defineStore } from 'pinia'
import { ref, watch } from 'vue'
import { setLocale } from '@/app/i18n'

export type Locale = 'en' | 'ar'

export const useUiStore = defineStore('ui', () => {
  const locale = ref<Locale>((localStorage.getItem('locale') as Locale) || 'en')

  function toggleLocale() {
    locale.value = locale.value === 'en' ? 'ar' : 'en'
  }

  function setLanguage(lang: Locale) {
    locale.value = lang
  }

  watch(
    locale,
    (newLocale) => {
      localStorage.setItem('locale', newLocale)
      setLocale(newLocale)
    },
    { immediate: true }
  )

  return {
    locale,
    toggleLocale,
    setLanguage,
  }
})
