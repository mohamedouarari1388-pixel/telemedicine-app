<template>
  <div class="min-h-screen bg-gray-900 flex flex-col">
    <!-- Header bar -->
    <div class="bg-gray-800 border-b border-gray-700 px-4 py-3 flex items-center justify-between flex-shrink-0">
      <div class="flex items-center gap-3">
        <router-link to="/dashboard" class="text-gray-400 hover:text-white transition-colors">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"/></svg>
        </router-link>
        <div class="w-8 h-8 bg-primary-600 rounded-lg flex items-center justify-center">
          <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
        </div>
        <div>
          <p class="text-white font-semibold text-sm">TéléMéd — Téléconsultation</p>
          <p class="text-gray-400 text-xs">RDV #{{ appointmentId }}</p>
        </div>
      </div>
      <div class="flex items-center gap-3">
        <div v-if="elapsed" class="flex items-center gap-2 text-green-400 text-sm">
          <span class="w-2 h-2 bg-green-400 rounded-full animate-pulse"></span>
          {{ elapsed }}
        </div>
        <span class="text-gray-400 text-xs hidden sm:block">{{ auth.user?.full_name }}</span>
      </div>
    </div>

    <!-- Loading state -->
    <div v-if="loading" class="flex-1 flex items-center justify-center">
      <div class="text-center text-white">
        <div class="w-12 h-12 border-4 border-primary-400 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
        <p>Préparation de la salle de consultation...</p>
      </div>
    </div>

    <!-- Error state -->
    <div v-else-if="error" class="flex-1 flex items-center justify-center">
      <div class="text-center text-white max-w-md px-4">
        <div class="text-5xl mb-4">⚠️</div>
        <h2 class="text-xl font-bold mb-2">Impossible de rejoindre la consultation</h2>
        <p class="text-gray-400 mb-6">{{ error }}</p>
        <router-link to="/dashboard" class="btn-primary">Retour au tableau de bord</router-link>
      </div>
    </div>

    <!-- Main content -->
    <div v-else class="flex-1 flex flex-col md:flex-row gap-0 overflow-hidden">
      <!-- Video area -->
      <div class="flex-1 p-4">
        <VideoRoom v-if="roomConfig" :room-id="roomConfig.room_id" :domain="roomConfig.domain" />
      </div>

      <!-- Info panel -->
      <div class="w-full md:w-72 bg-gray-800 border-l border-gray-700 flex flex-col overflow-y-auto">
        <!-- Appointment info -->
        <div class="p-4 border-b border-gray-700">
          <h3 class="text-white font-semibold text-sm mb-3">📋 Informations du rendez-vous</h3>
          <div v-if="appointment" class="space-y-2 text-xs text-gray-400">
            <div class="flex justify-between">
              <span>Patient</span>
              <span class="text-white">{{ appointment.patient_name }}</span>
            </div>
            <div class="flex justify-between">
              <span>Médecin</span>
              <span class="text-white">Dr. {{ appointment.doctor_name }}</span>
            </div>
            <div class="flex justify-between">
              <span>Date</span>
              <span class="text-white">{{ formatDate(appointment.scheduled_at) }}</span>
            </div>
            <div class="flex justify-between">
              <span>Durée prévue</span>
              <span class="text-white">{{ appointment.duration_minutes }} min</span>
            </div>
            <div v-if="appointment.reason">
              <span class="block mb-1">Motif :</span>
              <p class="text-gray-300 bg-gray-700 rounded p-2">{{ appointment.reason }}</p>
            </div>
          </div>
        </div>

        <!-- Direct Jitsi link -->
        <div v-if="roomConfig" class="p-4 border-b border-gray-700">
          <h3 class="text-white font-semibold text-sm mb-3">🔗 Lien de consultation</h3>
          <a :href="`https://${roomConfig.domain}/${roomConfig.room_id}`" target="_blank"
            class="w-full flex items-center justify-center gap-2 bg-primary-600 hover:bg-primary-700 text-white text-sm py-2 px-4 rounded-lg transition-colors">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
            Ouvrir Jitsi Meet
          </a>
          <p class="text-gray-500 text-xs mt-2 text-center">S'ouvre dans un nouvel onglet</p>
        </div>

        <!-- Tips -->
        <div class="p-4">
          <h3 class="text-white font-semibold text-sm mb-3">💡 Conseils</h3>
          <ul class="space-y-2 text-xs text-gray-400">
            <li class="flex items-start gap-2"><span class="text-green-400 mt-0.5">✓</span> Vérifiez votre caméra et microphone avant de démarrer</li>
            <li class="flex items-start gap-2"><span class="text-green-400 mt-0.5">✓</span> Utilisez une connexion Wi-Fi stable pour une meilleure qualité</li>
            <li class="flex items-start gap-2"><span class="text-green-400 mt-0.5">✓</span> Soyez dans un endroit calme et bien éclairé</li>
            <li class="flex items-start gap-2"><span class="text-yellow-400 mt-0.5">⚠</span> En cas de problème vidéo, le mode audio s'active automatiquement</li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'
import api from '../services/api'
import VideoRoom from '../components/VideoRoom.vue'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

const appointmentId = computed(() => route.params.appointmentId)
const loading = ref(true)
const error = ref('')
const roomConfig = ref(null)
const appointment = ref(null)
const startTime = ref(null)
const elapsed = ref('')
let timer = null

function formatDate(d) {
  if (!d) return '—'
  return new Date(d).toLocaleDateString('fr-MA', { day: '2-digit', month: 'long', hour: '2-digit', minute: '2-digit' })
}

function startTimer() {
  startTime.value = Date.now()
  timer = setInterval(() => {
    const s = Math.floor((Date.now() - startTime.value) / 1000)
    const m = Math.floor(s / 60)
    const sec = s % 60
    elapsed.value = `${String(m).padStart(2,'0')}:${String(sec).padStart(2,'0')}`
  }, 1000)
}

onMounted(async () => {
  try {
    const [configRes, apptRes] = await Promise.all([
      api.get(`/video/room/${appointmentId.value}`),
      api.get(`/appointments/`),
    ])
    roomConfig.value = configRes.data
    appointment.value = apptRes.data.find(a => a.id == appointmentId.value)
    startTimer()
  } catch (e) {
    error.value = e.response?.data?.detail || 'Erreur lors de la connexion à la salle'
  } finally { loading.value = false }
})

onUnmounted(() => { if (timer) clearInterval(timer) })
</script>
