import { createI18n } from 'vue-i18n'
import en from '../locales/en.json'
import ar from '@/locales/ar.json'

export type MessageSchema = typeof en

export const i18n = createI18n<[MessageSchema], 'en' | 'ar'>({
  legacy: false,
  locale: 'en',
  fallbackLocale: 'en',
  messages: {
    en,
    ar,
  },
})

export function setLocale(locale: 'en' | 'ar') {
  ;(i18n.global.locale as any).value = locale
  document.documentElement.lang = locale
  document.documentElement.dir = locale === 'ar' ? 'rtl' : 'ltr'
}
