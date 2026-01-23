<script setup lang="ts">
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'

const { t, locale } = useI18n()
const dismissed = ref(false)
const isRtl = computed(() => locale.value === 'ar')
</script>

<template>
  <div v-if="!dismissed" class="beta-banner">
    <div class="beta-content" :class="{ 'rtl': isRtl }">
      <v-icon v-if="!isRtl" size="20" color="white" class="beta-icon">mdi-flask-outline</v-icon>
      <span class="beta-text">
        <strong>{{ t('beta.title') }}</strong> — {{ t('beta.message') }}
      </span>
      <v-icon v-if="isRtl" size="20" color="white" class="beta-icon">mdi-flask-outline</v-icon>
    </div>
    <v-btn
      icon
      variant="text"
      size="small"
      color="white"
      @click="dismissed = true"
      :aria-label="t('beta.dismiss')"
    >
      <v-icon size="18">mdi-close</v-icon>
    </v-btn>
  </div>
</template>

<style scoped>
.beta-banner {
  background: linear-gradient(135deg, #1d70b8 0%, #003078 100%);
  color: white;
  padding: 10px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  font-size: 14px;
  line-height: 1.4;
}

.beta-content {
  display: flex;
  align-items: center;
  gap: 10px;
  flex: 1;
}

.beta-icon {
  flex-shrink: 0;
}

.beta-text {
  flex: 1;
}

.beta-text strong {
  font-weight: 700;
}

/* RTL Support */
[dir="rtl"] .beta-banner {
  flex-direction: row-reverse;
}

[dir="rtl"] .beta-content {
  flex-direction: row-reverse;
  text-align: right;
}
</style>
