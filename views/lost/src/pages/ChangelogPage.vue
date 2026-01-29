<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { useSeo } from '@/composables/useSeo'

const { t } = useI18n()

useSeo({
  title: () => `${t('changelog.title')} | ${t('app.title')}`,
  description: () => t('changelog.intro'),
})
</script>

<template>
  <div class="changelog-page">
    <div class="changelog-container">
      <div class="breadcrumb">
        <router-link to="/" class="breadcrumb-link">
          {{ t('nav.home') }}
        </router-link>
      </div>

      <header class="page-header">
        <h1 class="page-title">{{ t('changelog.title') }}</h1>
        <p class="last-updated">{{ t('changelog.lastUpdated') }}: {{ t('changelog.updateDate') }}</p>
        <p class="page-intro">{{ t('changelog.intro') }}</p>
      </header>

      <section class="changelog-section">
        <h2 class="section-title">{{ t('changelog.latestTitle') }}</h2>
        <p class="section-intro">{{ t('changelog.latestIntro') }}</p>

        <article class="update-card">
          <div class="update-meta">
            <p class="update-title">{{ t('changelog.latest1Title') }}</p>
            <p class="update-date">{{ t('changelog.latest1Date') }}</p>
          </div>
          <ul class="update-list">
            <li>{{ t('changelog.latest1Item1') }}</li>
            <li>{{ t('changelog.latest1Item2') }}</li>
            <li>{{ t('changelog.latest1Item3') }}</li>
            <li>{{ t('changelog.latest1Item4') }}</li>
          </ul>
        </article>

        <article class="update-card">
          <div class="update-meta">
            <p class="update-title">{{ t('changelog.latest2Title') }}</p>
            <p class="update-date">{{ t('changelog.latest2Date') }}</p>
          </div>
          <ul class="update-list">
            <li>{{ t('changelog.latest2Item1') }}</li>
            <li>{{ t('changelog.latest2Item2') }}</li>
            <li>{{ t('changelog.latest2Item3') }}</li>
          </ul>
        </article>
      </section>

      <section class="changelog-section">
        <h2 class="section-title">{{ t('changelog.nextTitle') }}</h2>
        <p class="section-intro">{{ t('changelog.nextIntro') }}</p>
        <ul class="update-list">
          <li>{{ t('changelog.nextItem1') }}</li>
          <li>{{ t('changelog.nextItem2') }}</li>
          <li>{{ t('changelog.nextItem3') }}</li>
        </ul>
        <div class="note-box">
          <p class="note-text">{{ t('changelog.nextNote') }}</p>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.changelog-page {
  background: #ffffff;
  min-height: calc(100vh - 200px);
}

.changelog-container {
  max-width: 960px;
  margin: 0 auto;
  padding: 32px 16px 48px;
}

.breadcrumb {
  font-size: 0.875rem;
  margin-bottom: 20px;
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

.page-header {
  margin-bottom: 28px;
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
  color: #505050;
  margin: 0 0 12px 0;
}

.page-intro {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin: 0;
}

.changelog-section {
  margin-top: 32px;
  padding-top: 24px;
  border-top: 1px solid #b1b4b6;
}

.section-title {
  font-size: 1.5rem;
  font-weight: 700;
  margin: 0 0 8px 0;
  color: #0b0c0c;
}

.section-intro {
  font-size: 1rem;
  line-height: 1.6;
  color: #505050;
  margin: 0 0 16px 0;
}

.update-card {
  border: 1px solid #deded9;
  border-radius: 12px;
  padding: 18px 20px;
  background: #f7f6f1;
  margin-bottom: 16px;
}

.update-meta {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 12px;
}

.update-title {
  font-size: 1.1rem;
  font-weight: 700;
  margin: 0;
  color: #0b0c0c;
}

.update-date {
  font-size: 0.875rem;
  color: #505050;
  margin: 0;
}

.update-list {
  margin: 0;
  padding-left: 20px;
  display: grid;
  gap: 8px;
  color: #0b0c0c;
}

.update-list li {
  line-height: 1.5;
}

.note-box {
  margin-top: 16px;
  border-left: 4px solid #1d70b8;
  background: #f3f6fb;
  padding: 12px 16px;
}

.note-text {
  margin: 0;
  color: #0b0c0c;
  font-weight: 600;
}

@media (max-width: 700px) {
  .update-meta {
    flex-direction: column;
    align-items: flex-start;
  }
}

/* RTL support */
[dir="rtl"] .changelog-container {
  direction: rtl;
  text-align: right;
}

[dir="rtl"] .update-list {
  padding-left: 0;
  padding-right: 20px;
}

[dir="rtl"] .note-box {
  border-left: none;
  border-right: 4px solid #1d70b8;
}
</style>
