<template>
  <nav class="bg-white border-b border-gray-200 fixed top-0 left-0 right-0 z-50 h-16">
    <div class="flex items-center justify-between h-full px-4 md:px-6">
      <!-- Logo -->
      <div class="flex items-center gap-3">
        <button @click="$emit('toggle-sidebar')" class="p-2 rounded-lg hover:bg-gray-100 text-gray-500 md:hidden">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
        </button>
        <div class="flex items-center gap-2">
          <div class="w-8 h-8 bg-primary-600 rounded-lg flex items-center justify-center">
            <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
          </div>
          <span class="font-bold text-primary-700 text-lg hidden sm:block">TéléMéd</span>
        </div>
      </div>

      <!-- Right side -->
      <div class="flex items-center gap-3">
        <!-- Role badge -->
        <span class="hidden sm:inline-flex items-center px-3 py-1 rounded-full text-xs font-medium"
          :class="roleBadgeClass">
          {{ roleLabel }}
        </span>

        <!-- User menu -->
        <div class="relative" ref="menuRef">
          <button @click="menuOpen = !menuOpen"
            class="flex items-center gap-2 p-2 rounded-lg hover:bg-gray-100 transition-colors">
            <div class="w-8 h-8 rounded-full flex items-center justify-center text-white font-bold text-sm"
              :class="avatarBg">
              {{ initials }}
            </div>
            <div class="hidden md:block text-left">
              <p class="text-sm font-medium text-gray-800 leading-none">{{ user?.full_name }}</p>
              <p class="text-xs text-gray-500 mt-0.5">{{ user?.email }}</p>
            </div>
            <svg class="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
          </button>
          <div v-if="menuOpen" class="absolute right-0 mt-1 w-52 bg-white border border-gray-200 rounded-xl shadow-lg z-50 py-1">
            <div class="px-4 py-2 border-b border-gray-100">
              <p class="text-xs text-gray-500">Connecté en tant que</p>
              <p class="text-sm font-semibold text-gray-800">{{ roleLabel }}</p>
            </div>
            <button @click="goToDashboard" class="w-full text-left px-4 py-2 text-sm text-gray-700 hover:bg-gray-50 flex items-center gap-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/></svg>
              Mon tableau de bord
            </button>
            <button @click="handleLogout" class="w-full text-left px-4 py-2 text-sm text-red-600 hover:bg-red-50 flex items-center gap-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"/></svg>
              Déconnexion
            </button>
          </div>
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

defineEmits(['toggle-sidebar'])
const auth = useAuthStore()
const router = useRouter()
const menuOpen = ref(false)
const menuRef = ref(null)
const user = computed(() => auth.user)

const initials = computed(() => {
  const name = user.value?.full_name || ''
  return name.split(' ').map(n => n[0]).slice(0,2).join('').toUpperCase()
})

const roleBadgeClass = computed(() => ({
  'doctor': 'bg-blue-100 text-blue-800',
  'patient': 'bg-green-100 text-green-800',
  'admin': 'bg-purple-100 text-purple-800',
}[user.value?.role] || 'bg-gray-100 text-gray-800'))

const avatarBg = computed(() => ({
  'doctor': 'bg-blue-500',
  'patient': 'bg-green-500',
  'admin': 'bg-purple-500',
}[user.value?.role] || 'bg-gray-500'))

const roleLabel = computed(() => ({
  'doctor': '👨‍⚕️ Médecin',
  'patient': '🧑‍💼 Patient',
  'admin': '⚙️ Administrateur',
}[user.value?.role] || 'Utilisateur'))

function goToDashboard() {
  menuOpen.value = false
  const routes = { doctor: '/doctor', patient: '/patient', admin: '/admin' }
  router.push(routes[user.value?.role] || '/dashboard')
}

function handleLogout() {
  auth.logout()
  router.push('/login')
}

function handleClickOutside(e) {
  if (menuRef.value && !menuRef.value.contains(e.target)) menuOpen.value = false
}
onMounted(() => document.addEventListener('mousedown', handleClickOutside))
onUnmounted(() => document.removeEventListener('mousedown', handleClickOutside))
</script>
