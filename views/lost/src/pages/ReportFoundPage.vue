<script setup lang="ts">
import { ref, computed, onBeforeUnmount, watch, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { useMutation } from '@tanstack/vue-query'
import { foundPersonSchema, type FoundPersonFormData } from '@/lib/validation/found.schema'
import { createPersonWithImages } from '@/lib/api/persons.api'
import type { PersonCreate, ValidationErrorDetail } from '@/types/api'
import { ApiError } from '@/lib/api/http'
import { useSeo } from '@/composables/useSeo'
import CitySelect from '@/components/persons/CitySelect.vue'
import PhotoUploader from '@/components/persons/PhotoUploader.vue'
import ErrorBanner from '@/components/common/ErrorBanner.vue'

const router = useRouter()
const { t } = useI18n()
useSeo({
  title: () => `${t('nav.reportFound')} | ${t('app.title')}`,
  description: () => t('home.reportFoundDesc'),
})


const formData = ref<FoundPersonFormData>({
  name: null,
  gender: 'male',
  age_min: null,
  age_max: null,
  city: '',
  event_at: '',
  event_location: '',
  current_status: 'unknown',
  current_location: null,
  description: null,
  reporter_name: '',
  reporter_phone: '',
  reporter_email: null,
})

const photos = ref<File[]>([])
const fieldErrors = ref<Record<string, string[]>>({})
const imageErrors = ref<Record<number, string[]>>({})
const serverError = ref<string | null>(null)
const errorBannerRef = ref<HTMLElement | null>(null)
const photoSectionRef = ref<HTMLElement | null>(null)
const acceptedTerms = ref(false)

const currentStep = ref(1)
const totalSteps = 3
const formShell = ref<HTMLElement | null>(null)
const optionalDetailsOpen = ref(false)

const stepFields: Record<number, string[]> = {
  1: ['name', 'gender', 'age_min', 'age_max', 'description'],
  2: ['current_status', 'current_location', 'city', 'event_at', 'event_location'],
  3: ['reporter_name', 'reporter_phone', 'reporter_email'],
}

const fieldStepMap: Record<string, number> = {
  name: 1,
  gender: 1,
  age_min: 1,
  age_max: 1,
  description: 1,
  current_status: 2,
  current_location: 2,
  city: 2,
  event_at: 2,
  event_location: 2,
  reporter_name: 3,
  reporter_phone: 3,
  reporter_email: 3,
  photos: 3,
  terms: 3,
}

const optionalFields = ['name', 'description']

const steps = computed(() => [
  { key: 'person', title: t('form.stepPersonTitle') },
  { key: 'status', title: t('form.stepStatusTitle') },
  { key: 'contact', title: t('form.stepContactTitle') },
])

const progressPercent = computed(() =>
  Math.min(100, Math.round((currentStep.value / totalSteps) * 100))
)

const statusOptions = computed(() => [
  { value: 'alive', title: t('status.alive') },
  { value: 'injured', title: t('status.injured') },
  { value: 'deceased', title: t('status.deceased') },
  { value: 'unknown', title: t('status.unknown') },
])

const loadingSteps = computed(() => [
  { key: 'validate', title: t('form.processingStepValidate') },
  { key: 'photos', title: t('form.processingStepPhotos') },
  { key: 'save', title: t('form.processingStepSave') },
  { key: 'match', title: t('form.processingStepMatch') },
])

const loadingStepIndex = ref(0)
let loadingTimeouts: number[] = []

const stepState = (stepNumber: number) => {
  if (stepNumber < currentStep.value) return 'complete'
  if (stepNumber === currentStep.value) return 'active'
  return 'pending'
}

const loadingStepState = (index: number) => {
  if (index < loadingStepIndex.value) return 'complete'
  if (index === loadingStepIndex.value) return 'active'
  return 'pending'
}

const scrollToFirstError = () => {
  setTimeout(() => {
    const firstErrorField = document.querySelector(
      '.form-input-error, .v-input--error, .v-field--error, .photo-error, .general-errors'
    )
    if (firstErrorField) {
      firstErrorField.scrollIntoView({ behavior: 'smooth', block: 'center' })
    }
  }, 100)
}

const scrollToTop = () => {
  formShell.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const focusErrorBanner = async () => {
  await nextTick()
  const target = errorBannerRef.value
  if (target) {
    target.scrollIntoView({ behavior: 'smooth', block: 'start' })
    target.focus()
  }
}

const focusPhotoSection = async () => {
  await nextTick()
  const target = photoSectionRef.value || errorBannerRef.value
  if (target) {
    target.scrollIntoView({ behavior: 'smooth', block: 'start' })
    if (target === errorBannerRef.value) {
      target.focus()
    }
  }
}

const buildFieldErrors = (issues: any[]) => {
  const errors: Record<string, string[]> = {}
  issues.forEach((error) => {
    const field = error.path[0] as string
    if (!errors[field]) {
      errors[field] = []
    }
    errors[field].push(error.message)
  })
  return errors
}

const openOptionalIfNeeded = (errors: Record<string, string[]>) => {
  if (optionalFields.some((field) => errors[field]?.length)) {
    optionalDetailsOpen.value = true
  }
}

const getPhotoErrors = () => {
  if (photos.value.length === 0) {
    return [t('validation.photosRequired')]
  }

  if (photos.value.length > 3) {
    return [t('validation.photosMax')]
  }

  return []
}

const validatePhotos = () => {
  const photoErrors = getPhotoErrors()
  const nextErrors = { ...fieldErrors.value }

  if (photoErrors.length) {
    nextErrors.photos = photoErrors
  } else {
    delete nextErrors.photos
  }

  fieldErrors.value = nextErrors
  return photoErrors.length === 0
}

const applyTermsError = (errors: Record<string, string[]>) => {
  if (!acceptedTerms.value) {
    errors.terms = [t('form.termsRequired')]
    return false
  }
  delete errors.terms
  return true
}

const validateTerms = () => {
  const nextErrors = { ...fieldErrors.value }
  const isValid = applyTermsError(nextErrors)
  fieldErrors.value = nextErrors
  return isValid
}

const validateFields = (fields: string[]) => {
  const result = foundPersonSchema.safeParse(formData.value)
  const issues = result.success ? [] : result.error.issues
  const nextErrors = { ...fieldErrors.value }
  let hasErrors = false

  fields.forEach((field) => {
    const messages = issues
      .filter((issue: any) => issue.path[0] === field)
      .map((issue: any) => issue.message)

    if (messages.length) {
      nextErrors[field] = messages
      hasErrors = true
    } else {
      delete nextErrors[field]
    }
  })

  fieldErrors.value = nextErrors
  openOptionalIfNeeded(nextErrors)

  return !hasErrors
}

const validateField = (field: string) => validateFields([field])
const validateAgeRange = () => validateFields(['age_min', 'age_max'])

const getFirstErrorStep = (errors: Record<string, string[]>) => {
  const stepsWithErrors = Object.keys(errors)
    .map((field) => fieldStepMap[field])
    .filter((step): step is number => typeof step === 'number')

  return stepsWithErrors.length ? Math.min(...stepsWithErrors) : null
}

const validateStep = (step: number) => {
  const fields = stepFields[step] || []
  const fieldsValid = validateFields(fields)
  const photosValid = step === 3 ? validatePhotos() : true
  const termsValid = step === 3 ? validateTerms() : true

  if (!fieldsValid || !photosValid || !termsValid) {
    scrollToFirstError()
    return false
  }

  return true
}

const handleNext = () => {
  if (!validateStep(currentStep.value)) return
  currentStep.value = Math.min(totalSteps, currentStep.value + 1)
  scrollToTop()
}

const handleBack = () => {
  if (currentStep.value <= 1) return
  currentStep.value = Math.max(1, currentStep.value - 1)
  scrollToTop()
}

const handleOptionalToggle = (event: Event) => {
  const target = event.target as HTMLDetailsElement
  optionalDetailsOpen.value = target.open
}

const mutation = useMutation({
  mutationFn: async () => {
    const payload: PersonCreate = {
      type: 'found',
      name: formData.value.name || undefined,
      gender: formData.value.gender,
      age_min: formData.value.age_min ?? undefined,
      age_max: formData.value.age_max ?? undefined,
      city: formData.value.city,
      event_at: new Date(formData.value.event_at).toISOString(),
      event_location: formData.value.event_location,
      current_status: formData.value.current_status,
      description: formData.value.description || undefined,
      contact: {
        name: formData.value.reporter_name,
        phone: formData.value.reporter_phone,
        email: formData.value.reporter_email || undefined,
      },
    }

    return await createPersonWithImages(payload, photos.value)
  },
  onSuccess: (person) => {
    router.push({ name: 'submitted', params: { id: person.id } })
  },
  onError: async (error) => {
    if (error instanceof ApiError) {
      // Handle 503 Service Unavailable (database connection issues)
      if (error.status === 503) {
        const detail = error.data as { detail?: string }
        serverError.value = detail?.detail || 'Service temporarily unavailable. Please try again in a moment.'
        await focusErrorBanner()
        return
      }

      // Handle 500 Internal Server Error
      if (error.status === 500) {
        const detail = error.data as { detail?: string }
        serverError.value = detail?.detail || 'An error occurred. Please try again.'
        await focusErrorBanner()
        return
      }

      const detail = error.data as { detail?: ValidationErrorDetail | string }

      if (typeof detail?.detail === 'object' && 'error' in detail.detail) {
        const validationError = detail.detail as ValidationErrorDetail

        if (validationError.details.person) {
          serverError.value = validationError.details.person.join(', ')
        }

        if (validationError.details.images) {
          imageErrors.value = {}
          for (const imgError of validationError.details.images) {
            imageErrors.value[imgError.index] = imgError.errors
          }
        }

        if (validationError.details.images && validationError.details.images.length > 0) {
          if (!serverError.value) {
            serverError.value = t('error.imageValidationFailed')
          }
          await focusPhotoSection()
          return
        }
        await focusErrorBanner()
        return
      } else if (typeof detail?.detail === 'string') {
        serverError.value = detail.detail
        await focusErrorBanner()
        return
      } else {
        serverError.value = t('error.generic')
        await focusErrorBanner()
        return
      }
    } else {
      serverError.value = t('error.generic')
      await focusErrorBanner()
    }
  },
})

const isSubmitting = computed(() => mutation.isPending.value)

const handleSubmit = () => {
  serverError.value = null
  imageErrors.value = {}
  const isValid = validateForm()
  if (!isValid) {
    serverError.value = t('error.formValidationFailed')
    return
  }
  mutation.mutate()
}

const validateForm = () => {
  const result = foundPersonSchema.safeParse(formData.value)
  const nextErrors = result.success ? {} : buildFieldErrors(result.error.issues)
  const photoErrors = getPhotoErrors()

  if (photoErrors.length) {
    nextErrors.photos = photoErrors
  }

  applyTermsError(nextErrors)

  fieldErrors.value = nextErrors
  openOptionalIfNeeded(nextErrors)

  if (Object.keys(nextErrors).length > 0) {
    const firstStep = getFirstErrorStep(nextErrors)
    if (firstStep) {
      currentStep.value = firstStep
    }
    scrollToFirstError()
    return false
  }

  return true
}

const getFieldError = (field: string) => fieldErrors.value[field] || []

const startLoadingGuide = () => {
  loadingStepIndex.value = 0
  const delays = [1200, 2500, 2200]
  let totalDelay = 0
  loadingTimeouts = []

  delays.forEach((delay, index) => {
    totalDelay += delay
    const timeout = window.setTimeout(() => {
      loadingStepIndex.value = Math.min(index + 1, loadingSteps.value.length - 1)
    }, totalDelay)
    loadingTimeouts.push(timeout)
  })
}

const stopLoadingGuide = () => {
  loadingTimeouts.forEach((timeout) => window.clearTimeout(timeout))
  loadingTimeouts = []
  loadingStepIndex.value = 0
}

watch(isSubmitting, (nextValue) => {
  if (nextValue) {
    startLoadingGuide()
  } else {
    stopLoadingGuide()
  }
})

watch(photos, () => {
  if (fieldErrors.value.photos) {
    validatePhotos()
  }
})

onBeforeUnmount(() => {
  stopLoadingGuide()
})
</script>

<template>
  <div class="form-page">
    <v-container style="max-width: 900px;" class="py-8">
      <!-- Breadcrumb -->
      <div class="breadcrumb mb-6">
        <router-link to="/" class="breadcrumb-link">
          {{ t('nav.home') }}
        </router-link>
      </div>

      <!-- Page Header -->
      <div class="page-header">
        <h1 class="page-title">{{ t('nav.reportFound') }}</h1>
        <p class="page-description">{{ t('home.reportFoundDesc') }}</p>
      </div>

      <div class="gov-guidance">
        <div class="guidance-header">
          <v-icon size="22" color="primary">mdi-information-outline</v-icon>
          <div>
            <p class="guidance-title">{{ t('form.guidanceTitle') }}</p>
            <p class="guidance-subtitle">{{ t('form.guidanceSubtitle') }}</p>
          </div>
        </div>
        <ol class="guidance-list">
          <li>
            <span class="guidance-index">1</span>
            <span>{{ t('form.guidanceStep1') }}</span>
          </li>
          <li>
            <span class="guidance-index">2</span>
            <span>{{ t('form.guidanceStep2') }}</span>
          </li>
          <li>
            <span class="guidance-index">3</span>
            <span>{{ t('form.guidanceStep3') }}</span>
          </li>
        </ol>
        <p class="guidance-time">{{ t('form.guidanceTime') }}</p>
      </div>

      <div v-if="serverError" ref="errorBannerRef" class="form-error-banner" tabindex="-1">
        <ErrorBanner :message="serverError" />
      </div>

      <form @submit.prevent="handleSubmit" class="gov-form" :aria-busy="isSubmitting">
        <div ref="formShell" class="form-shell">
          <div class="stepper">
            <div class="stepper-header">
              <p class="stepper-title">{{ t('form.stepIndicator', { current: currentStep, total: totalSteps }) }}</p>
              <p class="stepper-note">{{ t('form.stepNote') }}</p>
            </div>
            <div class="stepper-bar">
              <span class="stepper-bar-fill" :style="{ width: `${progressPercent}%` }"></span>
            </div>
            <ol class="stepper-list">
              <li
                v-for="(step, index) in steps"
                :key="step.key"
                class="stepper-item"
                :class="stepState(index + 1)"
              >
                <span class="stepper-index">{{ index + 1 }}</span>
                <span class="stepper-label">{{ step.title }}</span>
              </li>
            </ol>
          </div>

          <div v-if="isSubmitting" class="guided-loading" role="status" aria-live="polite">
            <div class="loading-header">
              <span class="loading-spinner" aria-hidden="true"></span>
              <div>
                <p class="loading-title">{{ t('form.processingTitle') }}</p>
                <p class="loading-note">{{ t('form.processingNote') }}</p>
              </div>
            </div>
            <ol class="loading-steps">
              <li
                v-for="(step, index) in loadingSteps"
                :key="step.key"
                class="loading-step"
                :class="loadingStepState(index)"
              >
                <span class="loading-dot" aria-hidden="true"></span>
                <span>{{ step.title }}</span>
              </li>
            </ol>
          </div>

          <div class="form-body" :class="{ 'form-disabled': isSubmitting }">
            <section v-if="currentStep === 1" class="form-step" aria-labelledby="step-person">
              <h2 id="step-person" class="step-title">{{ t('form.stepPersonTitle') }}</h2>
              <p class="step-description">{{ t('form.stepPersonHint') }}</p>

              <div class="form-group">
                <label class="form-label">{{ t('form.gender') }} <span class="required-label">{{ t('form.required') }}</span></label>
                <div class="radio-group">
                  <label class="radio-item" for="gender-male">
                    <input
                      id="gender-male"
                      v-model="formData.gender"
                      type="radio"
                      value="male"
                      class="radio-input"
                      @change="validateField('gender')"
                    />
                    <span class="radio-label">{{ t('form.male') }}</span>
                  </label>
                  <label class="radio-item" for="gender-female">
                    <input
                      id="gender-female"
                      v-model="formData.gender"
                      type="radio"
                      value="female"
                      class="radio-input"
                      @change="validateField('gender')"
                    />
                    <span class="radio-label">{{ t('form.female') }}</span>
                  </label>
                </div>
                <p v-if="getFieldError('gender').length" class="form-error">
                  {{ getFieldError('gender')[0] }}
                </p>
              </div>

              <div class="form-group">
                <label class="form-label" for="age_min">{{ t('form.ageMin') }}</label>
                <span class="form-hint">{{ t('form.ageHelp') }}</span>
                <input
                  id="age_min"
                  v-model.number="formData.age_min"
                  type="number"
                  min="0"
                  max="120"
                  inputmode="numeric"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('age_min').length }"
                  :aria-invalid="getFieldError('age_min').length > 0"
                  @blur="validateAgeRange"
                />
                <p v-if="getFieldError('age_min').length" class="form-error">
                  {{ getFieldError('age_min')[0] }}
                </p>
              </div>

              <div class="form-group">
                <label class="form-label" for="age_max">{{ t('form.ageMax') }}</label>
                <input
                  id="age_max"
                  v-model.number="formData.age_max"
                  type="number"
                  min="0"
                  max="120"
                  inputmode="numeric"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('age_max').length }"
                  :aria-invalid="getFieldError('age_max').length > 0"
                  @blur="validateAgeRange"
                />
                <p v-if="getFieldError('age_max').length" class="form-error">
                  {{ getFieldError('age_max')[0] }}
                </p>
              </div>

              <details class="optional-details" :open="optionalDetailsOpen" @toggle="handleOptionalToggle">
                <summary class="optional-summary">
                  <span>{{ t('form.optionalDetails') }}</span>
                  <span class="optional-subtext">{{ t('form.optionalDetailsHint') }}</span>
                </summary>
                <div class="optional-body">
                  <div class="form-group">
                    <label class="form-label" for="name">
                      {{ t('form.name') }}
                      <span class="optional-label">{{ t('form.optional') }}</span>
                    </label>
                    <input
                      id="name"
                      v-model="formData.name"
                      type="text"
                      autocomplete="name"
                      class="form-input"
                      :class="{ 'form-input-error': getFieldError('name').length }"
                      :aria-invalid="getFieldError('name').length > 0"
                      @blur="validateField('name')"
                    />
                    <p v-if="getFieldError('name').length" class="form-error">
                      {{ getFieldError('name')[0] }}
                    </p>
                  </div>

                  <div class="form-group">
                    <label class="form-label" for="description">
                      {{ t('form.description') }}
                      <span class="optional-label">{{ t('form.optional') }}</span>
                    </label>
                    <span class="form-hint">{{ t('form.descriptionHint') }}</span>
                    <textarea
                      id="description"
                      v-model="formData.description"
                      rows="5"
                      class="form-textarea"
                      :class="{ 'form-input-error': getFieldError('description').length }"
                      :aria-invalid="getFieldError('description').length > 0"
                      @blur="validateField('description')"
                    />
                    <p v-if="getFieldError('description').length" class="form-error">
                      {{ getFieldError('description')[0] }}
                    </p>
                  </div>
                </div>
              </details>
            </section>

            <section v-if="currentStep === 2" class="form-step" aria-labelledby="step-status">
              <h2 id="step-status" class="step-title">{{ t('form.stepStatusTitle') }}</h2>
              <p class="step-description">{{ t('form.currentStatusDescription') }}</p>

              <div class="form-group">
                <label class="form-label" for="current_status">{{ t('form.currentStatus') }} <span class="required-label">{{ t('form.required') }}</span></label>
                <span class="form-hint">{{ t('form.statusHelp') }}</span>
                <select
                  id="current_status"
                  v-model="formData.current_status"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('current_status').length }"
                  :aria-invalid="getFieldError('current_status').length > 0"
                  @change="validateField('current_status')"
                >
                  <option value="">{{ t('form.selectStatus') }}</option>
                  <option v-for="option in statusOptions" :key="option.value" :value="option.value">
                    {{ option.title }}
                  </option>
                </select>
                <p v-if="getFieldError('current_status').length" class="form-error">
                  {{ getFieldError('current_status')[0] }}
                </p>
              </div>

              <div class="form-group">
                <label class="form-label" for="current_location">
                  {{ t('form.currentLocation') }}
                  <span class="optional-label">{{ t('form.optional') }}</span>
                </label>
                <span class="form-hint">{{ t('form.currentLocationHelp') }}</span>
                <input
                  id="current_location"
                  v-model="formData.current_location"
                  type="text"
                  autocomplete="organization"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('current_location').length }"
                  :aria-invalid="getFieldError('current_location').length > 0"
                  @blur="validateField('current_location')"
                />
                <p v-if="getFieldError('current_location').length" class="form-error">
                  {{ getFieldError('current_location')[0] }}
                </p>
              </div>

              <div class="form-divider"></div>

              <div class="form-group">
                <span class="form-label">{{ t('form.city') }} <span class="required-label">{{ t('form.required') }}</span></span>
                <CitySelect
                  v-model="formData.city"
                  :error-messages="getFieldError('city')"
                  hide-label
                  @update:modelValue="validateField('city')"
                />
              </div>

              <div class="form-group">
                <label class="form-label" for="event_at">{{ t('form.eventAt') }} <span class="required-label">{{ t('form.required') }}</span></label>
                <span class="form-hint">{{ t('form.eventDateHelpFound') }}</span>
                <input
                  id="event_at"
                  v-model="formData.event_at"
                  type="date"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('event_at').length }"
                  :aria-invalid="getFieldError('event_at').length > 0"
                  @blur="validateField('event_at')"
                />
                <p v-if="getFieldError('event_at').length" class="form-error">
                  {{ getFieldError('event_at')[0] }}
                </p>
              </div>

              <div class="form-group">
                <label class="form-label" for="event_location">{{ t('form.eventLocation') }} <span class="required-label">{{ t('form.required') }}</span></label>
                <span class="form-hint">{{ t('form.eventLocationHelp') }}</span>
                <input
                  id="event_location"
                  v-model="formData.event_location"
                  type="text"
                  autocomplete="street-address"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('event_location').length }"
                  :aria-invalid="getFieldError('event_location').length > 0"
                  @blur="validateField('event_location')"
                />
                <p v-if="getFieldError('event_location').length" class="form-error">
                  {{ getFieldError('event_location')[0] }}
                </p>
              </div>
            </section>

            <section v-if="currentStep === 3" class="form-step" aria-labelledby="step-contact">
              <h2 id="step-contact" class="step-title">{{ t('form.stepContactTitle') }}</h2>
              <p class="step-description">{{ t('form.contactDescription') }}</p>
              <p class="step-description step-privacy">{{ t('form.contactPrivacyNote') }}</p>

              <div class="form-group">
                <label class="form-label" for="reporter_name">{{ t('form.reporterName') }} <span class="required-label">{{ t('form.required') }}</span></label>
                <input
                  id="reporter_name"
                  v-model="formData.reporter_name"
                  type="text"
                  autocomplete="name"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('reporter_name').length }"
                  :aria-invalid="getFieldError('reporter_name').length > 0"
                  @blur="validateField('reporter_name')"
                />
                <p v-if="getFieldError('reporter_name').length" class="form-error">
                  {{ getFieldError('reporter_name')[0] }}
                </p>
              </div>

              <div class="form-group">
                <label class="form-label" for="reporter_phone">{{ t('form.reporterPhone') }} <span class="required-label">{{ t('form.required') }}</span></label>
                <span class="form-hint">{{ t('form.phoneHint') }}</span>
                <input
                  id="reporter_phone"
                  v-model="formData.reporter_phone"
                  type="tel"
                  inputmode="tel"
                  autocomplete="tel"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('reporter_phone').length }"
                  :aria-invalid="getFieldError('reporter_phone').length > 0"
                  @blur="validateField('reporter_phone')"
                />
                <p v-if="getFieldError('reporter_phone').length" class="form-error">
                  {{ getFieldError('reporter_phone')[0] }}
                </p>
              </div>

              <div class="form-group">
                <label class="form-label" for="reporter_email">
                  {{ t('form.reporterEmail') }}
                  <span class="optional-label">{{ t('form.optional') }}</span>
                </label>
                <input
                  id="reporter_email"
                  v-model="formData.reporter_email"
                  type="email"
                  autocomplete="email"
                  class="form-input"
                  :class="{ 'form-input-error': getFieldError('reporter_email').length }"
                  :aria-invalid="getFieldError('reporter_email').length > 0"
                  @blur="validateField('reporter_email')"
                />
                <p v-if="getFieldError('reporter_email').length" class="form-error">
                  {{ getFieldError('reporter_email')[0] }}
                </p>
              </div>

              <div class="form-divider"></div>

              <div ref="photoSectionRef" class="form-group">
                <p class="form-hint">{{ t('form.photosDescription') }}</p>
                <p class="form-hint">{{ t('form.photosMatchHint') }}</p>
                <p class="form-hint form-hint-strong">{{ t('form.photosQualityNote') }}</p>
                <PhotoUploader
                  v-model="photos"
                  :error-messages="getFieldError('photos')"
                  :image-errors="imageErrors"
                  @update:modelValue="validatePhotos"
                />
              </div>

              <div class="terms-group" :class="{ 'form-input-error': getFieldError('terms').length }">
                <label class="terms-label">
                  <input
                    v-model="acceptedTerms"
                    type="checkbox"
                    class="terms-checkbox"
                    :disabled="isSubmitting"
                    :aria-invalid="getFieldError('terms').length > 0"
                    @change="validateTerms"
                  />
                  <span class="terms-text">
                    {{ t('form.termsConfirm') }}
                    <router-link to="/terms" class="terms-link">{{ t('form.termsLink') }}</router-link>
                    {{ t('form.termsAnd') }}
                    <router-link to="/privacy" class="terms-link">{{ t('form.privacyLink') }}</router-link>.
                  </span>
                </label>
                <p v-if="getFieldError('terms').length" class="form-error">
                  {{ getFieldError('terms')[0] }}
                </p>
              </div>
            </section>
          </div>

          <div class="form-actions" :class="{ 'form-disabled': isSubmitting }">
            <button
              v-if="currentStep > 1"
              type="button"
              class="gov-button-secondary"
              :disabled="isSubmitting"
              @click="handleBack"
            >
              {{ t('common.back') }}
            </button>
            <button
              v-if="currentStep < totalSteps"
              type="button"
              class="gov-button"
              :disabled="isSubmitting"
              @click="handleNext"
            >
              {{ t('common.next') }}
            </button>
            <button
              v-else
              type="submit"
              class="gov-button gov-button-submit"
              :disabled="isSubmitting"
            >
              {{ isSubmitting ? t('form.submitting') : t('form.submit') }}
            </button>
          </div>
        </div>
      </form>
    </v-container>
  </div>
