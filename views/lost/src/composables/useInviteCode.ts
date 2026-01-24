import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { validateInviteCode, type InviteCodeStatus } from '@/lib/api/invite-codes.api'

const STORAGE_KEY_CODE = 'lost_invite_code'
const STORAGE_KEY_STATUS = 'lost_invite_code_status'

/**
 * Composable for managing invite code state and validation.
 */
export function useInviteCode() {
  const { t } = useI18n()
  const inviteCode = ref<string>('')
  const codeStatus = ref<InviteCodeStatus | null>(null)
  const isValidating = ref(false)
  const validationError = ref<string | null>(null)

  const isCodeValid = computed(() => {
    return codeStatus.value?.valid === true && reportsRemaining.value > 0
  })
  const reportsRemaining = computed(() => codeStatus.value?.reports_remaining ?? 0)
  const hasCode = computed(() => inviteCode.value.length === 10)

  const validateCode = async () => {
    if (!inviteCode.value || inviteCode.value.length !== 10) {
      validationError.value = t('inviteCode.invalid')
      codeStatus.value = null
      return false
    }

    isValidating.value = true
    validationError.value = null

    try {
      const status = await validateInviteCode(inviteCode.value)
      codeStatus.value = status

      if (!status.valid) {
        validationError.value = status.message || t('inviteCode.invalid')
        // Clear stored code if invalid, but keep the error visible
        clearCode(true)
        return false
      }

      if (status.reports_remaining <= 0) {
        validationError.value = t('inviteCode.exhaustedDetail')
        codeStatus.value = status
        // Store even if exhausted so we can show proper message
        localStorage.setItem(STORAGE_KEY_CODE, inviteCode.value)
        localStorage.setItem(STORAGE_KEY_STATUS, JSON.stringify(status))
        return false
      }

      // Store in localStorage for persistence
      localStorage.setItem(STORAGE_KEY_CODE, inviteCode.value)
      localStorage.setItem(STORAGE_KEY_STATUS, JSON.stringify(status))

      return true
    } catch (error: any) {
      // Handle specific error codes
      if (error?.status === 503) {
        validationError.value = t('inviteCode.serviceUnavailable')
      } else if (error?.status === 500) {
        validationError.value = t('error.serverError')
      } else {
        validationError.value = t('inviteCode.validationFailed')
      }
      codeStatus.value = null
      return false
    } finally {
      isValidating.value = false
    }
  }

  const loadStoredCode = () => {
    const stored = localStorage.getItem(STORAGE_KEY_CODE)
    const storedStatus = localStorage.getItem(STORAGE_KEY_STATUS)

    if (stored && storedStatus) {
      inviteCode.value = stored
      try {
        codeStatus.value = JSON.parse(storedStatus)
      } catch {
        clearCode()
      }
    }
  }

  const clearCode = (preserveError = false) => {
    inviteCode.value = ''
    codeStatus.value = null
    if (!preserveError) {
      validationError.value = null
    }
    localStorage.removeItem(STORAGE_KEY_CODE)
    localStorage.removeItem(STORAGE_KEY_STATUS)
  }

  const decrementQuota = () => {
    if (codeStatus.value && codeStatus.value.reports_remaining > 0) {
      codeStatus.value = {
        ...codeStatus.value,
        reports_remaining: codeStatus.value.reports_remaining - 1,
      }
      // Update localStorage
      localStorage.setItem(STORAGE_KEY_STATUS, JSON.stringify(codeStatus.value))
    }
  }

  const refreshCodeStatus = async (force = false) => {
    if (!inviteCode.value) return

    try {
      const status = await validateInviteCode(inviteCode.value)
      codeStatus.value = status
      localStorage.setItem(STORAGE_KEY_STATUS, JSON.stringify(status))
      
      // If quota is exhausted, clear the code
      if (status.reports_remaining === 0 && !status.valid) {
        if (force) {
          // Only clear on forced refresh (user action)
          clearCode()
        }
      }
    } catch (error: any) {
      // Handle rate limiting - silently fail for auto-refresh, show error for manual
      if (error?.status === 429 && force) {
        validationError.value = t('inviteCode.rateLimitExceeded')
      }
      // Otherwise silently fail, keep existing status
    }
  }

  const getCodeForRequest = (): string | null => {
    return isCodeValid.value ? inviteCode.value : null
  }

  return {
    inviteCode,
    codeStatus,
    isValidating,
    validationError,
    isCodeValid,
    reportsRemaining,
    hasCode,
    validateCode,
    loadStoredCode,
    clearCode,
    decrementQuota,
    refreshCodeStatus,
    getCodeForRequest,
  }
}
