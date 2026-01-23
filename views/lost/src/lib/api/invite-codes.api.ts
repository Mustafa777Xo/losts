import { apiPost, apiFetch } from './http'

export interface InviteCodeValidate {
  code: string
}

export interface InviteCodeStatus {
  valid: boolean
  message: string
  reports_remaining: number
}

export interface InviteCodeStats {
  code: string
  assigned_to: string
  reports_used: number
  max_reports: number
  reports_remaining: number
  is_active: boolean
  created_at: string
  first_used_at: string | null
  last_used_at: string | null
  total_usages: number
}

/**
 * Validate an invite code and check remaining quota.
 */
export async function validateInviteCode(code: string): Promise<InviteCodeStatus> {
  return apiPost<InviteCodeStatus>('/invite-codes/validate', { code })
}

/**
 * Get usage statistics for an invite code.
 */
export async function getInviteCodeStats(code: string): Promise<InviteCodeStats> {
  return apiFetch<InviteCodeStats>(`/invite-codes/${code}/stats`)
}
