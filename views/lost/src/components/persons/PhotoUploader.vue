<script setup lang="ts">
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'

const model = defineModel<File[]>({ default: () => [] })

const props = defineProps<{
  errorMessages?: string[]
  imageErrors?: Record<number, string[]> // Per-image errors by index
}>()

const { t } = useI18n()
const fileInput = ref<HTMLInputElement | null>(null)

const MAX_FILES = 3
const MAX_SIZE = 5 * 1024 * 1024 // 5MB
const ALLOWED_TYPES = ['image/jpeg', 'image/png', 'image/webp']

const previews = computed(() =>
  model.value.map((file) => URL.createObjectURL(file))
)

function openFilePicker() {
  fileInput.value?.click()
}

function handleFileChange(event: Event) {
  const input = event.target as HTMLInputElement
  if (!input.files) return

  const newFiles = Array.from(input.files).filter((file) => {
    if (!ALLOWED_TYPES.includes(file.type)) return false
    if (file.size > MAX_SIZE) return false
    return true
  })

  const combined = [...model.value, ...newFiles].slice(0, MAX_FILES)
  model.value = combined
  input.value = ''
}

function removeFile(index: number) {
  model.value = model.value.filter((_, i) => i !== index)
}
</script>

<template>
  <div>
    <label class="mb-2">{{ t('form.photos') }}</label>
    <input
      ref="fileInput"
      type="file"
      accept="image/jpeg,image/png,image/webp"
      multiple
      class="d-none"
      @change="handleFileChange"
    />
    <div v-if="previews.length > 0" class="photos-grid mb-4">
      <div v-for="(preview, index) in previews" :key="index" class="photo-item">
        <div class="photo-preview" :class="{ 'photo-error': imageErrors?.[index] }">
          <img :src="preview" :alt="`Photo ${index + 1}`" class="photo-image" />
          <button
            type="button"
            class="photo-remove"
            @click="removeFile(index)"
            :aria-label="`Remove photo ${index + 1}`"
          >
            ×
          </button>
        </div>
        <div v-if="imageErrors?.[index]" class="photo-errors">
          <ul>
            <li v-for="(error, errorIndex) in imageErrors[index]" :key="errorIndex" class="photo-error-text">
              {{ error }}
            </li>
          </ul>
        </div>
      </div>
    </div>
    <button
      v-if="model.length < MAX_FILES"
      type="button"
      class="upload-button"
      @click="openFilePicker"
    >
      📷 {{ t('form.photos') }} ({{ model.length }}/{{ MAX_FILES }})
    </button>
    <div v-if="errorMessages && errorMessages.length > 0" class="general-errors">
      <ul>
        <li v-for="(error, index) in errorMessages" :key="index" class="error-text">
          {{ error }}
        </li>
      </ul>
    </div>
  </div>
</template>

<style scoped>
.photos-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 16px;
}

.photo-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.photo-preview {
  position: relative;
  width: 100%;
  padding-bottom: 100%;
  background: #f3f2f1;
  border: 2px solid #0b0c0c;
}

.photo-preview.photo-error {
  border-color: #d4351c;
  border-width: 3px;
}

.photo-image {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.photo-remove {
  position: absolute;
  top: 4px;
  right: 4px;
  width: 28px;
  height: 28px;
  background: #d4351c;
  color: #ffffff;
  border: none;
  border-radius: 50%;
  font-size: 1.5rem;
  line-height: 1;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.photo-remove:hover {
  background: #b02a1c;
}

.photo-remove:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
}

.photo-errors {
  padding: 8px;
  background: #fff5f5;
  border: 2px solid #d4351c;
}

.photo-errors ul {
  margin: 0;
  padding-left: 20px;
}

.photo-error-text {
  font-size: 0.875rem;
  line-height: 1.5;
  color: #d4351c;
  font-weight: 600;
  margin: 0;
}

.upload-button {
  width: 100%;
  padding: 12px 16px;
  background: #ffffff;
  border: 2px solid #0b0c0c;
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.5;
  color: #0b0c0c;
  cursor: pointer;
}

.upload-button:hover {
  background: #f3f2f1;
}

.upload-button:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 0;
  background: #f3f2f1;
}

.general-errors {
  margin-top: 8px;
  padding: 12px;
  background: #fff5f5;
  border: 2px solid #d4351c;
}

.general-errors ul {
  margin: 0;
  padding-left: 20px;
}

.error-text {
  font-size: 1rem;
  line-height: 1.5;
  color: #d4351c;
  font-weight: 600;
  margin: 0;
}
</style>