</template>

<style scoped>
.form-page {
  --surface: #ffffff;
  --surface-muted: #f6f5f1;
  --surface-strong: #f0efea;
  --text: #0b0c0c;
  --text-muted: #505050;
  --border: #1b1b1b;
  --accent: #0b7a3e;
  --accent-dark: #005a30;
  --focus: #ffdd00;
  --danger: #d4351c;
  background: linear-gradient(180deg, #f7f6f1 0%, #ffffff 45%);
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
  background: var(--focus);
  color: #0b0c0c;
}

.page-header {
  margin-bottom: 24px;
}

.page-title {
  font-size: 2rem;
  font-weight: 700;
  line-height: 1.2;
  color: var(--text);
  margin: 0 0 8px 0;
}

.page-description {
  font-size: 1rem;
  line-height: 1.5;
  color: var(--text-muted);
  margin: 0;
}

.gov-guidance {
  background: var(--surface-muted);
  border: 1px solid #d9d7cf;
  border-radius: 12px;
  padding: 18px 20px;
  margin-bottom: 24px;
}

.guidance-header {
  display: flex;
  gap: 12px;
  align-items: flex-start;
}

.guidance-title {
  margin: 0;
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--text);
}

.guidance-subtitle {
  margin: 4px 0 0;
  color: var(--text-muted);
  font-size: 0.95rem;
}

