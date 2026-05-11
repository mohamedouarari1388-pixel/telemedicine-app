<template>
  <div class="min-h-screen bg-gray-50">
    <Navbar @toggle-sidebar="sidebarOpen = !sidebarOpen" />
    <Sidebar :open="sidebarOpen" @close="sidebarOpen = false" />

    <main class="md:ml-64 pt-16 p-4 md:p-6">
      <!-- Header -->
      <div class="mb-6">
        <h1 class="text-2xl font-bold text-gray-900">Bonjour, {{ user?.full_name?.split(' ')[0] }} 👋</h1>
        <p class="text-gray-500 text-sm mt-1">Bienvenue dans votre espace patient</p>
      </div>

      <!-- Stats cards -->
      <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
        <div class="card text-center">
          <p class="text-3xl font-bold text-primary-600">{{ upcoming.length }}</p>
          <p class="text-xs text-gray-500 mt-1">RDV à venir</p>
        </div>
        <div class="card text-center">
          <p class="text-3xl font-bold text-green-600">{{ store.medicalRecords.length }}</p>
          <p class="text-xs text-gray-500 mt-1">Consultations</p>
        </div>
        <div class="card text-center">
          <p class="text-3xl font-bold text-purple-600">{{ store.prescriptions.length }}</p>
          <p class="text-xs text-gray-500 mt-1">Ordonnances</p>
        </div>
        <div class="card text-center">
          <p class="text-3xl font-bold text-orange-500">{{ store.reminders.length }}</p>
          <p class="text-xs text-gray-500 mt-1">Rappels actifs</p>
        </div>
      </div>

      <!-- Tabs -->
      <div class="flex gap-1 bg-gray-100 rounded-xl p-1 mb-6 overflow-x-auto">
        <button v-for="tab in tabs" :key="tab.id" @click="activeTab = tab.id"
          class="flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium whitespace-nowrap transition-colors"
          :class="activeTab === tab.id ? 'bg-white text-primary-700 shadow-sm' : 'text-gray-500 hover:text-gray-700'">
          {{ tab.icon }} {{ tab.label }}
        </button>
      </div>

      <!-- TAB: Rendez-vous -->
      <div v-if="activeTab === 'appointments'">
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-lg font-semibold text-gray-800">Mes rendez-vous</h2>
          <button @click="showBooking = true" class="btn-primary text-sm">+ Nouveau RDV</button>
        </div>

        <div v-if="store.loading" class="text-center py-8 text-gray-400">Chargement...</div>
        <div v-else-if="store.appointments.length === 0" class="card text-center py-12">
          <p class="text-4xl mb-3">📅</p>
          <p class="text-gray-500">Aucun rendez-vous. Prenez votre premier RDV !</p>
          <button @click="showBooking = true" class="btn-primary mt-4 text-sm">Prendre un RDV</button>
        </div>
        <div v-else class="space-y-3">
          <div v-for="appt in store.appointments" :key="appt.id"
            class="card flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div class="flex items-start gap-4">
              <div class="w-12 h-12 bg-primary-100 rounded-xl flex items-center justify-center flex-shrink-0">
                <span class="text-xl">{{ appt.appointment_type === 'video' ? '🎥' : '💬' }}</span>
              </div>
              <div>
                <p class="font-semibold text-gray-800">Dr. {{ appt.doctor_name }}</p>
                <p class="text-sm text-gray-500">{{ formatDate(appt.scheduled_at) }}</p>
                <p v-if="appt.reason" class="text-xs text-gray-400 mt-1">{{ appt.reason }}</p>
              </div>
            </div>
            <div class="flex items-center gap-3 flex-shrink-0">
              <span :class="'badge-' + appt.status">{{ statusLabel(appt.status) }}</span>
              <button v-if="appt.status === 'confirmed' && appt.video_room_id"
                @click="joinVideo(appt)" class="btn-primary text-xs py-1.5 px-3">
                🎥 Rejoindre
              </button>
              <button v-if="['pending','confirmed'].includes(appt.status)"
                @click="cancelAppt(appt.id)" class="text-red-500 hover:text-red-700 text-xs font-medium">
                Annuler
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- TAB: Dossier médical -->
      <div v-if="activeTab === 'records'">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">Mon dossier médical</h2>
        <div v-if="store.medicalRecords.length === 0" class="card text-center py-12">
          <p class="text-4xl mb-3">📋</p>
          <p class="text-gray-500">Votre dossier médical est vide pour le moment.</p>
        </div>
        <div v-else class="space-y-4">
          <div v-for="rec in store.medicalRecords" :key="rec.id" class="card">
            <div class="flex items-start justify-between mb-3">
              <div>
                <p class="font-semibold text-gray-800">Consultation du {{ formatDate(rec.created_at) }}</p>
                <p class="text-sm text-primary-600">Dr. {{ rec.doctor_name }}</p>
              </div>
              <span class="text-xs text-gray-400">{{ formatDate(rec.created_at) }}</span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
              <div v-if="rec.diagnosis" class="bg-blue-50 rounded-lg p-3">
                <p class="text-xs font-medium text-blue-700 mb-1">Diagnostic</p>
                <p class="text-sm text-gray-700">{{ rec.diagnosis }}</p>
              </div>
              <div v-if="rec.symptoms" class="bg-yellow-50 rounded-lg p-3">
                <p class="text-xs font-medium text-yellow-700 mb-1">Symptômes</p>
                <p class="text-sm text-gray-700">{{ rec.symptoms }}</p>
              </div>
              <div v-if="rec.treatment" class="bg-green-50 rounded-lg p-3">
                <p class="text-xs font-medium text-green-700 mb-1">Traitement</p>
                <p class="text-sm text-gray-700">{{ rec.treatment }}</p>
              </div>
              <div v-if="rec.blood_pressure || rec.heart_rate" class="bg-purple-50 rounded-lg p-3">
                <p class="text-xs font-medium text-purple-700 mb-1">Constantes</p>
                <p class="text-sm text-gray-700">
                  <span v-if="rec.blood_pressure">TA: {{ rec.blood_pressure }} </span>
                  <span v-if="rec.heart_rate">FC: {{ rec.heart_rate }} bpm </span>
                  <span v-if="rec.weight">Poids: {{ rec.weight }}</span>
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- TAB: Ordonnances -->
      <div v-if="activeTab === 'prescriptions'">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">Mes ordonnances</h2>
        <div v-if="store.prescriptions.length === 0" class="card text-center py-12">
          <p class="text-4xl mb-3">💊</p>
          <p class="text-gray-500">Aucune ordonnance disponible.</p>
        </div>
        <div v-else class="space-y-4">
          <div v-for="p in store.prescriptions" :key="p.id" class="card">
            <div class="flex items-start justify-between mb-3">
              <div>
                <p class="font-semibold text-gray-800">Ordonnance #{{ String(p.id).padStart(4, '0') }}</p>
                <p class="text-sm text-primary-600">Dr. {{ p.doctor_name }} — {{ formatDate(p.created_at) }}</p>
              </div>
              <a :href="`/api/prescriptions/${p.id}/pdf`" target="_blank"
                class="btn-secondary text-xs py-1.5 px-3 flex items-center gap-1">
                📄 Télécharger PDF
              </a>
            </div>
            <div v-if="p.diagnosis" class="text-sm text-gray-600 mb-3 bg-gray-50 rounded-lg p-3">
              <span class="font-medium">Diagnostic :</span> {{ p.diagnosis }}
            </div>
            <div class="space-y-2">
              <div v-for="(med, i) in p.medications" :key="i"
                class="flex items-start gap-3 bg-primary-50 rounded-lg p-3">
                <span class="text-lg">💊</span>
                <div>
                  <p class="font-medium text-gray-800 text-sm">{{ med.name }}</p>
                  <p class="text-xs text-gray-600">{{ med.dosage }} — {{ med.frequency }} — {{ med.duration }}</p>
                  <p v-if="med.instructions" class="text-xs text-gray-500 mt-1 italic">{{ med.instructions }}</p>
                </div>
              </div>
            </div>
            <div v-if="p.valid_until" class="mt-3 text-xs text-gray-400">
              ✅ Signé électroniquement · Valable jusqu'au {{ formatDate(p.valid_until) }}
            </div>
          </div>
        </div>
      </div>

      <!-- TAB: Rappels -->
      <div v-if="activeTab === 'reminders'">
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-lg font-semibold text-gray-800">Rappels de médicaments</h2>
          <button @click="showReminderForm = true" class="btn-primary text-sm">+ Ajouter</button>
        </div>

        <div v-if="store.reminders.length === 0" class="card text-center py-12">
          <p class="text-4xl mb-3">⏰</p>
          <p class="text-gray-500">Aucun rappel configuré.</p>
        </div>
        <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div v-for="r in store.reminders" :key="r.id" class="card border-l-4 border-primary-500">
            <div class="flex justify-between items-start">
              <div>
                <p class="font-semibold text-gray-800">💊 {{ r.medication_name }}</p>
                <p class="text-sm text-gray-600 mt-1">{{ r.dosage }} — {{ r.frequency }}</p>
                <div class="flex flex-wrap gap-1 mt-2">
                  <span v-for="t in r.times" :key="t"
                    class="bg-primary-100 text-primary-700 text-xs px-2 py-0.5 rounded-full font-mono">{{ t }}</span>
                </div>
                <p v-if="r.notes" class="text-xs text-gray-400 mt-2 italic">{{ r.notes }}</p>
              </div>
              <button @click="deleteReminder(r.id)" class="text-red-400 hover:text-red-600 text-xs">✕</button>
            </div>
          </div>
        </div>

        <!-- Add reminder form -->
        <div v-if="showReminderForm" class="fixed inset-0 bg-black/50 z-50 flex items-center justify-center p-4">
          <div class="bg-white rounded-2xl shadow-2xl p-6 w-full max-w-md">
            <h3 class="text-lg font-bold mb-4">Nouveau rappel</h3>
            <div class="space-y-3">
              <div>
                <label class="label">Médicament</label>
                <input v-model="reminderForm.medication_name" class="input" placeholder="Ex: Paracétamol" />
              </div>
              <div>
                <label class="label">Dosage</label>
                <input v-model="reminderForm.dosage" class="input" placeholder="Ex: 500mg" />
              </div>
              <div>
                <label class="label">Fréquence</label>
                <select v-model="reminderForm.frequency" class="input">
                  <option value="1x par jour">1x par jour</option>
                  <option value="2x par jour">2x par jour</option>
                  <option value="3x par jour">3x par jour</option>
                  <option value="Avant les repas">Avant les repas</option>
                  <option value="Après les repas">Après les repas</option>
                </select>
              </div>
              <div>
                <label class="label">Heures de rappel (ex: 08:00, 14:00)</label>
                <input v-model="reminderTimes" class="input" placeholder="08:00, 14:00, 20:00" />
              </div>
              <div>
                <label class="label">Date de début</label>
                <input v-model="reminderForm.start_date" type="datetime-local" class="input" />
              </div>
              <div>
                <label class="label">Notes (optionnel)</label>
                <input v-model="reminderForm.notes" class="input" placeholder="Instructions particulières" />
              </div>
            </div>
            <div class="flex gap-3 mt-5">
              <button @click="showReminderForm = false" class="btn-secondary flex-1">Annuler</button>
              <button @click="saveReminder" class="btn-primary flex-1">Enregistrer</button>
            </div>
          </div>
        </div>
      </div>

      <!-- Booking modal -->
      <div v-if="showBooking" class="fixed inset-0 bg-black/50 z-50 flex items-center justify-center p-4">
        <div class="bg-white rounded-2xl shadow-2xl p-6 w-full max-w-lg">
          <h3 class="text-lg font-bold mb-4">Prendre un rendez-vous</h3>
          <div class="space-y-4">
            <div>
              <label class="label">Choisir un médecin</label>
              <select v-model="bookForm.doctor_id" class="input">
                <option value="">Sélectionner un médecin...</option>
                <option v-for="doc in store.doctors" :key="doc.id" :value="doc.id">
                  Dr. {{ doc.full_name }} — {{ doc.speciality || 'Médecin généraliste' }}
                </option>
              </select>
            </div>
            <div>
              <label class="label">Date et heure</label>
              <input v-model="bookForm.scheduled_at" type="datetime-local" class="input" :min="minDate" />
            </div>
            <div>
              <label class="label">Type de consultation</label>
              <select v-model="bookForm.appointment_type" class="input">
                <option value="video">🎥 Vidéo consultation</option>
                <option value="chat">💬 Chat médical</option>
              </select>
            </div>
            <div>
              <label class="label">Motif de consultation</label>
              <textarea v-model="bookForm.reason" class="input resize-none h-20" placeholder="Décrivez brièvement votre motif..."></textarea>
            </div>
          </div>
          <div v-if="bookError" class="mt-3 text-red-600 text-sm bg-red-50 rounded-lg p-3">{{ bookError }}</div>
          <div class="flex gap-3 mt-5">
            <button @click="showBooking = false" class="btn-secondary flex-1">Annuler</button>
            <button @click="confirmBooking" :disabled="bookingLoading" class="btn-primary flex-1">
              {{ bookingLoading ? 'Réservation...' : 'Confirmer le RDV' }}
            </button>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'
