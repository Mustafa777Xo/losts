<script setup lang="ts">
import { useI18n } from "vue-i18n";
import logoImage from "@/assets/white_logo.png";
import { useSeo } from "@/composables/useSeo";

const { t } = useI18n();

useSeo({
  title: () => `${t("home.heroTitle")} | ${t("app.title")}`,
  description: () => t("home.heroDescription"),
});
</script>

<template>
  <div class="home-page">
    <!-- Hero Section -->
    <div class="hero-section">
      <div class="hero-container">
        <img :src="logoImage" alt="Lost | مفقود" class="hero-logo" />
        <h1 class="hero-title">{{ t("home.heroTitle") }}</h1>
        <p class="hero-description">
          {{ t("home.heroDescription") }}
        </p>
      </div>
    </div>

    <!-- Main Content -->
    <div class="main-container">
      <!-- What is this service -->
      <section class="content-section">
        <h2 class="section-title">{{ t("home.whatIsThis") }}</h2>
        <p class="section-text">
          {{ t("home.whatIsThisDescription") }}
        </p>
      </section>

      <!-- How it works -->
      <section class="content-section">
        <h2 class="section-title">{{ t("home.howItWorks") }}</h2>
        <ol class="steps-list">
          <li class="step-item">
            <strong class="step-title">{{ t("home.step1Title") }}</strong>
            <p class="step-text">{{ t("home.step1Text") }}</p>
          </li>
          <li class="step-item">
            <strong class="step-title">{{ t("home.step2Title") }}</strong>
            <p class="step-text">{{ t("home.step2Text") }}</p>
          </li>
          <li class="step-item">
            <strong class="step-title">{{ t("home.step3Title") }}</strong>
            <p class="step-text">{{ t("home.step3Text") }}</p>
          </li>
          <li class="step-item">
            <strong class="step-title">{{ t("home.step4Title") }}</strong>
            <p class="step-text">{{ t("home.step4Text") }}</p>
          </li>
        </ol>
      </section>

      <!-- Call to Action -->
      <section class="cta-section">
        <h2 class="section-title">{{ t("home.getStarted") }}</h2>

        <div class="cta-card">
          <h3 class="cta-title">{{ t("home.reportMissing") }}</h3>
          <p class="cta-description">
            {{ t("home.reportMissingDesc") }}
          </p>
          <router-link
            :to="{ name: 'report-missing' }"
            class="gov-button gov-button-start"
          >
            {{ t("home.reportMissingButton") }}
          </router-link>
        </div>

        <div class="cta-card">
          <h3 class="cta-title">{{ t("home.reportFound") }}</h3>
          <p class="cta-description">
            {{ t("home.reportFoundDesc") }}
          </p>
          <router-link
            :to="{ name: 'report-found' }"
            class="gov-button gov-button-start"
          >
            {{ t("home.reportFoundButton") }}
          </router-link>
        </div>
      </section>

      <!-- Browse Reports -->
      <section class="content-section">
        <h2 class="section-title">{{ t("home.browseReports") }}</h2>
        <p class="section-text">
          {{ t("home.browseReportsDescription") }}
        </p>
        <ul class="link-list">
          <li>
            <router-link :to="{ name: 'browse-missing' }" class="text-link">
              {{ t("home.browseMissing") }}
            </router-link>
          </li>
          <li>
            <router-link :to="{ name: 'browse-found' }" class="text-link">
              {{ t("home.browseFound") }}
            </router-link>
          </li>
        </ul>
      </section>

      <!-- Trust & Safety -->
      <section class="content-section trust-section">
        <h2 class="section-title">{{ t("home.trustTitle") }}</h2>
        <ul class="trust-list">
          <li>{{ t("home.trustPoint1") }}</li>
          <li>{{ t("home.trustPoint2") }}</li>
          <li>{{ t("home.trustPoint3") }}</li>
          <li>{{ t("home.trustPoint4") }}</li>
        </ul>
        <p class="section-text">
          {{ t("home.dataStorageInfo") }}
        </p>
      </section>

      <!-- Legal Links -->
      <section class="legal-section">
        <ul class="legal-links">
          <li>
            <router-link :to="{ name: 'privacy' }" class="legal-link">
              {{ t("footer.privacy") }}
            </router-link>
          </li>
          <li>
            <router-link :to="{ name: 'terms' }" class="legal-link">
              {{ t("footer.terms") }}
            </router-link>
          </li>
          <li>
            <router-link :to="{ name: 'about' }" class="legal-link">
              {{ t("footer.about") }}
            </router-link>
          </li>
        </ul>
      </section>
    </div>
  </div>
