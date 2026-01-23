<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import type { PersonSummary } from '@/types/api'
import { getImageUrl } from '@/lib/api/http'
import { useUiStore } from '@/stores/ui.store'
import { getCityDisplayName } from '@/lib/cities/cities.loader'

const props = defineProps<{
  person: PersonSummary
}>()

const { t } = useI18n()
const uiStore = useUiStore()

// Use thumbnail for browse pages (faster loading), fallback to full image
const imageUrl = computed(() => 
  getImageUrl(props.person.image_url_thumb) || getImageUrl(props.person.image_url)
)
const cityName = computed(() => getCityDisplayName(props.person.city, uiStore.locale))
</script>

<template>
  <div class="person-card">
    <router-link 
      :to="{ name: 'person-detail', params: { id: person.id } }"
      class="person-card-link"
    >
      <div class="person-card-image">
        <img
          v-if="imageUrl"
          :src="imageUrl"
          :alt="cityName"
          class="person-image"
          loading="lazy"
        />
        <div v-else class="person-image-placeholder">
          <v-icon size="48" color="grey-darken-1">mdi-account</v-icon>
        </div>
      </div>
      <div class="person-card-content">
        <p class="person-location">{{ cityName }}</p>
        <p class="person-gender">{{ t(`form.${person.gender}`) }}</p>
      </div>
    </router-link>
  </div>
</template>

<style scoped>
.person-card {
  border: 1px solid #b1b4b6;
  background: #ffffff;
  margin-bottom: 12px;
}

.person-card-link {
  display: block;
  text-decoration: none;
  color: inherit;
}

.person-card-link:hover {
  background: #f8f8f8;
}

.person-card-link:focus {
  outline: 3px solid #005ea5;
  outline-offset: 0;
}

.person-card-image {
  position: relative;
  width: 100%;
  padding-top: 100%;
  background: #f3f2f1;
  overflow: hidden;
}

.person-image {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.person-image-placeholder {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.person-card-content {
  padding: 10px 12px;
}

.person-location {
  font-size: 0.875rem;
  font-weight: 700;
  line-height: 1.3;
  color: #0b0c0c;
  margin: 0 0 2px 0;
}

.person-gender {
  font-size: 0.8125rem;
  line-height: 1.4;
  color: #505050;
  margin: 0;
}
</style>
