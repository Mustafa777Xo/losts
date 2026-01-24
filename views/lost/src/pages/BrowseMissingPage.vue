<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { useQuery } from '@tanstack/vue-query'
import { listPersons } from '@/lib/api/persons.api'
import { useSeo } from '@/composables/useSeo'
import LoadingState from '@/components/common/LoadingState.vue'
import ErrorBanner from '@/components/common/ErrorBanner.vue'
import PersonCard from '@/components/persons/PersonCard.vue'

const { t } = useI18n()

useSeo({
  title: () => `${t('browse.missing')} | ${t('app.title')}`,
  description: () => t('browse.missingDescription'),
})

const { data: persons, isLoading, isError, error, refetch } = useQuery({
  queryKey: ['persons', 'missing'],
  queryFn: () => listPersons('missing'),
})
</script>

<template>
  <div class="browse-page">
    <v-container style="max-width: 960px;" class="py-8">
      <!-- Breadcrumb / Back Navigation -->
      <div class="breadcrumb mb-6">
        <router-link to="/" class="breadcrumb-link">
          {{ t('nav.home') }}
        </router-link>
      </div>

      <!-- Page Header -->
      <h1 class="page-title mb-2">{{ t('browse.missing') }}</h1>
      <p class="page-description mb-8">{{ t('browse.missingDescription') }}</p>

      <!-- Loading State -->
      <LoadingState v-if="isLoading" />

      <!-- Error State -->
      <div v-else-if="isError" class="error-section">
        <ErrorBanner
          :message="(error as Error)?.message"
          retryable
          @retry="refetch"
        />
      </div>

      <!-- Results -->
      <template v-else-if="persons && persons.length > 0">
        <div class="results-count mb-6">
          <p class="count-text">{{ persons.length }} {{ t('browse.resultsFound') }}</p>
        </div>
        
        <div class="person-grid">
          <PersonCard
            v-for="person in persons"
            :key="person.id"
            :person="person"
          />
        </div>
      </template>

      <!-- Empty State -->
      <div v-else class="empty-state">
        <p class="empty-text">{{ t('browse.noResults') }}</p>
      </div>
    </v-container>
  </div>
</template>

<style scoped>
.browse-page {
  background: #ffffff;
  min-height: calc(100vh - 200px);
}

.breadcrumb {
  font-size: 0.875rem;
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
  background: #ffdd00;
  color: #0b0c0c;
}

.page-title {
  font-size: 2rem;
  font-weight: 700;
  line-height: 1.2;
  color: #0b0c0c;
  margin: 0;
}

.page-description {
  font-size: 1rem;
  line-height: 1.5;
  color: #505050;
  margin: 0;
}

.results-count {
  padding: 12px 0;
  border-top: 1px solid #b1b4b6;
  border-bottom: 1px solid #b1b4b6;
}

.count-text {
  font-size: 1rem;
  font-weight: 700;
  color: #0b0c0c;
  margin: 0;
}

.person-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
  gap: 16px;
  margin-top: 24px;
}

.error-section {
  margin-top: 24px;
}

.empty-state {
  padding: 48px 24px;
  text-align: center;
  border: 1px solid #b1b4b6;
  background: #f8f8f8;
}

.empty-text {
  font-size: 1rem;
  color: #505050;
  margin: 0;
}

@media (max-width: 480px) {
  .person-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>
