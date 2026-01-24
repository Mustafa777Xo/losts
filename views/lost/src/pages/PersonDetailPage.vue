<script setup lang="ts">
import { computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { useQuery } from '@tanstack/vue-query'
import { getPerson } from '@/lib/api/persons.api'
import { useUiStore } from '@/stores/ui.store'
import { getCityDisplayName } from '@/lib/cities/cities.loader'
import { useSeo } from '@/composables/useSeo'
import LoadingState from '@/components/common/LoadingState.vue'
import ErrorBanner from '@/components/common/ErrorBanner.vue'
import PersonGallery from '@/components/persons/PersonGallery.vue'
import ContactSection from '@/components/persons/ContactSection.vue'
import MatchCard from '@/components/persons/MatchCard.vue'

const route = useRoute()
const router = useRouter()
const { t } = useI18n()
const uiStore = useUiStore()

const personId = computed(() => route.params.id as string)

const { data: person, isLoading, isError, error, refetch } = useQuery({
  queryKey: ['person', personId],
  queryFn: () => getPerson(personId.value),
  enabled: computed(() => !!personId.value),
})

const cityName = computed(() => {
  if (!person.value) return ''
  return getCityDisplayName(person.value.city, uiStore.locale)
})

const formattedDate = computed(() => {
  if (!person.value?.event_at) return ''
  return new Date(person.value.event_at).toLocaleDateString(
    uiStore.locale === 'ar' ? 'ar-SD' : 'en-US'
  )
})

const reportedDate = computed(() => {
  if (!person.value?.created_at) return ''
  return new Date(person.value.created_at).toLocaleDateString(
    uiStore.locale === 'ar' ? 'ar-SD' : 'en-US'
  )
})

const reportTypeLabel = computed(() => {
  if (!person.value) return ''
  return person.value.type === 'missing'
    ? t('detail.reportTypeMissing')
    : t('detail.reportTypeFound')
})

const reportSubtitle = computed(() => {
  if (!person.value) return ''
  return person.value.type === 'missing'
    ? t('detail.reportSubtitleMissing')
    : t('detail.reportSubtitleFound')
})

const eventHint = computed(() => {
  if (!person.value) return ''
  return person.value.type === 'missing'
    ? t('detail.eventHintMissing')
    : t('detail.eventHintFound')
})

const hasMatches = computed(() => (person.value?.candidate_matches?.length ?? 0) > 0)

const { updateMetaTags } = useSeo({
  title: () => `${t('detail.title')} | ${t('app.title')}`,
  description: () => reportSubtitle.value || t('detail.reportSubtitleMissing'),
})

watch(reportSubtitle, () => updateMetaTags(), { immediate: true })

const goBack = () => {
  const type = person.value?.type
  if (type === 'missing') {
    router.push({ name: 'browse-missing' })
  } else if (type === 'found') {
    router.push({ name: 'browse-found' })
  } else {
    router.push({ name: 'home' })
  }
}
</script>

<template>
  <div class="detail-page">
    <v-container style="max-width: 960px;" class="py-8">
      <LoadingState v-if="isLoading" />

      <ErrorBanner
        v-else-if="isError"
        :message="(error as Error)?.message"
        retryable
        @retry="refetch"
      />

      <template v-else-if="person">
        <!-- Breadcrumb -->
        <div class="breadcrumb mb-6">
          <router-link to="/" class="breadcrumb-link">
            {{ t('nav.home') }}
          </router-link>
          <span class="breadcrumb-separator">›</span>
          <a href="#" @click.prevent="goBack" class="breadcrumb-link">
            {{ person.type === 'missing' ? t('nav.browseMissing') : t('nav.browseFound') }}
          </a>
        </div>

        <div class="detail-header">
          <div class="header-text">
            <span class="type-pill" :class="`type-${person.type}`">
              {{ reportTypeLabel }}
            </span>
            <h1 class="page-title">{{ t('detail.title') }}</h1>
            <p class="page-subtitle">{{ reportSubtitle }}</p>
            <p v-if="reportedDate" class="header-meta">
              {{ t('detail.reportedAt') }} {{ reportedDate }}
            </p>
          </div>
          <div class="header-actions">
            <button type="button" class="action-button" @click="goBack">
              {{ t('detail.backToList') }}
            </button>
          </div>
        </div>

        <div class="trust-callout">
          <v-icon size="20" color="primary">mdi-shield-check</v-icon>
          <div>
            <p class="callout-title">{{ t('detail.trustTitle') }}</p>
            <p class="callout-text">{{ t('detail.trustNote') }}</p>
          </div>
        </div>

        <!-- Main Content -->
        <div class="detail-content">
          <!-- Images Section -->
          <section class="detail-card">
            <div class="section-header">
              <h2 class="section-heading">{{ t('detail.images') }}</h2>
              <p class="section-hint">{{ t('detail.galleryHint') }}</p>
            </div>
            <PersonGallery :images="person.images" />
          </section>

          <!-- Person Information -->
          <section class="detail-card">
            <div class="section-header">
              <h2 class="section-heading">{{ t('form.personInfo') }}</h2>
              <p class="section-hint">{{ t('detail.personHint') }}</p>
            </div>
            <dl class="detail-list">
              <div v-if="person.name" class="detail-item">
                <dt class="detail-label">{{ t('form.name') }}</dt>
                <dd class="detail-value">{{ person.name }}</dd>
              </div>
              <div class="detail-item">
                <dt class="detail-label">{{ t('form.gender') }}</dt>
                <dd class="detail-value">{{ t(`form.${person.gender}`) }}</dd>
              </div>
              <div v-if="person.age_min || person.age_max" class="detail-item">
                <dt class="detail-label">{{ t('detail.age') }}</dt>
                <dd class="detail-value">
                  <template v-if="person.age_min && person.age_max">
                    {{ person.age_min }} - {{ person.age_max }}
                  </template>
                  <template v-else-if="person.age_min">
                    {{ person.age_min }}+
                  </template>
                  <template v-else>
                    &lt;{{ person.age_max }}
                  </template>
                </dd>
              </div>
              <div v-if="person.description" class="detail-item">
                <dt class="detail-label">{{ t('form.description') }}</dt>
                <dd class="detail-value">{{ person.description }}</dd>
              </div>
            </dl>
          </section>

          <!-- Event Details -->
          <section class="detail-card">
            <div class="section-header">
              <h2 class="section-heading">{{ t('form.eventDetails') }}</h2>
              <p class="section-hint">{{ eventHint }}</p>
            </div>
            <dl class="detail-list">
              <div class="detail-item">
                <dt class="detail-label">{{ t('form.city') }}</dt>
                <dd class="detail-value">{{ cityName }}</dd>
              </div>
              <div v-if="person.event_location" class="detail-item">
                <dt class="detail-label">{{ t('form.eventLocation') }}</dt>
                <dd class="detail-value">{{ person.event_location }}</dd>
              </div>
              <div v-if="formattedDate" class="detail-item">
                <dt class="detail-label">{{ t('form.eventAt') }}</dt>
                <dd class="detail-value">{{ formattedDate }}</dd>
              </div>
              <div v-if="person.current_status" class="detail-item">
                <dt class="detail-label">{{ t('form.currentStatus') }}</dt>
                <dd class="detail-value">{{ t(`status.${person.current_status}`) }}</dd>
              </div>
            </dl>
          </section>

          <!-- Contact Information -->
          <section class="detail-card">
            <div class="section-header">
              <h2 class="section-heading">{{ t('detail.contact') }}</h2>
              <p class="section-hint">{{ t('detail.contactHint') }}</p>
            </div>
            <ContactSection
              :reporter-name="person.reporter_name"
              :reporter-phone="person.reporter_phone"
              :reporter-email="person.reporter_email"
            />
          </section>

          <!-- Matches Section -->
          <section class="detail-card">
            <div class="section-header">
              <h2 class="section-heading">{{ t('detail.matches') }}</h2>
              <p class="section-hint">{{ t('detail.matchesHint') }}</p>
            </div>
            <template v-if="hasMatches">
              <div class="matches-grid">
                <MatchCard
                  v-for="match in person.candidate_matches"
                  :key="match.id"
                  :match="match"
                />
              </div>
            </template>
            <div v-else class="info-message">
              <p>{{ t('detail.noMatches') }}</p>
            </div>
          </section>
        </div>
      </template>
    </v-container>
  </div>
</template>

<style scoped>
.detail-page {
  --surface: #ffffff;
  --surface-muted: #f6f5f1;
  --text: #0b0c0c;
  --text-muted: #505050;
  --accent: #0b7a3e;
  --accent-dark: #005a30;
  --focus: #ffdd00;
  background: linear-gradient(180deg, #f7f6f1 0%, #ffffff 45%);
  min-height: calc(100vh - 200px);
}

.breadcrumb {
  font-size: 0.875rem;
  display: flex;
  align-items: center;
  gap: 8px;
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
  outline: 3px solid #005ea5;
  outline-offset: 0;
  background: var(--focus);
  color: #0b0c0c;
}

.breadcrumb-separator {
  color: var(--text-muted);
}

.detail-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 24px;
  margin-bottom: 20px;
}

.header-text {
  display: grid;
  gap: 8px;
}

.type-pill {
  align-self: flex-start;
  padding: 4px 12px;
  border-radius: 999px;
  font-size: 0.85rem;
  font-weight: 600;
}

.type-pill.type-missing {
  background: #fff2d6;
  color: #8a5a00;
}

.type-pill.type-found {
  background: #e8f5f1;
  color: #0b7a3e;
}

.page-title {
  font-size: 2rem;
  font-weight: 700;
  line-height: 1.2;
  color: var(--text);
  margin: 0;
}

.page-subtitle {
  font-size: 1rem;
  line-height: 1.5;
  color: var(--text-muted);
  margin: 0;
}

.header-meta {
  font-size: 0.9rem;
  color: var(--text-muted);
  margin: 0;
}

.header-actions {
  display: flex;
  align-items: center;
}

.action-button {
  background: #f6f5f1;
  color: var(--text);
  border: 1px solid #3c3c3c;
  padding: 12px 22px;
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.5;
  cursor: pointer;
  border-radius: 10px;
}

.action-button:hover {
  background: #ecebe5;
}

.action-button:focus {
  outline: 3px solid var(--focus);
  outline-offset: 0;
  background: #ecebe5;
}

.trust-callout {
  display: flex;
  gap: 12px;
  align-items: flex-start;
  background: #f2f8ff;
  border: 1px solid #cbdcf3;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 24px;
}

.callout-title {
  font-size: 0.95rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 4px 0;
}

.callout-text {
  font-size: 0.9rem;
  color: var(--text-muted);
  margin: 0;
}

.detail-content {
  display: grid;
  gap: 24px;
}

.detail-card {
  background: var(--surface);
  border: 1px solid #deded9;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 10px 24px rgba(11, 12, 12, 0.06);
}

.section-header {
  display: grid;
  gap: 4px;
  margin-bottom: 16px;
}

.section-heading {
  font-size: 1.4rem;
  font-weight: 700;
  line-height: 1.3;
  color: var(--text);
  margin: 0;
}

.section-hint {
  font-size: 0.9rem;
  color: var(--text-muted);
  margin: 0;
}

.detail-list {
  margin: 0;
  padding: 0;
  display: grid;
  gap: 12px;
}

.detail-item {
  display: grid;
  gap: 4px;
  padding: 12px 0;
  border-bottom: 1px solid #ecebe5;
}

.detail-item:last-child {
  border-bottom: none;
}

.detail-label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-muted);
  margin: 0;
}

.detail-value {
  font-size: 1rem;
  line-height: 1.5;
  color: var(--text);
  margin: 0;
}

.matches-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 18px;
}

.info-message {
  padding: 16px;
  background: #f9f8f4;
  border: 1px dashed #c8c7c0;
  border-radius: 12px;
}

.info-message p {
  margin: 0;
  font-size: 0.95rem;
  line-height: 1.5;
  color: var(--text-muted);
}

@media (max-width: 720px) {
  .detail-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .action-button {
    width: 100%;
  }
}

@media (max-width: 640px) {
  .detail-card {
    padding: 20px;
  }
}
</style>