.guidance-list {
  list-style: none;
  padding: 0;
  margin: 12px 0 0;
  display: grid;
  gap: 10px;
}

.guidance-list li {
  display: flex;
  gap: 12px;
  align-items: center;
  color: var(--text);
}

.guidance-index {
  width: 28px;
  height: 28px;
  border-radius: 999px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid #1b1b1b;
  font-weight: 700;
  font-size: 0.9rem;
  background: var(--surface-strong);
}

.guidance-time {
  margin: 12px 0 0;
  font-weight: 600;
  color: var(--text);
}

.form-error-banner {
  scroll-margin-top: 24px;
}

.form-error-banner:focus {
  outline: 3px solid var(--focus);
  outline-offset: 2px;
}

.gov-form {
  max-width: 100%;
}

.form-shell {
  background: var(--surface);
  border: 1px solid #deded9;
  border-radius: 16px;
  padding: 28px 32px;
  box-shadow: 0 12px 30px rgba(11, 12, 12, 0.08);
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.stepper {
  display: grid;
  gap: 12px;
  padding-bottom: 20px;
  border-bottom: 1px solid #e4e4de;
}

.stepper-header {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.stepper-title {
  font-size: 0.95rem;
  font-weight: 700;
  color: var(--text);
  margin: 0;
}

.stepper-note {
  font-size: 0.875rem;
  color: var(--text-muted);
  margin: 0;
}

.stepper-bar {
  height: 6px;
  background: #ecebe5;
  border-radius: 999px;
  overflow: hidden;
}

.stepper-bar-fill {
  display: block;
  height: 100%;
  background: var(--accent);
  transition: width 0.2s ease;
}

.stepper-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: grid;
  gap: 8px;
}

.stepper-item {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 0.95rem;
  color: var(--text-muted);
}

.stepper-item.complete {
  color: #1b5e20;
}

.stepper-item.active {
  color: var(--text);
  font-weight: 600;
}

.stepper-index {
  width: 26px;
  height: 26px;
  border-radius: 50%;
  border: 1px solid #c6c6c0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.85rem;
  background: #ffffff;
  color: var(--text-muted);
}

.stepper-item.complete .stepper-index {
  background: var(--accent);
  border-color: var(--accent);
  color: #ffffff;
}

.stepper-item.active .stepper-index {
  border-color: var(--accent);
  color: var(--accent);
}

.form-body {
  display: grid;
  gap: 24px;
}

.form-step {
  display: grid;
  gap: 18px;
}

.step-title {
  font-size: 1.4rem;
  font-weight: 700;
  margin: 0;
  color: var(--text);
}

.step-description {
  font-size: 0.95rem;
  color: var(--text-muted);
  margin: 0;
}

.step-privacy {
  font-weight: 600;
  color: var(--text);
  margin-top: -6px;
}

.form-group {
  display: grid;
  gap: 6px;
}

.form-label {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 1rem;
  font-weight: 700;
  color: var(--text);
}

.required-label,
.optional-label {
  font-size: 0.85rem;
  font-weight: 500;
  color: var(--text-muted);
}

.form-hint {
  font-size: 0.875rem;
  line-height: 1.4;
  color: var(--text-muted);
  margin: 0;
}

.form-hint-strong {
  font-weight: 600;
  color: var(--text);
}

.terms-group {
  border: 1px solid #d9d7cf;
  border-radius: 10px;
  padding: 12px 14px;
  background: #fffdf5;
}

.terms-label {
  display: flex;
  gap: 10px;
  align-items: flex-start;
  font-size: 0.95rem;
  color: var(--text);
}

.terms-checkbox {
  margin-top: 4px;
}

.terms-text {
  line-height: 1.5;
}

.terms-link {
  color: #005ea5;
  text-decoration: underline;
  text-underline-offset: 3px;
}

.terms-link:hover {
  text-decoration-thickness: 3px;
}

.terms-link:focus {
  outline: 2px solid #005ea5;
  outline-offset: 2px;
  border-radius: 2px;
}

.terms-group.form-input-error {
  border-color: var(--danger);
  background: #fff6f6;
}

.form-input,
.form-textarea {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid #2a2a2a;
  border-radius: 10px;
  font-size: 1rem;
  line-height: 1.5;
  font-family: inherit;
  background: #ffffff;
  color: var(--text);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.form-input:focus,
.form-textarea:focus {
  outline: 3px solid var(--focus);
  outline-offset: 0;
  border-color: #0b0c0c;
}

.form-input-error {
  border-color: var(--danger);
  background: #fff6f6;
}

.form-input-error:focus {
  border-color: var(--danger);
}

.form-error {
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--danger);
  margin: 0;
}

.form-error::before {
  content: "! ";
}

.radio-group {
  display: grid;
  gap: 10px;
}

.radio-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border-radius: 10px;
  border: 1px solid #d0cfc9;
  background: #ffffff;
  cursor: pointer;
}