import { useUserStore } from '../stores/userStore'
import Navbar from '../components/Navbar.vue'
import Sidebar from '../components/Sidebar.vue'

const auth = useAuthStore()
const store = useUserStore()
const router = useRouter()
const sidebarOpen = ref(false)
const activeTab = ref('appointments')
const showBooking = ref(false)
const showReminderForm = ref(false)
const bookingLoading = ref(false)
const bookError = ref('')
const user = computed(() => auth.user)

const tabs = [
  { id: 'appointments', label: 'Rendez-vous', icon: '📅' },
  { id: 'records', label: 'Dossier médical', icon: '📋' },
  { id: 'prescriptions', label: 'Ordonnances', icon: '💊' },
  { id: 'reminders', label: 'Rappels', icon: '⏰' },
]

const bookForm = ref({ doctor_id: '', scheduled_at: '', appointment_type: 'video', reason: '' })
const reminderForm = ref({ medication_name: '', dosage: '', frequency: '2x par jour', start_date: '', notes: '' })
const reminderTimes = ref('08:00, 20:00')

const minDate = computed(() => {
  const d = new Date()
  d.setMinutes(d.getMinutes() - d.getTimezoneOffset())
  return d.toISOString().slice(0, 16)
})

const upcoming = computed(() =>
  store.appointments.filter(a => ['pending', 'confirmed'].includes(a.status))
)

