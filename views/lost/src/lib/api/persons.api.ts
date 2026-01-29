import type {
  PersonCreate,
  PersonDetail,
  PersonSummary,
  PersonType,
  ImageUploadResponse,
} from '@/types/api'
import { apiPost, apiFetch, apiPostFormData } from './http'

/**
 * NEW: Atomically create a person with images in a single request.
 * This ensures no stray person records if image validation fails.
 * Optionally accepts an invite code for authorization.
 */
export async function createPersonWithImages(
  data: PersonCreate,
  images: File[],
  inviteCode?: string
): Promise<PersonDetail> {
  const formData = new FormData()
  
  // Add person data as JSON string
  formData.append('person_data', JSON.stringify(data))
  
  // Add all images
  images.forEach((file) => {
    formData.append('images', file)
  })
  
  // Include invite code in headers
  const headers = inviteCode ? { 'X-Invite-Code': inviteCode } : undefined
  return apiPostFormData<PersonDetail>('/persons/create-with-images', formData, headers)
}

/**
 * LEGACY: Create a person without images (two-step process).
 * Use createPersonWithImages instead to avoid stray records.
 */
export async function createPerson(data: PersonCreate): Promise<PersonDetail> {
  return apiPost<PersonDetail>('/persons/', data)
}

/**
 * LEGACY: Upload images for an existing person.
 * Use createPersonWithImages instead for new reports.
 */
export async function uploadPersonImagesBatch(
  personId: string,
  files: File[]
): Promise<ImageUploadResponse[]> {
  const formData = new FormData()
  files.forEach((file) => {
    formData.append('files', file)
  })
  return apiPostFormData<ImageUploadResponse[]>(
    `/persons/${personId}/images/batch`,
    formData
  )
}

export async function listPersons(
  type?: PersonType,
  skip = 0,
  limit = 50
): Promise<PersonSummary[]> {
  const params = new URLSearchParams()
  if (type) params.append('type', type)
  params.append('skip', String(skip))
  params.append('limit', String(limit))
  return apiFetch<PersonSummary[]>(`/persons/?${params.toString()}`)
}

export async function getPerson(id: string): Promise<PersonDetail> {
  return apiFetch<PersonDetail>(`/persons/${id}`)
}
