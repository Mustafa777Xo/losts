<script setup lang="ts">
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import type { ImageResponse } from '@/types/api'
import { getImageUrl } from '@/lib/api/http'
import ImageCarousel from './ImageCarousel.vue'

const props = defineProps<{
  images: ImageResponse[]
}>()

const { t } = useI18n()

// Use compressed images for gallery display, fallback to full
const galleryImages = computed(() =>
  props.images.map((img, index) => ({
    index,
    url: getImageUrl(img.image_url_compressed) || getImageUrl(img.image_url),
  })).filter((item) => item.url) as { index: number; url: string }[]
)

const showCarousel = ref(false)
const carouselStartIndex = ref(0)

const openCarousel = (index: number) => {
  carouselStartIndex.value = index
  showCarousel.value = true
}

const closeCarousel = () => {
  showCarousel.value = false
}
</script>

<template>
  <div v-if="galleryImages.length > 0" class="gallery-grid">
    <button
      v-for="item in galleryImages"
      :key="item.index"
      class="gallery-item"
      @click="openCarousel(item.index)"
      :aria-label="`View image ${item.index + 1} full size`"
    >
      <img
        :src="item.url"
        :alt="`Image ${item.index + 1}`"
        class="gallery-image"
        loading="lazy"
      />
      <div class="gallery-overlay">
        <v-icon size="24" color="white">mdi-magnify-plus</v-icon>
      </div>
    </button>
  </div>
  <div v-else class="no-images">
    <p>{{ t('detail.noImages') }}</p>
  </div>

  <!-- Full-size carousel modal -->
  <ImageCarousel
    v-if="showCarousel"
    :images="images"
    :initial-index="carouselStartIndex"
    @close="closeCarousel"
  />
</template>

<style scoped>
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 16px;
}

.gallery-item {
  position: relative;
  width: 100%;
  padding-bottom: 100%;
  background: #f6f5f1;
  border: 1px solid #d9d8d2;
  border-radius: 14px;
  cursor: pointer;
  overflow: hidden;
}

.gallery-item:hover .gallery-overlay {
  opacity: 1;
}

.gallery-item:focus {
  outline: 3px solid #ffdd00;
  outline-offset: 2px;
}

.gallery-image {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.2s ease;
}

.gallery-item:hover .gallery-image {
  transform: scale(1.05);
}

.gallery-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.2s ease;
  border-radius: 14px;
}

.no-images {
  padding: 32px 24px;
  background: #f9f8f4;
  border: 1px dashed #c8c7c0;
  border-radius: 12px;
  text-align: center;
}

.no-images p {
  margin: 0;
  font-size: 1rem;
  line-height: 1.5;
  color: #505050;
}
</style>
