<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-50">
    <div class="text-center">
      <div class="w-12 h-12 border-4 border-primary-200 border-t-primary-600 rounded-full animate-spin mx-auto"></div>
      <p class="mt-4 text-gray-500 text-sm">Redirection...</p>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

const auth = useAuthStore()
const router = useRouter()

onMounted(async () => {
  if (!auth.user) await auth.fetchMe()
  const routes = { doctor: '/doctor', patient: '/patient', admin: '/admin' }
  router.replace(routes[auth.user?.role] || '/login')
})
</script>
