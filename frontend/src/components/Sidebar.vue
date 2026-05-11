<template>
  <!-- Mobile overlay -->
  <div v-if="open" @click="$emit('close')" class="fixed inset-0 bg-black/40 z-30 md:hidden"></div>

  <!-- Sidebar -->
  <aside class="fixed top-16 left-0 h-[calc(100vh-4rem)] w-64 bg-white border-r border-gray-200 z-40 transform transition-transform duration-300"
    :class="open ? 'translate-x-0' : '-translate-x-full md:translate-x-0'">
    <div class="flex flex-col h-full overflow-y-auto py-4">
      <!-- Nav items -->
      <nav class="flex-1 px-3 space-y-1">
        <template v-for="item in navItems" :key="item.path">
          <router-link :to="item.path" @click="$emit('close')"
            class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-colors group"
            :class="isActive(item.path)
              ? 'bg-primary-50 text-primary-700 border border-primary-200'
              : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'">
            <span class="text-lg">{{ item.icon }}</span>
            <span>{{ item.label }}</span>
            <span v-if="item.badge" class="ml-auto bg-red-500 text-white text-xs rounded-full w-5 h-5 flex items-center justify-center">{{ item.badge }}</span>
          </router-link>
        </template>
      </nav>

      <!-- Footer -->
      <div class="px-3 pt-4 border-t border-gray-100">
        <div class="bg-primary-50 rounded-lg p-3 text-center">
          <p class="text-xs text-primary-600 font-medium">TéléMéd Platform</p>
          <p class="text-xs text-gray-400 mt-0.5">v1.0 — PFE 2024</p>
        </div>
      </div>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

defineProps({ open: Boolean })
defineEmits(['close'])

const route = useRoute()
const auth = useAuthStore()

const navItems = computed(() => {
  const role = auth.user?.role
  if (role === 'patient') return [
    { path: '/patient', icon: '🏠', label: 'Tableau de bord' },
    { path: '/patient#appointments', icon: '📅', label: 'Mes rendez-vous' },
    { path: '/patient#records', icon: '📋', label: 'Dossier médical' },
    { path: '/patient#prescriptions', icon: '💊', label: 'Ordonnances' },
    { path: '/patient#reminders', icon: '⏰', label: 'Rappels médicaments' },
  ]
  if (role === 'doctor') return [
    { path: '/doctor', icon: '🏠', label: 'Tableau de bord' },
    { path: '/doctor#appointments', icon: '📅', label: 'Consultations' },
    { path: '/doctor#patients', icon: '👥', label: 'Mes patients' },
    { path: '/doctor#records', icon: '📋', label: 'Dossiers médicaux' },
    { path: '/doctor#prescriptions', icon: '📝', label: 'Ordonnances' },
  ]
  if (role === 'admin') return [
    { path: '/admin', icon: '🏠', label: 'Tableau de bord' },
    { path: '/admin#users', icon: '👥', label: 'Utilisateurs' },
    { path: '/admin#appointments', icon: '📅', label: 'Rendez-vous' },
    { path: '/admin#stats', icon: '📊', label: 'Statistiques' },
  ]
  return [{ path: '/dashboard', icon: '🏠', label: 'Accueil' }]
})

function isActive(path) {
  return route.path === path.split('#')[0]
}
</script>
