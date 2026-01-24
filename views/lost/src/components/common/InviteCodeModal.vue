<script setup lang="ts">
import { ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { useInviteCode } from '@/composables/useInviteCode'

const props = defineProps<{
  modelValue: boolean
}>()

const emit = defineEmits<{
  'update:modelValue': [value: boolean]
  'code-validated': []
}>()

const { t } = useI18n()
const contactEmail = 'mustafa777bdo@gmail.com'
const {
  inviteCode,
  isValidating,
  validationError,
  isCodeValid,
  reportsRemaining,
  validateCode,
} = useInviteCode()

const localCode = ref('')

watch(() => props.modelValue, (isOpen) => {
  if (isOpen) {
    localCode.value = inviteCode.value
    validationError.value = null
  }
})

const handleValidate = async () => {
  console.log('handleValidate called, localCode:', localCode.value)
  
  // Trim and validate
  const trimmedCode = localCode.value.trim()
  console.log('trimmedCode:', trimmedCode, 'length:', trimmedCode.length)
  
  if (!trimmedCode || trimmedCode.length !== 10) {
    console.log('Validation failed: invalid length')
    validationError.value = t('inviteCode.invalid')
    return
  }
  
  inviteCode.value = trimmedCode.toUpperCase()
  console.log('Calling validateCode with:', inviteCode.value)
  
  const success = await validateCode()
  console.log('validateCode result:', success)
  
  if (success) {
    console.log('Validation successful, emitting events')
    emit('code-validated')
    // Small delay to show success message before closing
    setTimeout(() => {
      emit('update:modelValue', false)
    }, 800)
  } else {
    console.log('Validation failed, error should be shown')
  }
}

const handleClose = () => {
  emit('update:modelValue', false)
}
</script>

<template>
  <v-dialog 
    :model-value="modelValue" 
    max-width="500" 
    persistent
    :attach="false"
    content-class="elevation-12"
    :scrim-props="{ opacity: 0.6, color: 'black' }"
  >
    <v-card elevation="12" class="invite-modal-card">
      <v-card-title class="modal-title">
        {{ t('inviteCode.title') }}
      </v-card-title>

      <v-card-text class="modal-content">
        <p class="modal-description">
          {{ t('inviteCode.description', { email: contactEmail }) }}
        </p>

        <v-text-field
          v-model="localCode"
          :label="t('inviteCode.label')"
          :placeholder="t('inviteCode.placeholder')"
          :error-messages="validationError ? [validationError] : []"
          :disabled="isValidating"
          maxlength="10"
          variant="outlined"
          class="code-input"
          @keyup.enter="handleValidate"
        />

        <div v-if="validationError" class="error-message">
          <v-icon color="error" size="20">mdi-alert-circle</v-icon>
          <span>{{ validationError }}</span>
        </div>

        <div v-if="isCodeValid" class="success-message">
          <v-icon color="success" size="20">mdi-check-circle</v-icon>
          <span>{{ t('inviteCode.valid', { remaining: reportsRemaining }) }}</span>
        </div>
      </v-card-text>

      <v-card-actions class="modal-actions">
        <v-btn
          variant="text"
          @click="handleClose"
          :disabled="isValidating"
        >
          {{ t('common.cancel') }}
        </v-btn>
        <v-btn
          color="primary"
          variant="flat"
          :loading="isValidating"
          :disabled="!localCode || localCode.trim().length !== 10"
          @click="handleValidate"
        >
          {{ t('inviteCode.validate') }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<style scoped>
.modal-title {
  font-size: 1.5rem;
  font-weight: 700;
  padding: 20px 24px 16px;
  color: #0b0c0c;
}

.modal-content {
  padding: 0 24px 20px;
}

.modal-description {
  font-size: 1rem;
  line-height: 1.5;
  color: #505050;
  margin-bottom: 20px;
}

.code-input {
  font-family: monospace;
  font-size: 1.1rem;
  text-transform: uppercase;
}

.error-message {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px;
  background: #ffebee;
  border: 1px solid #d32f2f;
  border-radius: 4px;
  color: #c62828;
  font-size: 0.875rem;
  margin-top: 12px;
}

.success-message {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px;
  background: #e8f5e9;
  border: 1px solid #4caf50;
  border-radius: 4px;
  color: #2e7d32;
  font-size: 0.875rem;
  margin-top: 12px;
}

.modal-actions {
  padding: 16px 24px;
  border-top: 1px solid #e5e5e5;
}

.invite-modal-card {
  background-color: #ffffff !important;
  background: #ffffff !important;
}
</style>
