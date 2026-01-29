<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { useQuery } from '@tanstack/vue-query'
import { getPerson } from '@/lib/api/persons.api'
import { useSeo } from '@/composables/useSeo'
import LoadingState from '@/components/common/LoadingState.vue'
import ErrorBanner from '@/components/common/ErrorBanner.vue'
import MatchCard from '@/components/persons/MatchCard.vue'

const route = useRoute()
const { t } = useI18n()

useSeo({
  title: () => `${t('submitted.title')} | ${t('app.title')}`,
  description: () => t('submitted.success'),
})

const personId = computed(() => route.params.id as string)

const { data: person, isLoading, isError, error, refetch } = useQuery({
  queryKey: ['person', personId],
  queryFn: () => getPerson(personId.value),
  enabled: computed(() => !!personId.value),
})

const hasMatches = computed(() => (person.value?.candidate_matches?.length ?? 0) > 0)

const formatDate = (value?: string | null) =>
  value ? new Date(value).toLocaleDateString() : t('submitted.notProvided')

const formatDateTime = (value?: string | null) =>
  value ? new Date(value).toLocaleString() : t('submitted.notProvided')

const reportTypeLabel = computed(() => {
  if (!person.value) return t('submitted.notProvided')
  return person.value.type === 'missing'
    ? t('detail.reportTypeMissing')
    : t('detail.reportTypeFound')
})

const summaryCity = computed(() => person.value?.city || t('submitted.notProvided'))
const summaryDate = computed(() => formatDate(person.value?.event_at))
const summarySubmittedAt = computed(() => formatDateTime(person.value?.created_at))
</script>

<template>
  <v-container class="py-8 submitted-page">
    <LoadingState v-if="isLoading" />

    <ErrorBanner
      v-else-if="isError"
      :message="(error as Error)?.message"
      retryable
      @retry="refetch"
    />

    <template v-else-if="person">
      <section class="submitted-hero">
        <div class="hero-icon">
          <v-icon size="28" color="white">mdi-check</v-icon>
        </div>
        <div>
          <h1 class="submitted-title">{{ t('submitted.title') }}</h1>
          <p class="submitted-subtitle">{{ t('submitted.success') }}</p>
        </div>
      </section>

      <div class="submitted-grid">
        <div class="submitted-card">
          <h2 class="submitted-card-title">{{ t('submitted.nextStepsTitle') }}</h2>
          <ol class="submitted-steps">
            <li>{{ t('submitted.nextStep1') }}</li>
            <li>{{ t('submitted.nextStep2') }}</li>
            <li>{{ t('submitted.nextStep3') }}</li>
          </ol>
        </div>
        <div class="submitted-card">
          <h2 class="submitted-card-title">{{ t('submitted.summaryTitle') }}</h2>
          <dl class="submitted-summary">
            <div>
              <dt>{{ t('submitted.summaryType') }}</dt>
              <dd>{{ reportTypeLabel }}</dd>
            </div>
            <div>
              <dt>{{ t('submitted.summaryCity') }}</dt>
              <dd>{{ summaryCity }}</dd>
            </div>
            <div>
              <dt>{{ t('submitted.summaryDate') }}</dt>
              <dd>{{ summaryDate }}</dd>
            </div>
            <div>
              <dt>{{ t('submitted.summarySubmittedAt') }}</dt>
              <dd>{{ summarySubmittedAt }}</dd>
            </div>
          </dl>
        </div>
      </div>

      <div class="submitted-status">
        <template v-if="hasMatches">
          <div class="matches-header">
            <h2 class="submitted-card-title">{{ t('submitted.matches') }}</h2>
            <p class="matches-hint">{{ t('detail.matchesHint') }}</p>
          </div>
          <v-row>
            <v-col
              v-for="match in person.candidate_matches"
              :key="match.id"
              cols="12"
              sm="6"
              md="4"
            >
              <MatchCard :match="match" />
            </v-col>
          </v-row>
        </template>

        <div v-else class="no-matches">
          <v-alert type="info" variant="outlined" class="mb-4">
            {{ t('submitted.noMatches') }}
          </v-alert>
          <v-alert type="info" variant="tonal" class="mb-4">
            {{ t('submitted.processingNotice') }}
          </v-alert>
          <v-btn variant="outlined" @click="refetch">
            {{ t('submitted.checkMatches') }}
          </v-btn>
        </div>
      </div>

      <v-divider class="my-6" />

      <v-row>
        <v-col cols="12" sm="6">
          <v-btn
            :to="{ name: 'person-detail', params: { id: person.id } }"
            variant="outlined"
            block
          >
            {{ t('submitted.viewReport') }}
          </v-btn>
        </v-col>
        <v-col cols="12" sm="6">
          <v-btn :to="{ name: 'home' }" variant="outlined" block>
            {{ t('submitted.goHome') }}
          </v-btn>
        </v-col>
      </v-row>
    </template>
  </v-container>
</template>

<style scoped>
.submitted-page {
  --surface: #ffffff;
  --surface-muted: #f6f5f1;
  --surface-strong: #f0efea;
  --text: #0b0c0c;
  --text-muted: #505050;
  color: var(--text);
}

.submitted-hero {
  display: flex;
  gap: 16px;
  align-items: flex-start;
  padding: 20px 22px;
  border-radius: 16px;
  border: 1px solid #deded9;
  background: var(--surface);
  box-shadow: 0 10px 24px rgba(11, 12, 12, 0.08);
  margin-bottom: 24px;
}

.hero-icon {
  width: 44px;
  height: 44px;
  border-radius: 999px;
  background: #0b7a3e;
  display: flex;
  align-items: center;
  justify-content: center;
}

.submitted-title {
  margin: 0 0 6px 0;
  font-size: 1.8rem;
  font-weight: 700;
}

.submitted-subtitle {
  margin: 0;
  color: var(--text-muted);
}

.submitted-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
  margin-bottom: 24px;
}

.submitted-card {
  background: var(--surface-muted);
  border: 1px solid #d9d7cf;
  border-radius: 12px;
  padding: 16px 18px;
}

.submitted-card-title {
  margin: 0 0 12px 0;
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--text);
}

.submitted-steps {
  margin: 0;
  padding-left: 18px;
  color: var(--text);
  display: grid;
  gap: 8px;
}

.submitted-summary {
  margin: 0;
  display: grid;
  gap: 10px;
}

.submitted-summary div {
  display: grid;
  grid-template-columns: minmax(120px, 1fr) 2fr;
  gap: 12px;
}

.submitted-summary dt {
  font-weight: 600;
  color: var(--text-muted);
}

.submitted-summary dd {
  margin: 0;
  color: var(--text);
}

.submitted-status {
  margin-bottom: 24px;
}

.matches-header {
  margin-bottom: 12px;
}

.matches-hint {
  margin: 4px 0 0;
  color: var(--text-muted);
}

.no-matches {
  padding: 12px 0;
}

@media (max-width: 900px) {
  .submitted-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 600px) {
  .submitted-hero {
    flex-direction: column;
    align-items: flex-start;
  }

  .submitted-summary div {
    grid-template-columns: 1fr;
    gap: 4px;
  }
}
</style>