function formatDate(d) {
  if (!d) return '—'
  return new Date(d).toLocaleDateString('fr-MA', { day: '2-digit', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit' })
}

function statusLabel(s) {
  return { pending: 'En attente', confirmed: 'Confirmé', completed: 'Terminé', cancelled: 'Annulé' }[s] || s
}

function joinVideo(appt) {
  router.push(`/video/${appt.id}`)
}

async function cancelAppt(id) {
  if (!confirm('Annuler ce rendez-vous ?')) return
  await store.cancelAppointment(id)
}

async function confirmBooking() {
  if (!bookForm.value.doctor_id || !bookForm.value.scheduled_at) {
    bookError.value = 'Veuillez remplir tous les champs obligatoires.'
    return
  }
  bookingLoading.value = true; bookError.value = ''
  try {
    await store.bookAppointment({ ...bookForm.value, doctor_id: parseInt(bookForm.value.doctor_id) })
    showBooking.value = false
    bookForm.value = { doctor_id: '', scheduled_at: '', appointment_type: 'video', reason: '' }
  } catch (e) {
    bookError.value = e.response?.data?.detail || 'Erreur lors de la réservation'
  } finally { bookingLoading.value = false }
}

async function saveReminder() {
  const times = reminderTimes.value.split(',').map(t => t.trim()).filter(Boolean)
  await store.addReminder({ ...reminderForm.value, times, start_date: new Date(reminderForm.value.start_date).toISOString() })
  showReminderForm.value = false
  reminderForm.value = { medication_name: '', dosage: '', frequency: '2x par jour', start_date: '', notes: '' }
  reminderTimes.value = '08:00, 20:00'
}

async function deleteReminder(id) {
  if (!confirm('Supprimer ce rappel ?')) return
  await store.deleteReminder(id)
}

onMounted(async () => {
  await Promise.all([
    store.fetchAppointments(),
    store.fetchDoctors(),
    store.fetchMedicalRecords(auth.user?.id),
    store.fetchPrescriptions(),
    store.fetchReminders(),
  ])
})
</script>