.radio-input {
  width: 20px;
  height: 20px;
  margin: 0;
  cursor: pointer;
}

.radio-label {
  font-size: 1rem;
  line-height: 1.5;
  color: var(--text);
}

.form-divider {
  height: 1px;
  background: #e2e1db;
  border: none;
}

.optional-details {
  border: 1px dashed #c8c7c0;
  border-radius: 12px;
  padding: 12px 16px;
  background: var(--surface-muted);
}

.optional-details[open] {
  background: #ffffff;
}

.optional-summary {
  display: flex;
  flex-direction: column;
  gap: 2px;
  font-weight: 600;
  color: var(--text);
  cursor: pointer;
}

.optional-summary::marker {
  color: var(--text-muted);
}

.optional-subtext {
  font-size: 0.85rem;
  color: var(--text-muted);
  font-weight: 400;
}

.optional-body {
  margin-top: 16px;
  display: grid;
  gap: 16px;
}

.guided-loading {
  border: 1px solid #cfe3d0;
  background: #f2faf3;
  border-radius: 12px;
  padding: 16px;
  display: grid;
  gap: 12px;
}

.loading-header {
  display: flex;
  gap: 12px;
  align-items: flex-start;
}

.loading-spinner {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  border: 2px solid #cfe3d0;
  border-top-color: var(--accent);
  animation: spin 1s linear infinite;
  margin-top: 2px;
}

