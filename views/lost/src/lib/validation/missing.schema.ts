import { z } from 'zod'

export const missingPersonSchema = z
  .object({
    name: z.string().max(255).optional().nullable(),
    gender: z.enum(['male', 'female']),
    age_min: z.number().int().min(0).max(120).optional().nullable(),
    age_max: z.number().int().min(0).max(120).optional().nullable(),
    city: z.string().min(1).max(100),
    event_at: z.string().min(1),
    event_location: z.string().min(1).max(255),
    description: z.string().optional().nullable(),
    reporter_name: z.string().min(1).max(255),
    reporter_phone: z.string().min(5).max(50),
    reporter_email: z.string().email().optional().nullable().or(z.literal('')),
  })
  .refine(
    (data) => data.age_min !== null || data.age_max !== null,
    {
      message: 'At least one of age_min or age_max is required',
      path: ['age_min'],
    }
  )
  .refine(
    (data) => {
      if (data.age_min !== null && data.age_max !== null) {
        return (data.age_min ?? 0) <= (data.age_max ?? 120)
      }
      return true
    },
    {
      message: 'age_min must be less than or equal to age_max',
      path: ['age_max'],
    }
  )

export type MissingPersonFormData = z.infer<typeof missingPersonSchema>
