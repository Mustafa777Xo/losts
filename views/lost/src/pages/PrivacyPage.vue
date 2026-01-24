<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { useSeo } from '@/composables/useSeo'

const { t } = useI18n()
const contactEmail = 'mustafa777bdo@gmail.com'

useSeo({
  title: () => `${t('privacy.title')} | ${t('app.title')}`,
  description: () => t('privacy.overviewText'),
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

      <h1 class="page-title">{{ t('privacy.title') }}</h1>
      <p class="last-updated">{{ t('privacy.lastUpdated') }}: {{ t('privacy.updateDate') }}</p>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.overview') }}</h2>
        <p class="section-text">{{ t('privacy.overviewText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.betaWarning') }}</h2>
        <div class="warning-box">
          <p class="warning-text">{{ t('privacy.betaWarningText') }}</p>
        </div>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.dataCollected') }}</h2>
        <p class="section-text">{{ t('privacy.dataCollectedIntro') }}</p>
        <ul class="legal-list">
          <li>{{ t('privacy.dataItem1') }}</li>
          <li>{{ t('privacy.dataItem2') }}</li>
          <li>{{ t('privacy.dataItem3') }}</li>
          <li>{{ t('privacy.dataItem4') }}</li>
          <li>{{ t('privacy.dataItem5') }}</li>
        </ul>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.howWeUse') }}</h2>
        <ul class="legal-list">
          <li>{{ t('privacy.useItem1') }}</li>
          <li>{{ t('privacy.useItem2') }}</li>
          <li>{{ t('privacy.useItem3') }}</li>
          <li>{{ t('privacy.useItem4') }}</li>
        </ul>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.faceRecognition') }}</h2>
        <p class="section-text">{{ t('privacy.faceRecognitionText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.dataStorage') }}</h2>
        <p class="section-text">{{ t('privacy.dataStorageText') }}</p>
        <div class="info-box">
          <p class="info-text">{{ t('privacy.storageLocation') }}</p>
        </div>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.dataRetention') }}</h2>
        <p class="section-text">{{ t('privacy.dataRetentionText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.yourRights') }}</h2>
        <ul class="legal-list">
          <li>{{ t('privacy.right1') }}</li>
          <li>{{ t('privacy.right2') }}</li>
          <li>{{ t('privacy.right3') }}</li>
          <li>{{ t('privacy.right4') }}</li>
        </ul>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.dataSecurity') }}</h2>
        <p class="section-text">{{ t('privacy.dataSecurityText') }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.thirdParty') }}</h2>
        <p class="section-text">{{ t('privacy.thirdPartyText') }}</p>
        <ul class="legal-list">
          <li><strong>Supabase:</strong> {{ t('privacy.supabaseDesc') }}</li>
          <li><strong>InsightFace:</strong> {{ t('privacy.insightfaceDesc') }}</li>
        </ul>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t('privacy.contact') }}</h2>
        <p class="section-text">{{ t('privacy.contactText', { email: contactEmail }) }}</p>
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

.info-box {
  background: #f3f2f1;
  border: 2px solid #0b0c0c;
  padding: 16px;
  margin: 16px 0;
}

.info-text {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin: 0;
  font-weight: 600;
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
