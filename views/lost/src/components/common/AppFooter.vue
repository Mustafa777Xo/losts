<script setup lang="ts">
import { useI18n } from 'vue-i18n'

const { t } = useI18n()
const currentYear = new Date().getFullYear()
</script>

<template>
  <footer class="gov-footer">
    <div class="gov-footer-container">
      <div class="footer-content">
        <nav class="footer-nav">
          <ul class="footer-links">
            <li>
              <router-link :to="{ name: 'privacy' }" class="footer-link">
                {{ t('footer.privacy') }}
              </router-link>
            </li>
            <li>
              <router-link :to="{ name: 'terms' }" class="footer-link">
                {{ t('footer.terms') }}
              </router-link>
            </li>
            <li>
              <router-link :to="{ name: 'about' }" class="footer-link">
                {{ t('footer.about') }}
              </router-link>
            </li>
            <li>
              <router-link :to="{ name: 'changelog' }" class="footer-link">
                {{ t('footer.changelog') }}
              </router-link>
            </li>
          </ul>
        </nav>
        <p class="footer-disclaimer">
          {{ t('footer.disclaimer') }}
        </p>
        <p class="footer-copyright">
          © {{ currentYear }} Lost | مفقود
        </p>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.gov-footer {
  background: #f3f2f1;
  border-top: 2px solid #0b0c0c;
  margin-top: auto;
}

.gov-footer-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 32px 16px;
}

.footer-content {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.footer-nav {
  padding-bottom: 16px;
  border-bottom: 1px solid #b1b4b6;
}

.footer-links {
  display: flex;
  flex-wrap: wrap;
  gap: 16px 24px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.footer-link {
  color: #0b0c0c;
  text-decoration: underline;
  text-underline-offset: 3px;
  font-size: 0.875rem;
  font-weight: 400;
}

.footer-link:hover {
  text-decoration-thickness: 3px;
}

.footer-link:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #ffdd00;
  color: #0b0c0c;
}

.footer-disclaimer {
  font-size: 0.875rem;
  line-height: 1.5;
  color: #505050;
  margin: 0;
}

.footer-copyright {
  font-size: 0.875rem;
  line-height: 1.5;
  color: #505050;
  margin: 0;
}

/* RTL Support */
[dir="rtl"] .footer-content {
  text-align: right;
  direction: rtl;
}

[dir="rtl"] .footer-links {
  flex-direction: row-reverse;
  justify-content: flex-start;
}

[dir="rtl"] .footer-link {
  direction: rtl;
  unicode-bidi: embed;
}

[dir="rtl"] .footer-disclaimer {
  text-align: right;
  direction: rtl;
  unicode-bidi: embed;
}

[dir="rtl"] .footer-copyright {
  text-align: right;
  direction: rtl;
  unicode-bidi: embed;
}
</style>
