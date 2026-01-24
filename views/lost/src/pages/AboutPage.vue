<script setup lang="ts">
import { useI18n } from "vue-i18n";
import { useSeo } from "@/composables/useSeo";

const { t } = useI18n();
const contactEmail = "mustafa777bdo@gmail.com";

useSeo({
  title: () => `${t("about.title")} | ${t("app.title")}`,
  description: () => t("about.missionText"),
});
</script>

<template>
  <div class="legal-page">
    <div class="legal-container">
      <!-- Breadcrumb -->
      <div class="breadcrumb">
        <router-link to="/" class="breadcrumb-link">
          {{ t("nav.home") }}
        </router-link>
      </div>

      <h1 class="page-title">{{ t("about.title") }}</h1>

      <section class="legal-section">
        <h2 class="section-heading">{{ t("about.mission") }}</h2>
        <p class="section-text">{{ t("about.missionText") }}</p>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t("about.howItWorks") }}</h2>
        <p class="section-text">{{ t("about.howItWorksIntro") }}</p>
        <ol class="legal-list-ordered">
          <li>{{ t("about.howStep1") }}</li>
          <li>{{ t("about.howStep2") }}</li>
          <li>{{ t("about.howStep3") }}</li>
          <li>{{ t("about.howStep4") }}</li>
        </ol>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t("about.technology") }}</h2>
        <p class="section-text">{{ t("about.technologyIntro") }}</p>
        <ul class="legal-list">
          <li>
            <strong>{{ t("about.tech1Title") }}:</strong>
            {{ t("about.tech1Desc") }}
          </li>
          <li>
            <strong>{{ t("about.tech2Title") }}:</strong>
            {{ t("about.tech2Desc") }}
          </li>
          <li>
            <strong>{{ t("about.tech3Title") }}:</strong>
            {{ t("about.tech3Desc") }}
          </li>
        </ul>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t("about.limitations") }}</h2>
        <p class="section-text">{{ t("about.limitationsIntro") }}</p>
        <ul class="legal-list">
          <li>{{ t("about.limitation1") }}</li>
          <li>{{ t("about.limitation2") }}</li>
          <li>{{ t("about.limitation3") }}</li>
          <li>{{ t("about.limitation4") }}</li>
        </ul>
      </section>

      <section class="legal-section">
        <h2 class="section-heading">{{ t("about.faq") }}</h2>

        <div class="faq-item">
          <h3 class="faq-question">{{ t("about.faq1Q") }}</h3>
          <p class="faq-answer">{{ t("about.faq1A") }}</p>
        </div>

        <div class="faq-item">
          <h3 class="faq-question">{{ t("about.faq2Q") }}</h3>
          <p class="faq-answer">{{ t("about.faq2A") }}</p>
        </div>

        <div class="faq-item">
          <h3 class="faq-question">{{ t("about.faq3Q") }}</h3>
          <p class="faq-answer">{{ t("about.faq3A") }}</p>
        </div>

        <div class="faq-item">
          <h3 class="faq-question">{{ t("about.faq4Q") }}</h3>
          <p class="faq-answer">{{ t("about.faq4A") }}</p>
        </div>

        <div class="faq-item">
          <h3 class="faq-question">{{ t("about.faq5Q") }}</h3>
          <p class="faq-answer">{{ t("about.faq5A") }}</p>
        </div>
      </section>
      <section class="legal-section">
        <h2 class="section-heading">{{ t("about.contact") }}</h2>
        <p class="section-text">{{ t("about.contactText", { email: contactEmail }) }}</p>
      </section>
      <section class="legal-section creator-section">
        <p class="creator-text">
          {{ t("about.creatorText") }}
          <a
            href="https://linktr.ee/mustafa_abdo"
            target="_blank"
            rel="noopener noreferrer"
            class="creator-link"
          >
            {{ t("about.linktree") }}
          </a>
        </p>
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

.legal-list-ordered {
  margin: 0 0 16px 0;
  padding-left: 24px;
  list-style: decimal;
}

.legal-list-ordered li {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin-bottom: 12px;
}

.faq-item {
  margin-bottom: 24px;
}

.faq-question {
  font-size: 1.125rem;
  font-weight: 700;
  line-height: 1.4;
  color: #0b0c0c;
  margin: 0 0 8px 0;
}

.faq-answer {
  font-size: 1rem;
  line-height: 1.6;
  color: #0b0c0c;
  margin: 0;
}

.creator-section {
  border-top: 1px solid #b1b4b6;
  padding-top: 16px;
  margin-top: 16px;
}

.creator-text {
  font-size: 0.875rem;
  line-height: 1.6;
  color: #505050;
  margin: 0;
}

.creator-link {
  color: #005ea5;
  text-decoration: underline;
  text-underline-offset: 2px;
  font-size: 0.875rem;
}

.creator-link:hover {
  text-decoration-thickness: 2px;
}

.creator-link:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
  color: #0b0c0c;
}
</style>
