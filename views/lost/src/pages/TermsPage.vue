<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { useSeo } from '@/composables/useSeo'

const { t } = useI18n()
const contactEmail = 'mustafa777bdo@gmail.com'

useSeo({
  title: () => `${t('terms.title')} | ${t('app.title')}`,
  description: () => t('terms.serviceDescriptionText'),
})
</script>

<template>
  <div class="legal-page">
    <div class="legal-container">
      <!-- Breadcrumb -->
      <div class="breadcrumb">
        <router-link to="/" class="breadcrumb-link">
          {{ t('nav.home') }}
        </router-link>
      </div>

      <h1 class="page-title">{{ t('terms.title') }}</h1>
      <p class="last-updated">{{ t('terms.lastUpdated') }}: {{ t('terms.updateDate') }}</p>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.acceptance') }}</h2>
        <p class="section-text">{{ t('terms.acceptanceText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.serviceDescription') }}</h2>
        <p class="section-text">{{ t('terms.serviceDescriptionText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.betaStatus') }}</h2>
        <div class="warning-box">
          <p class="warning-text">{{ t('terms.betaStatusText') }}</p>
        </div>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.algorithmLimitations') }}</h2>
        <div class="warning-box">
          <p class="warning-text">{{ t('terms.algorithmLimitationsText') }}</p>
        </div>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.userResponsibilities') }}</h2>
        <p class="section-text">{{ t('terms.userResponsibilitiesIntro') }}</p>
        <ul class="legal-list">
          <li>{{ t('terms.responsibility1') }}</li>
          <li>{{ t('terms.responsibility2') }}</li>
          <li>{{ t('terms.responsibility3') }}</li>
          <li>{{ t('terms.responsibility4') }}</li>
        </ul>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.prohibited') }}</h2>
        <p class="section-text">{{ t('terms.prohibitedIntro') }}</p>
        <ul class="legal-list">
          <li>{{ t('terms.prohibited1') }}</li>
          <li>{{ t('terms.prohibited2') }}</li>
          <li>{{ t('terms.prohibited3') }}</li>
          <li>{{ t('terms.prohibited4') }}</li>
          <li>{{ t('terms.prohibited5') }}</li>
        </ul>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.contentOwnership') }}</h2>
        <p class="section-text">{{ t('terms.contentOwnershipText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.disclaimer') }}</h2>
        <div class="warning-box">
          <p class="warning-text">{{ t('terms.disclaimerText') }}</p>
        </div>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.limitation') }}</h2>
        <p class="section-text">{{ t('terms.limitationText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.termination') }}</h2>
        <p class="section-text">{{ t('terms.terminationText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.changes') }}</h2>
        <p class="section-text">{{ t('terms.changesText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.governingLaw') }}</h2>
        <p class="section-text">{{ t('terms.governingLawText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('terms.contact') }}</h2>
        <p class="section-text">{{ t('terms.contactText', { email: contactEmail }) }}</p>
      </section>
    </div>
  </div>
</template>

<style scoped>
.legal-page {
  background: #ffffff;
  min-height: calc(100vh - 200px);
}

.legal-container {
  max-width: 960px;
  margin: 0 auto;
  padding: 32px 16px;
}

.breadcrumb {
  font-size: 0.875rem;
  margin-bottom: 24px;
}

.breadcrumb-link {
  color: #005ea5;
  text-decoration: underline;
  text-underline-offset: 3px;
}

.breadcrumb-link:hover {
  text-decoration-thickness: 3px;
}

.breadcrumb-link:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
  color: #0b0c0c;
}

.page-title {
  font-size: 2rem;
  font-weight: 700;
  line-height: 1.2;
  color: #0b0c0c;
  margin: 0 0 8px 0;
}

.last-updated {
  font-size: 0.875rem;
  line-height: 1.5;
  color: #505050;
  margin: 0 0 32px 0;
}

.legal-section {
  margin-bottom: 32px;
  padding-bottom: 24px;
  border-bottom: 1px solid #b1b4b6;
}

.legal-section:last-child {
  border-bottom: none;
}

.section-heading {
  font-size: 1.5rem;
  font-weight: 700;
  line-height: 1.3;
  color: #0b0c0c;
  margin: 0 0 16px 0;
}

.section-text {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin: 0 0 16px 0;
}

.legal-list {
  margin: 0 0 16px 0;
  padding-left: 24px;
  list-style: disc;
}

.legal-list li {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin-bottom: 12px;
}

.warning-box {
  background: #fff5f5;
  border: 3px solid #d4351c;
  padding: 16px;
  margin: 16px 0;
}

.warning-text {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin: 0;
  font-weight: 600;
}
</style>
