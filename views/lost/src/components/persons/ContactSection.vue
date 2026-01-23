<script setup lang="ts">
import { useI18n } from 'vue-i18n'

defineProps<{
  reporterName: string
  reporterPhone: string
  reporterEmail?: string | null
}>()

const { t } = useI18n()
</script>

<template>
  <dl class="contact-list">
    <div class="contact-item">
      <dt class="contact-label">{{ t('form.reporterName') }}</dt>
      <dd class="contact-value">{{ reporterName }}</dd>
    </div>
    <div class="contact-item">
      <dt class="contact-label">{{ t('form.reporterPhone') }}</dt>
      <dd class="contact-value">
        <a :href="`tel:${reporterPhone}`" class="contact-link">{{ reporterPhone }}</a>
      </dd>
    </div>
    <div v-if="reporterEmail" class="contact-item">
      <dt class="contact-label">{{ t('form.reporterEmail') }}</dt>
      <dd class="contact-value">
        <a :href="`mailto:${reporterEmail}`" class="contact-link">{{ reporterEmail }}</a>
      </dd>
    </div>
  </dl>
</template>

<style scoped>
.contact-list {
  margin: 0;
  padding: 0;
}

.contact-item {
  display: grid;
  gap: 4px;
  padding: 12px 0;
  border-bottom: 1px solid #ecebe5;
}

.contact-item:last-child {
  border-bottom: none;
}

.contact-label {
  font-size: 0.85rem;
  font-weight: 600;
  line-height: 1.4;
  color: #505050;
  margin: 0;
}

.contact-value {
  font-size: 1rem;
  line-height: 1.5;
  color: #0b0c0c;
  margin: 0;
}

.contact-link {
  color: #005ea5;
  text-decoration: underline;
  text-underline-offset: 3px;
}

.contact-link:hover {
  text-decoration-thickness: 3px;
}

.contact-link:focus {
  outline: 3px solid #005ea5;
  outline-offset: 0;
  background: #ffdd00;
  color: #0b0c0c;
}
</style>
