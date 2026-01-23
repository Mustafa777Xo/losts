<script setup lang="ts">
import { computed, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRtl } from 'vuetify'
import AppHeader from '@/components/common/AppHeader.vue'
import AppFooter from '@/components/common/AppFooter.vue'
import BetaBanner from '@/components/common/BetaBanner.vue'

const { locale } = useI18n()
const { isRtl: vuetifyRtl } = useRtl()

const isRtl = computed(() => locale.value === 'ar')

watch(isRtl, (rtl) => {
  vuetifyRtl.value = rtl
  document.documentElement.dir = rtl ? 'rtl' : 'ltr'
  document.documentElement.lang = locale.value
}, { immediate: true })
</script>

<template>
  <v-app>
    <BetaBanner />
    <AppHeader />
    <v-main class="bg-grey-lighten-4">
      <router-view />
    </v-main>
    <AppFooter />
  </v-app>
</template>

<style>
/* RTL Support for Vuetify Components */
[dir="rtl"] .v-btn .v-icon--start {
  margin-inline-start: 0;
  margin-inline-end: 8px;
}

[dir="rtl"] .v-btn .v-icon--end {
  margin-inline-end: 0;
  margin-inline-start: 8px;
}

[dir="rtl"] .v-card-title .v-icon {
  margin-inline-end: 8px;
  margin-inline-start: 0;
}

/* RTL Support for Custom Components */
[dir="rtl"] .breadcrumb-link {
  text-align: right;
}

[dir="rtl"] .gov-form {
  text-align: right;
}

[dir="rtl"] .form-label {
  text-align: right;
}

[dir="rtl"] .section-legend {
  text-align: right;
}

[dir="rtl"] .page-title,
[dir="rtl"] .page-description,
[dir="rtl"] .section-title {
  text-align: right;
}

[dir="rtl"] .hero-title,
[dir="rtl"] .hero-description {
  text-align: center;
  direction: rtl;
  unicode-bidi: embed;
}

[dir="rtl"] .hero-section {
  text-align: center;
  direction: rtl;
}

[dir="rtl"] .section-text {
  text-align: right;
  direction: rtl;
  unicode-bidi: embed;
}

[dir="rtl"] p,
[dir="rtl"] span,
[dir="rtl"] div {
  direction: rtl;
  unicode-bidi: embed;
}

[dir="rtl"] .main-container {
  text-align: right;
}

[dir="rtl"] .legal-container {
  text-align: right;
}

[dir="rtl"] .footer-links {
  flex-direction: row-reverse;
}

/* Fix lists in RTL - Remove default list style and use custom markers */
[dir="rtl"] ul,
[dir="rtl"] ol {
  padding-right: 0 !important;
  padding-left: 0 !important;
  margin-right: 0 !important;
  margin-left: 0 !important;
  list-style: none !important;
}

[dir="rtl"] .steps-list {
  padding-right: 0 !important;
  padding-left: 0 !important;
  list-style: none !important;
  counter-reset: step-counter;
}

[dir="rtl"] .step-item {
  padding-right: 32px !important;
  padding-left: 0 !important;
  text-align: right;
  counter-increment: step-counter;
  position: relative;
  list-style: none !important;
}

[dir="rtl"] .step-item::before {
  content: counter(step-counter) ".";
  position: absolute;
  right: 0;
  font-weight: 700;
  color: #0b0c0c;
  margin-left: 8px;
}

[dir="rtl"] .trust-list {
  padding-right: 0 !important;
  padding-left: 0 !important;
  list-style: none !important;
}

[dir="rtl"] .trust-list li {
  text-align: right;
  position: relative;
  padding-right: 24px !important;
  padding-left: 0 !important;
  list-style: none !important;
}

[dir="rtl"] .trust-list li::before {
  content: "•";
  position: absolute;
  right: 0;
  font-weight: 700;
  color: #0b0c0c;
  margin-left: 8px;
}

[dir="rtl"] .link-list {
  padding-right: 0 !important;
  padding-left: 0 !important;
  list-style: none !important;
}

[dir="rtl"] .link-list li {
  text-align: right;
  position: relative;
  padding-right: 24px !important;
  padding-left: 0 !important;
  list-style: none !important;
}

[dir="rtl"] .link-list li::before {
  content: "•";
  position: absolute;
  right: 0;
  font-weight: 700;
  color: #0b0c0c;
  margin-left: 8px;
}

[dir="rtl"] .legal-list {
  padding-right: 0 !important;
  padding-left: 0 !important;
  list-style: none !important;
}

[dir="rtl"] .legal-list li {
  text-align: right;
  position: relative;
  padding-right: 24px !important;
  padding-left: 0 !important;
  list-style: none !important;
}

[dir="rtl"] .legal-list li::before {
  content: "•";
  position: absolute;
  right: 0;
  font-weight: 700;
  color: #0b0c0c;
  margin-left: 8px;
}

[dir="rtl"] .legal-list-ordered {
  padding-right: 0 !important;
  padding-left: 0 !important;
  list-style: none !important;
  counter-reset: legal-counter;
}

[dir="rtl"] .legal-list-ordered li {
  text-align: right;
  position: relative;
  padding-right: 32px !important;
  padding-left: 0 !important;
  counter-increment: legal-counter;
  list-style: none !important;
}

[dir="rtl"] .legal-list-ordered li::before {
  content: counter(legal-counter) ".";
  position: absolute;
  right: 0;
  font-weight: 700;
  color: #0b0c0c;
  margin-left: 8px;
}

/* Fix step text alignment */
[dir="rtl"] .step-title,
[dir="rtl"] .step-text {
  text-align: right;
}

/* Fix CTA cards */
[dir="rtl"] .cta-title,
[dir="rtl"] .cta-description {
  text-align: right;
}

/* Fix FAQ */
[dir="rtl"] .faq-question,
[dir="rtl"] .faq-answer {
  text-align: right;
}

/* Fix form elements */
[dir="rtl"] .form-group {
  text-align: right;
}

[dir="rtl"] .form-input,
[dir="rtl"] .form-select,
[dir="rtl"] .form-textarea {
  text-align: right;
}

[dir="rtl"] .form-error {
  text-align: right;
}

[dir="rtl"] .form-helper {
  text-align: right;
}

[dir="rtl"] .optional-label {
  margin-right: 4px;
  margin-left: 0;
}

/* Fix browse pages */
[dir="rtl"] .browse-page {
  text-align: right;
}

[dir="rtl"] .results-count {
  text-align: right;
}

[dir="rtl"] .count-text {
  text-align: right;
}

[dir="rtl"] .empty-state {
  text-align: right;
}

[dir="rtl"] .empty-text {
  text-align: right;
}

[dir="rtl"] .error-section {
  text-align: right;
}

/* Fix person detail page */
[dir="rtl"] .detail-page {
  text-align: right;
}

[dir="rtl"] .detail-content {
  text-align: right;
}

[dir="rtl"] .detail-section {
  text-align: right;
}

[dir="rtl"] .section-heading {
  text-align: right;
}

[dir="rtl"] .detail-list {
  text-align: right;
}

[dir="rtl"] .detail-item {
  text-align: right;
}

[dir="rtl"] .detail-label {
  text-align: right;
}

[dir="rtl"] .detail-value {
  text-align: right;
}

[dir="rtl"] .info-message {
  text-align: right;
}

[dir="rtl"] .breadcrumb-separator {
  margin: 0 8px;
}

/* Fix person grid layout */
[dir="rtl"] .person-grid {
  direction: rtl;
}

[dir="rtl"] .matches-grid {
  direction: rtl;
}
</style>
