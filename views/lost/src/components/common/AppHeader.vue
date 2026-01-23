<script setup lang="ts">
import { ref } from "vue";
import { useI18n } from "vue-i18n";
import LanguageToggle from "./LanguageToggle.vue";
import logoImage from "@/assets/logo.png";

const { t } = useI18n();
const mobileMenuOpen = ref(false);
</script>

<template>
  <header class="gov-header">
    <div class="gov-header-container">
      <div class="gov-header-content">
        <!-- Logo -->
        <router-link to="/" class="gov-header-logo">
          <img :src="logoImage" alt="Lost | مفقود" height="42" />
        </router-link>

        <!-- Mobile Menu Button -->
        <button
          class="mobile-menu-button"
          @click="mobileMenuOpen = !mobileMenuOpen"
          :aria-expanded="mobileMenuOpen"
          aria-label="Toggle navigation menu"
        >
          <span class="mobile-menu-icon">☰</span>
        </button>

        <!-- Desktop Navigation -->
        <nav class="desktop-nav">
          <router-link :to="{ name: 'browse-missing' }" class="nav-link">
            {{ t("nav.browseMissing") }}
          </router-link>
          <router-link :to="{ name: 'browse-found' }" class="nav-link">
            {{ t("nav.browseFound") }}
          </router-link>
          <LanguageToggle />
        </nav>
      </div>

      <!-- Mobile Navigation -->
      <nav v-if="mobileMenuOpen" class="mobile-nav">
        <router-link
          :to="{ name: 'home' }"
          class="mobile-nav-link"
          @click="mobileMenuOpen = false"
        >
          {{ t("nav.home") }}
        </router-link>
        <router-link
          :to="{ name: 'browse-missing' }"
          class="mobile-nav-link"
          @click="mobileMenuOpen = false"
        >
          {{ t("nav.browseMissing") }}
        </router-link>
        <router-link
          :to="{ name: 'browse-found' }"
          class="mobile-nav-link"
          @click="mobileMenuOpen = false"
        >
          {{ t("nav.browseFound") }}
        </router-link>
        <div class="mobile-nav-divider"></div>
        <div class="mobile-nav-language">
          <LanguageToggle />
        </div>
      </nav>
    </div>
  </header>
</template>

<style scoped>
.gov-header {
  background: #ffffff;
  border-bottom: 2px solid #0b0c0c;
}

.gov-header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 16px;
}

.gov-header-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 60px;
}

.gov-header-logo {
  display: flex;
  align-items: center;
  text-decoration: none;
}

.gov-header-logo:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
}

.mobile-menu-button {
  display: none;
  background: none;
  border: 2px solid #0b0c0c;
  padding: 8px 12px;
  cursor: pointer;
  font-size: 1.25rem;
  line-height: 1;
  color: #0b0c0c;
}

.mobile-menu-button:hover {
  background: #f3f2f1;
}

.mobile-menu-button:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
}

.mobile-menu-icon {
  display: block;
}

@media (max-width: 768px) {
  .mobile-menu-button {
    display: block;
  }
}

.desktop-nav {
  display: flex;
  align-items: center;
  gap: 24px;
}

@media (max-width: 768px) {
  .desktop-nav {
    display: none;
  }
}

.nav-link {
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.5;
  color: #0b0c0c;
  text-decoration: underline;
  text-underline-offset: 3px;
  padding: 8px 0;
}

.nav-link:hover {
  text-decoration-thickness: 3px;
}

.nav-link:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
  color: #0b0c0c;
}

.nav-link.router-link-active {
  font-weight: 700;
}

.mobile-nav {
  display: none;
  flex-direction: column;
  padding: 16px 0;
  border-top: 1px solid #b1b4b6;
}

@media (max-width: 768px) {
  .mobile-nav {
    display: flex;
  }
}

.mobile-nav-link {
  display: block;
  padding: 12px 0;
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.5;
  color: #0b0c0c;
  text-decoration: none;
  border-bottom: 1px solid #e5e5e5;
}

.mobile-nav-link:hover {
  background: #f3f2f1;
}

.mobile-nav-link:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
}

.mobile-nav-link.router-link-active {
  font-weight: 700;
  border-left: 4px solid #0b0c0c;
  padding-left: 12px;
}

.mobile-nav-divider {
  height: 1px;
  background: #b1b4b6;
  margin: 8px 0;
}

.mobile-nav-language {
  padding: 12px 0;
}
</style>
