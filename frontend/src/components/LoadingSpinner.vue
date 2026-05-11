<template>
  <div class="flex items-center justify-center" :class="fullscreen ? 'min-h-screen' : 'py-12'">
    <div class="text-center">
      <div class="inline-block w-12 h-12 border-4 border-primary-200 border-t-primary-600 rounded-full animate-spin"></div>
      <p v-if="text" class="mt-3 text-sm text-gray-500">{{ text }}</p>
    </div>
  </div>
</template>

<script setup>
defineProps({ fullscreen: { type: Boolean, default: false }, text: { type: String, default: '' } })
</script>
