<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import type { ImageResponse } from '@/types/api'
import { getImageUrl } from '@/lib/api/http'

const props = defineProps<{
  images: ImageResponse[]
  initialIndex?: number
}>()

const emit = defineEmits<{
  close: []
}>()

const currentIndex = ref(props.initialIndex ?? 0)
const isLoading = ref(true)

const currentImage = computed(() => props.images[currentIndex.value])
const fullImageUrl = computed(() => getImageUrl(currentImage.value?.image_url ?? null))
const totalImages = computed(() => props.images.length)
const hasMultiple = computed(() => totalImages.value > 1)

const goNext = () => {
  if (currentIndex.value < totalImages.value - 1) {
    currentIndex.value++
    isLoading.value = true
  }
}

const goPrev = () => {
  if (currentIndex.value > 0) {
    currentIndex.value--
    isLoading.value = true
  }
}

const onImageLoad = () => {
  isLoading.value = false
}

const handleKeydown = (e: KeyboardEvent) => {
  if (e.key === 'Escape') {
    emit('close')
  } else if (e.key === 'ArrowRight') {
    goNext()
  } else if (e.key === 'ArrowLeft') {
    goPrev()
  }
}

const handleBackdropClick = (e: MouseEvent) => {
  if ((e.target as HTMLElement).classList.contains('carousel-backdrop')) {
    emit('close')
  }
}

onMounted(() => {
  document.addEventListener('keydown', handleKeydown)
  document.body.style.overflow = 'hidden'
})

onUnmounted(() => {
  document.removeEventListener('keydown', handleKeydown)
  document.body.style.overflow = ''
})
</script>

<template>
  <Teleport to="body">
    <div class="carousel-backdrop" @click="handleBackdropClick">
      <div class="carousel-container">
        <!-- Close button -->
        <button class="carousel-close" @click="emit('close')" aria-label="Close">
          <v-icon size="32">mdi-close</v-icon>
        </button>

        <!-- Navigation: Previous -->
        <button
          v-if="hasMultiple"
          class="carousel-nav carousel-nav-prev"
          :disabled="currentIndex === 0"
          @click="goPrev"
          aria-label="Previous image"
        >
          <v-icon size="40">mdi-chevron-left</v-icon>
        </button>

        <!-- Image container -->
        <div class="carousel-image-container">
          <div v-if="isLoading" class="carousel-loading">
            <v-progress-circular indeterminate color="white" size="48" />
          </div>
          <img
            v-if="fullImageUrl"
            :src="fullImageUrl"
            :alt="`Image ${currentIndex + 1} of ${totalImages}`"
            class="carousel-image"
            @load="onImageLoad"
          />
        </div>

        <!-- Navigation: Next -->
        <button
          v-if="hasMultiple"
          class="carousel-nav carousel-nav-next"
          :disabled="currentIndex === totalImages - 1"
          @click="goNext"
          aria-label="Next image"
        >
          <v-icon size="40">mdi-chevron-right</v-icon>
        </button>

        <!-- Counter -->
        <div v-if="hasMultiple" class="carousel-counter">
          {{ currentIndex + 1 }} / {{ totalImages }}
        </div>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.carousel-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.9);
  z-index: 9999;
  display: flex;
  align-items: center;
  justify-content: center;
}

.carousel-container {
  position: relative;
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.carousel-close {
  position: absolute;
  top: 16px;
  right: 16px;
  background: transparent;
  border: none;
  color: #ffffff;
  cursor: pointer;
  padding: 8px;
  z-index: 10;
}

.carousel-close:hover {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
}

.carousel-close:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 2px;
}

.carousel-nav {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background: rgba(0, 0, 0, 0.5);
  border: none;
  color: #ffffff;
  cursor: pointer;
  padding: 16px 8px;
  z-index: 10;
}

.carousel-nav:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}

.carousel-nav:not(:disabled):hover {
  background: rgba(0, 0, 0, 0.7);
}

.carousel-nav:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 2px;
}

.carousel-nav-prev {
  left: 16px;
}

.carousel-nav-next {
  right: 16px;
}

.carousel-image-container {
  max-width: 90vw;
  max-height: 90vh;
  display: flex;
  align-items: center;
  justify-content: center;
}

.carousel-loading {
  position: absolute;
}

.carousel-image {
  max-width: 100%;
  max-height: 90vh;
  object-fit: contain;
}

.carousel-counter {
  position: absolute;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%);
  color: #ffffff;
  font-size: 1rem;
  background: rgba(0, 0, 0, 0.5);
  padding: 8px 16px;
  border-radius: 4px;
}
</style>
