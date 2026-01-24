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
</script>

<template>
  <v-container class="py-8">
    <LoadingState v-if="isLoading" />

    <ErrorBanner
      v-else-if="isError"
      :message="(error as Error)?.message"
      retryable
      @retry="refetch"
    />

    <template v-else-if="person">
      <div class="text-center mb-8">
        <v-icon size="64" color="black" class="mb-4">mdi-check-circle</v-icon>
        <h1 class="text-h4 font-weight-bold mb-2">{{ t('submitted.title') }}</h1>
        <p class="text-body-1 text-grey-darken-1">{{ t('submitted.success') }}</p>
      </div>

      <template v-if="hasMatches">
        <h2 class="text-h5 font-weight-bold mb-4">{{ t('submitted.matches') }}</h2>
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

      <v-alert v-else type="info" variant="outlined" class="mb-6">
        {{ t('submitted.noMatches') }}
      </v-alert>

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
