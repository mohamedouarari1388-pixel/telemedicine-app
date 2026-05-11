<template>
  <div class="min-h-screen bg-gray-50">
    <Navbar @toggle-sidebar="sidebarOpen = !sidebarOpen" />
    <Sidebar :open="sidebarOpen" @close="sidebarOpen = false" />

    <main class="md:ml-64 pt-16 p-4 md:p-6">
      <div class="mb-6">
        <h1 class="text-2xl font-bold text-gray-900">⚙️ Administration TéléMéd</h1>
        <p class="text-gray-500 text-sm mt-1">Supervision et gestion de la plateforme</p>
      </div>

      <!-- Stats KPI -->
      <div v-if="store.stats" class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4 mb-6">
        <div class="card text-center border-t-4 border-blue-500">
          <p class="text-3xl font-bold text-blue-600">{{ store.stats.total_patients }}</p>
          <p class="text-xs text-gray-500 mt-1">Patients</p>
        </div>
        <div class="card text-center border-t-4 border-green-500">
          <p class="text-3xl font-bold text-green-600">{{ store.stats.total_doctors }}</p>
          <p class="text-xs text-gray-500 mt-1">Médecins</p>
        </div>
        <div class="card text-center border-t-4 border-purple-500">
          <p class="text-3xl font-bold text-purple-600">{{ store.stats.total_appointments }}</p>
          <p class="text-xs text-gray-500 mt-1">Total RDV</p>
        </div>
        <div class="card text-center border-t-4 border-yellow-500">
          <p class="text-3xl font-bold text-yellow-600">{{ store.stats.pending_appointments }}</p>
          <p class="text-xs text-gray-500 mt-1">En attente</p>
        </div>
        <div class="card text-center border-t-4 border-cyan-500">
          <p class="text-3xl font-bold text-cyan-600">{{ store.stats.confirmed_appointments }}</p>
          <p class="text-xs text-gray-500 mt-1">Confirmés</p>
        </div>
        <div class="card text-center border-t-4 border-emerald-500">
          <p class="text-3xl font-bold text-emerald-600">{{ store.stats.completed_appointments }}</p>
          <p class="text-xs text-gray-500 mt-1">Terminés</p>
        </div>
      </div>

      <!-- Occupation chart simplified -->
      <div class="card mb-6">
        <h3 class="font-semibold text-gray-800 mb-4">📊 Répartition des rendez-vous</h3>
        <div class="flex items-end gap-3 h-24">
          <div v-for="bar in appointmentBars" :key="bar.label" class="flex-1 flex flex-col items-center gap-1">
            <span class="text-xs font-bold" :style="{color: bar.color}">{{ bar.count }}</span>
            <div class="w-full rounded-t-md transition-all duration-500" :style="{height: bar.height + 'px', background: bar.color}"></div>
            <span class="text-xs text-gray-500">{{ bar.label }}</span>
          </div>
        </div>
      </div>

      <!-- Tabs -->
      <div class="flex gap-1 bg-gray-100 rounded-xl p-1 mb-6">
        <button v-for="tab in tabs" :key="tab.id" @click="activeTab = tab.id"
          class="flex-1 py-2 rounded-lg text-sm font-medium transition-colors"
          :class="activeTab === tab.id ? 'bg-white text-primary-700 shadow-sm' : 'text-gray-500 hover:text-gray-700'">
          {{ tab.icon }} {{ tab.label }}
        </button>
      </div>

      <!-- Users table -->
      <div v-if="activeTab === 'users'">
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-lg font-semibold text-gray-800">Gestion des utilisateurs</h2>
          <div class="flex gap-2">
            <select v-model="filterRole" class="input text-sm py-1.5 w-40">
              <option value="">Tous les rôles</option>
              <option value="patient">Patients</option>
              <option value="doctor">Médecins</option>
              <option value="admin">Admins</option>
            </select>
          </div>
        </div>
        <div class="card overflow-x-auto p-0">
          <table class="w-full text-sm">
            <thead class="bg-gray-50 border-b border-gray-200">
              <tr>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Utilisateur</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Rôle</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Spécialité</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Statut</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Inscrit le</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Actions</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-gray-100">
              <tr v-for="u in filteredUsers" :key="u.id" class="hover:bg-gray-50">
                <td class="px-4 py-3">
                  <div class="flex items-center gap-3">
                    <div class="w-8 h-8 rounded-full flex items-center justify-center text-white text-xs font-bold"
                      :class="roleAvatarBg(u.role)">
                      {{ u.full_name.charAt(0) }}
                    </div>
                    <div>
                      <p class="font-medium text-gray-800">{{ u.full_name }}</p>
                      <p class="text-xs text-gray-400">{{ u.email }}</p>
                    </div>
                  </div>
                </td>
                <td class="px-4 py-3">
                  <span class="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium" :class="roleBadge(u.role)">
                    {{ roleLabel(u.role) }}
                  </span>
                </td>
                <td class="px-4 py-3 text-gray-500">{{ u.speciality || '—' }}</td>
                <td class="px-4 py-3">
                  <span class="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium"
                    :class="u.is_active ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'">
                    {{ u.is_active ? '✓ Actif' : '✗ Inactif' }}
                  </span>
                </td>
                <td class="px-4 py-3 text-gray-400 text-xs">{{ formatDate(u.created_at) }}</td>
                <td class="px-4 py-3">
                  <button @click="toggleUser(u.id)"
                    class="text-xs px-3 py-1 rounded-lg border font-medium transition-colors"
                    :class="u.is_active ? 'border-red-200 text-red-600 hover:bg-red-50' : 'border-green-200 text-green-600 hover:bg-green-50'">
                    {{ u.is_active ? 'Désactiver' : 'Activer' }}
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Appointments admin view -->
      <div v-if="activeTab === 'appointments'">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">Tous les rendez-vous</h2>
        <div class="card overflow-x-auto p-0">
          <table class="w-full text-sm">
            <thead class="bg-gray-50 border-b border-gray-200">
              <tr>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">ID</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Patient</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Médecin</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Date</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Type</th>
                <th class="text-left px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Statut</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-gray-100">
              <tr v-for="a in store.appointments" :key="a.id" class="hover:bg-gray-50">
                <td class="px-4 py-3 font-mono text-xs text-gray-400">#{{ a.id }}</td>
                <td class="px-4 py-3 font-medium text-gray-800">{{ a.patient_name }}</td>
                <td class="px-4 py-3 text-gray-600">{{ a.doctor_name }}</td>
                <td class="px-4 py-3 text-gray-500 text-xs">{{ formatDate(a.scheduled_at) }}</td>
                <td class="px-4 py-3">
                  <span class="text-xs">{{ a.appointment_type === 'video' ? '🎥 Vidéo' : '💬 Chat' }}</span>
                </td>
                <td class="px-4 py-3">
                  <span :class="'badge-' + a.status">{{ statusLabel(a.status) }}</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Stats tab -->
      <div v-if="activeTab === 'stats'" class="space-y-4">
        <h2 class="text-lg font-semibold text-gray-800">Indicateurs de performance</h2>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="card">
            <h3 class="font-semibold text-gray-700 mb-3">Taux de complétion</h3>
            <div v-if="store.stats" class="space-y-3">
              <div>
                <div class="flex justify-between text-sm mb-1">
                  <span class="text-gray-600">Consultations terminées</span>
                  <span class="font-medium">{{ completionRate }}%</span>
                </div>
                <div class="h-2 bg-gray-200 rounded-full">
                  <div class="h-2 bg-green-500 rounded-full transition-all" :style="{width: completionRate + '%'}"></div>
                </div>
              </div>
              <div>
                <div class="flex justify-between text-sm mb-1">
                  <span class="text-gray-600">Taux d'annulation</span>
                  <span class="font-medium text-red-600">{{ cancellationRate }}%</span>
                </div>
                <div class="h-2 bg-gray-200 rounded-full">
                  <div class="h-2 bg-red-400 rounded-full transition-all" :style="{width: cancellationRate + '%'}"></div>
                </div>
              </div>
            </div>
          </div>
          <div class="card">
            <h3 class="font-semibold text-gray-700 mb-3">Répartition utilisateurs</h3>
            <div v-if="store.stats" class="space-y-2">
              <div class="flex items-center gap-3">
                <div class="w-3 h-3 rounded-full bg-blue-500"></div>
                <span class="text-sm text-gray-600 flex-1">Patients</span>
                <span class="font-bold text-blue-600">{{ store.stats.total_patients }}</span>
              </div>
              <div class="flex items-center gap-3">
                <div class="w-3 h-3 rounded-full bg-green-500"></div>
                <span class="text-sm text-gray-600 flex-1">Médecins</span>
                <span class="font-bold text-green-600">{{ store.stats.total_doctors }}</span>
              </div>
              <div class="flex items-center gap-3">
                <div class="w-3 h-3 rounded-full bg-purple-500"></div>
                <span class="text-sm text-gray-600 flex-1">Total utilisateurs</span>
                <span class="font-bold text-purple-600">{{ (store.stats.total_patients || 0) + (store.stats.total_doctors || 0) }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Info security box -->
        <div class="card border-l-4 border-primary-500 bg-primary-50">
          <h3 class="font-semibold text-primary-800 mb-2">🔒 Conformité & Sécurité</h3>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-sm">
            <div class="flex items-center gap-2 text-green-700">
              <span>✅</span> Chiffrement TLS actif
            </div>
            <div class="flex items-center gap-2 text-green-700">
              <span>✅</span> JWT authentification
            </div>
            <div class="flex items-center gap-2 text-green-700">
              <span>✅</span> RBAC configuré
            </div>
            <div class="flex items-center gap-2 text-green-700">
              <span>✅</span> Audit trail activé
            </div>
            <div class="flex items-center gap-2 text-green-700">
              <span>✅</span> Données chiffrées en base
            </div>
            <div class="flex items-center gap-2 text-green-700">
              <span>✅</span> PDF ordonnances signés
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '../stores/authStore'
import { useUserStore } from '../stores/userStore'
import api from '../services/api'
import Navbar from '../components/Navbar.vue'
import Sidebar from '../components/Sidebar.vue'

const auth = useAuthStore()
const store = useUserStore()
const sidebarOpen = ref(false)
const activeTab = ref('users')
const filterRole = ref('')

const tabs = [
  { id: 'users', icon: '👥', label: 'Utilisateurs' },
  { id: 'appointments', icon: '📅', label: 'Rendez-vous' },
  { id: 'stats', icon: '📊', label: 'Statistiques' },
]

const filteredUsers = computed(() => {
  if (!filterRole.value) return store.users
  return store.users.filter(u => u.role === filterRole.value)
})

const appointmentBars = computed(() => {
  if (!store.stats) return []
  const max = Math.max(store.stats.pending_appointments, store.stats.confirmed_appointments, store.stats.completed_appointments, 1)
  const scale = 80 / max
  return [
    { label: 'En attente', count: store.stats.pending_appointments, height: Math.max(4, store.stats.pending_appointments * scale), color: '#F59E0B' },
    { label: 'Confirmés', count: store.stats.confirmed_appointments, height: Math.max(4, store.stats.confirmed_appointments * scale), color: '#3B82F6' },
    { label: 'Terminés', count: store.stats.completed_appointments, height: Math.max(4, store.stats.completed_appointments * scale), color: '#10B981' },
  ]
})

const completionRate = computed(() => {
  if (!store.stats?.total_appointments) return 0
  return Math.round((store.stats.completed_appointments / store.stats.total_appointments) * 100)
})
const cancellationRate = computed(() => {
  if (!store.stats?.total_appointments) return 0
  const cancelled = store.stats.total_appointments - store.stats.pending_appointments - store.stats.confirmed_appointments - store.stats.completed_appointments
  return Math.max(0, Math.round((cancelled / store.stats.total_appointments) * 100))
})

function formatDate(d) {
  if (!d) return '—'
  return new Date(d).toLocaleDateString('fr-MA', { day: '2-digit', month: '2-digit', year: 'numeric' })
}
function statusLabel(s) {
  return { pending: 'En attente', confirmed: 'Confirmé', completed: 'Terminé', cancelled: 'Annulé' }[s] || s
}
function roleLabel(r) { return { patient: 'Patient', doctor: 'Médecin', admin: 'Admin' }[r] || r }
function roleBadge(r) { return { patient: 'bg-green-100 text-green-700', doctor: 'bg-blue-100 text-blue-700', admin: 'bg-purple-100 text-purple-700' }[r] || '' }
function roleAvatarBg(r) { return { patient: 'bg-green-500', doctor: 'bg-blue-500', admin: 'bg-purple-500' }[r] || 'bg-gray-500' }

async function toggleUser(id) {
  await api.post(`/users/${id}/toggle-active`)
  await store.fetchUsers()
}

onMounted(async () => {
  await Promise.all([store.fetchUsers(), store.fetchStats(), store.fetchAppointments()])
})
</script>