.loading-title {
  font-size: 1rem;
  font-weight: 700;
  margin: 0;
  color: var(--text);
}

.loading-note {
  font-size: 0.875rem;
  margin: 4px 0 0 0;
  color: var(--text-muted);
}

.loading-steps {
  list-style: none;
  margin: 0;
  padding: 0;
  display: grid;
  gap: 10px;
}

.loading-step {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  font-size: 0.9rem;
  color: var(--text-muted);
}

.loading-step.complete {
  color: #1b5e20;
}

.loading-step.active {
  color: var(--text);
  font-weight: 600;
}

.loading-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #c8c8c2;
  margin-top: 6px;
}

.loading-step.complete .loading-dot,
.loading-step.active .loading-dot {
  background: var(--accent);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
}

.gov-button {
  background: var(--accent);
  color: #ffffff;
  border: none;
  padding: 12px 24px;
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.5;
  cursor: pointer;
  border-radius: 10px;
  box-shadow: 0 2px 0 var(--accent-dark);
}

.gov-button:hover {
  background: var(--accent-dark);
}

.gov-button:focus {
  outline: 3px solid var(--focus);
  outline-offset: 0;
  background: var(--accent-dark);
}

.gov-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.gov-button-secondary {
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

.gov-button-secondary:hover {
  background: #ecebe5;
}

.gov-button-secondary:focus {
  outline: 3px solid var(--focus);
  outline-offset: 0;
  background: #ecebe5;
}

.gov-button-submit {
  min-width: 200px;
}

.form-disabled {
  opacity: 0.6;
  pointer-events: none;
}


@media (max-width: 720px) {
  .form-shell {
    padding: 24px;
  }
}

@media (max-width: 640px) {
  .form-shell {
    padding: 20px;
  }

  .form-actions {
    flex-direction: column-reverse;
  }

  .gov-button,
  .gov-button-secondary,
  .gov-button-submit {
    width: 100%;
  }
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}
</style>
