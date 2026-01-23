<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import type { MatchResponse } from '@/types/api'
import { useUiStore } from '@/stores/ui.store'
import { getCityDisplayName } from '@/lib/cities/cities.loader'

const props = defineProps<{
  match: MatchResponse
}>()

const { t } = useI18n()
const uiStore = useUiStore()

const similarityPercent = computed(() => Math.round(props.match.similarity_score * 100))
const cityName = computed(() => getCityDisplayName(props.match.target_person.city, uiStore.locale))
</script>

<template>
  <router-link
    :to="{ name: 'person-detail', params: { id: match.target_person.id } }"
    class="match-card"
  >
    <div class="match-header">
      <span class="match-similarity">{{ t('detail.similarity') }}: {{ similarityPercent }}%</span>
    </div>
    <dl class="match-details">
      <div class="match-item">
        <dt class="match-label">{{ t('form.city') }}</dt>
        <dd class="match-value">{{ cityName }}</dd>
      </div>
      <div class="match-item">
        <dt class="match-label">{{ t('form.gender') }}</dt>
        <dd class="match-value">{{ t(`form.${match.target_person.gender}`) }}</dd>
      </div>
    </dl>
    <div class="match-action">
      {{ t('browse.viewDetails') }} →
    </div>
  </router-link>
</template>

<style scoped>
.match-card {
  display: block;
  padding: 20px;
  background: #ffffff;
  border: 1px solid #deded9;
  border-radius: 14px;
  text-decoration: none;
  color: #0b0c0c;
  box-shadow: 0 8px 20px rgba(11, 12, 12, 0.06);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.match-card:hover {
  transform: translateY(-1px);
  box-shadow: 0 12px 26px rgba(11, 12, 12, 0.1);
}

.match-card:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
}

.match-header {
  margin-bottom: 12px;
}

.match-similarity {
  display: inline-block;
  padding: 4px 12px;
  background: #eef6ff;
  border: 1px solid #bcd4f1;
  border-radius: 999px;
  font-size: 0.875rem;
  font-weight: 700;
  line-height: 1.5;
  color: #0b4a7a;
}

.match-details {
  margin: 0 0 12px 0;
  padding: 0;
}

.match-item {
  display: grid;
  gap: 4px;
  margin-bottom: 10px;
}

.match-item:last-child {
  margin-bottom: 0;
}

.match-label {
  font-size: 0.8rem;
  font-weight: 600;
  line-height: 1.4;
  color: #505050;
  margin: 0;
}

.match-label::after {
  content: ':';
}

.match-value {
  font-size: 0.95rem;
  line-height: 1.5;
  color: #0b0c0c;
  margin: 0;
}

.match-action {
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.5;
  color: #005ea5;
  text-decoration: underline;
  text-underline-offset: 3px;
}

.match-card:hover .match-action {
  text-decoration-thickness: 3px;
}
</style>