</template>

<style scoped>
.home-page {
  background: #ffffff;
}

.hero-section {
  background: #005ea5;
  color: #ffffff;
  padding: 120px 60px;
  text-align: center;
}

.hero-container {
  max-width: 960px;
  margin: 0 auto;
}

.hero-logo {
  max-width: 200px;
  height: auto;
  margin-bottom: 24px;
}

.hero-title {
  font-size: 2rem;
  font-weight: 700;
  line-height: 1.2;
  margin: 0 0 16px 0;
  color: #ffffff;
}

.hero-description {
  font-size: 1.1875rem;
  line-height: 1.5;
  margin: 0;
  color: #ffffff;
}

@media (min-width: 768px) {
  .hero-title {
    font-size: 2.5rem;
  }
}

.main-container {
  max-width: 960px;
  margin: 0 auto;
  padding: 32px 16px;
}

.content-section {
  margin-bottom: 48px;
  padding-bottom: 32px;
  border-bottom: 1px solid #b1b4b6;
}

.content-section:last-of-type {
  border-bottom: none;
}

.section-title {
  font-size: 1.5rem;
  font-weight: 700;
  line-height: 1.3;
  color: #0b0c0c;
  margin: 0 0 16px 0;
}

.section-text {
  font-size: 1.125rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin: 0 0 16px 0;
}

.steps-list {
  margin: 0;
  padding-left: 24px;
  list-style: decimal;
}

.step-item {
  margin-bottom: 24px;
  padding-left: 8px;
}

.step-item:last-child {
  margin-bottom: 0;
}

.step-title {
  font-size: 1.125rem;
  font-weight: 700;
  line-height: 1.4;
  color: #0b0c0c;
  display: block;
  margin-bottom: 8px;
}

.step-text {
  font-size: 1rem;
  line-height: 1.6;
  color: #505050;
  margin: 0;
}

.cta-section {
  margin-bottom: 48px;
}

.cta-card {
  background: #f3f2f1;
  border: 2px solid #0b0c0c;
  padding: 24px;
  margin-bottom: 24px;
}

.cta-title {
  font-size: 1.25rem;
  font-weight: 700;
  line-height: 1.3;
  color: #0b0c0c;
  margin: 0 0 12px 0;
}

.cta-description {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin: 0 0 20px 0;
}

.gov-button-start {
  display: inline-block;
  background: #00703c;
  color: #ffffff;
  padding: 12px 24px;
  font-size: 1.125rem;
  font-weight: 600;
  line-height: 1.5;
  text-decoration: none;
  border: 2px solid transparent;
  box-shadow: 0 2px 0 #002d18;
  cursor: pointer;
}

.gov-button-start:hover {
  background: #005a30;
}

.gov-button-start:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #005a30;
}

.link-list {
  margin: 0;
  padding-left: 24px;
  list-style: disc;
}

.link-list li {
  margin-bottom: 12px;
}

.text-link {
  color: #005ea5;
  text-decoration: underline;
  text-underline-offset: 3px;
  font-size: 1.125rem;
  font-weight: 600;
}

.text-link:hover {
  text-decoration-thickness: 3px;
}

.text-link:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
  color: #0b0c0c;
}

.trust-section {
  background: #f3f2f1;
  padding: 24px;
  border: 1px solid #b1b4b6;
}

.trust-list {
  margin: 0 0 16px 0;
  padding-left: 24px;
  list-style: disc;
}

.trust-list li {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin-bottom: 12px;
}

.legal-section {
  padding-top: 32px;
  border-top: 2px solid #b1b4b6;
}

.legal-links {
  display: flex;
  flex-wrap: wrap;
  gap: 24px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.legal-link {
  color: #005ea5;
  text-decoration: underline;
  text-underline-offset: 3px;
  font-size: 1rem;
  font-weight: 400;
}

.legal-link:hover {
  text-decoration-thickness: 3px;
}

.legal-link:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
  color: #0b0c0c;
}
</style>
