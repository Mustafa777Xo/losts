export type PersonType = 'missing' | 'found'
export type Gender = 'male' | 'female'
export type CurrentStatus = 'alive' | 'injured' | 'deceased' | 'unknown'

export interface ContactInfo {
  name: string
  phone: string
  email?: string | null
}

export interface PersonCreate {
  type: PersonType
  name?: string | null
  gender: Gender
  age_min?: number | null
  age_max?: number | null
  city: string
  event_at: string
  event_location: string
  current_status?: string | null
  description?: string | null
  contact: ContactInfo
}

export interface PersonSummary {
  id: string
  type: PersonType
  name: string | null
  gender: Gender
  city: string
  created_at: string
  image_count: number
  image_url: string | null
  image_url_thumb: string | null
}

export interface ImageResponse {
  id: string
  person_id: string
  original_filename: string | null
  created_at: string
  image_url: string | null
  image_url_thumb: string | null
  image_url_compressed: string | null
}

export interface MatchPersonSummary {
  id: string
  type: PersonType
  name: string | null
  gender: Gender
  city: string
}

export interface MatchResponse {
  id: string
  target_person: MatchPersonSummary
  similarity_score: number
  created_at: string
}

export interface PersonDetail {
  id: string
  type: PersonType
  name: string | null
  gender: Gender
  age_min: number | null
  age_max: number | null
  city: string
  event_at: string | null
  event_location: string | null
  current_status: string | null
  description: string | null
  reporter_name: string
  reporter_phone: string
  reporter_email: string | null
  created_at: string
  updated_at: string
  images: ImageResponse[]
  candidate_matches: MatchResponse[]
}

export interface ImageUploadResponse {
  id: string
  person_id: string
  image_url: string
  created_at: string
}

export interface ImageValidationError {
  index: number
  filename: string
  errors: string[]
}

export interface ValidationErrorDetail {
  error: string
  details: {
    person?: string[]
    images?: ImageValidationError[]
  }
}

export interface ApiError {
  detail: string | { error: string; files?: unknown[] } | ValidationErrorDetail
}
