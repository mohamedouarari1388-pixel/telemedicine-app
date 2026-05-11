<template>
  <div class="min-h-screen bg-gray-50">
    <Navbar @toggle-sidebar="sidebarOpen = !sidebarOpen" />
    <Sidebar :open="sidebarOpen" @close="sidebarOpen = false" />

    <main class="md:ml-64 pt-16 p-4 md:p-6">
      <div class="mb-6">
        <h1 class="text-2xl font-bold text-gray-900">Dr. {{ user?.full_name?.split(' ').slice(1).join(' ') }}</h1>
        <p class="text-gray-500 text-sm mt-1">{{ user?.speciality || 'Médecin généraliste' }} · Tableau de bord médecin</p>
      </div>

      <!-- Stats -->
      <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
        <div class="card text-center border-t-4 border-blue-500">
          <p class="text-3xl font-bold text-blue-600">{{ todayAppts.length }}</p>
          <p class="text-xs text-gray-500 mt-1">Consultations aujourd'hui</p>
        </div>
        <div class="card text-center border-t-4 border-yellow-500">
          <p class="text-3xl font-bold text-yellow-600">{{ pendingAppts.length }}</p>
          <p class="text-xs text-gray-500 mt-1">En attente</p>
        </div>
        <div class="card text-center border-t-4 border-green-500">
          <p class="text-3xl font-bold text-green-600">{{ completedAppts.length }}</p>
          <p class="text-xs text-gray-500 mt-1">Terminées</p>
        </div>
        <div class="card text-center border-t-4 border-purple-500">
          <p class="text-3xl font-bold text-purple-600">{{ store.prescriptions.length }}</p>
          <p class="text-xs text-gray-500 mt-1">Ordonnances émises</p>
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

      <!-- TAB: Consultations -->
      <div v-if="activeTab === 'appointments'">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">Mes consultations</h2>
        <div v-if="store.appointments.length === 0" class="card text-center py-12">
          <p class="text-4xl mb-3">📅</p>
          <p class="text-gray-500">Aucune consultation programmée.</p>
        </div>
        <div v-else class="space-y-3">
          <div v-for="appt in store.appointments" :key="appt.id"
            class="card flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div class="flex items-start gap-4">
              <div class="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center flex-shrink-0">
                <span class="text-xl">👤</span>
              </div>
              <div>
                <p class="font-semibold text-gray-800">{{ appt.patient_name }}</p>
                <p class="text-sm text-gray-500">{{ formatDate(appt.scheduled_at) }}</p>
                <p v-if="appt.reason" class="text-xs text-gray-400 mt-1 italic">{{ appt.reason }}</p>
              </div>
            </div>
            <div class="flex items-center gap-2 flex-wrap flex-shrink-0">
              <span :class="'badge-' + appt.status">{{ statusLabel(appt.status) }}</span>
              <button v-if="appt.status === 'confirmed'"
                @click="joinVideo(appt.id)" class="btn-primary text-xs py-1.5 px-3">🎥 Démarrer</button>
              <button v-if="appt.status === 'confirmed'"
                @click="openRecordForm(appt)" class="btn-secondary text-xs py-1.5 px-3">📋 DME</button>
              <button v-if="appt.status === 'confirmed'"
                @click="openPrescriptionForm(appt)" class="btn-secondary text-xs py-1.5 px-3">💊 Ordo.</button>
              <button v-if="appt.status === 'confirmed'"
                @click="completeAppt(appt.id)" class="text-green-600 hover:text-green-700 text-xs font-medium">✓ Terminer</button>
            </div>
          </div>
        </div>
      </div>

      <!-- TAB: Dossiers médicaux -->
      <div v-if="activeTab === 'records'">
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-lg font-semibold text-gray-800">Dossiers médicaux patients</h2>
          <button @click="openRecordForm(null)" class="btn-primary text-sm">+ Nouveau dossier</button>
        </div>
        <div v-if="store.medicalRecords.length === 0" class="card text-center py-12">
          <p class="text-4xl mb-3">📋</p>
          <p class="text-gray-500">Aucun dossier médical créé.</p>
        </div>
        <div v-else class="space-y-4">
          <div v-for="rec in store.medicalRecords" :key="rec.id" class="card">
            <div class="flex justify-between items-start mb-3">
              <div>
                <p class="font-semibold text-gray-800">{{ rec.doctor_name || 'Vous' }} → Patient #{{ rec.patient_id }}</p>
                <p class="text-xs text-gray-400">{{ formatDate(rec.created_at) }}</p>
              </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-sm">
              <div v-if="rec.diagnosis" class="bg-blue-50 rounded-lg p-3">
                <p class="text-xs font-bold text-blue-700">Diagnostic</p>
                <p class="text-gray-700 mt-1">{{ rec.diagnosis }}</p>
              </div>
              <div v-if="rec.symptoms" class="bg-orange-50 rounded-lg p-3">
                <p class="text-xs font-bold text-orange-700">Symptômes</p>
                <p class="text-gray-700 mt-1">{{ rec.symptoms }}</p>
              </div>
              <div v-if="rec.treatment" class="bg-green-50 rounded-lg p-3">
                <p class="text-xs font-bold text-green-700">Traitement</p>
                <p class="text-gray-700 mt-1">{{ rec.treatment }}</p>
              </div>
            </div>
            <div v-if="rec.blood_pressure || rec.heart_rate || rec.weight || rec.temperature" class="mt-3 flex gap-3 flex-wrap">
              <span v-if="rec.blood_pressure" class="bg-red-50 text-red-700 text-xs px-2 py-1 rounded-lg">❤️ TA: {{ rec.blood_pressure }}</span>
              <span v-if="rec.heart_rate" class="bg-pink-50 text-pink-700 text-xs px-2 py-1 rounded-lg">💓 FC: {{ rec.heart_rate }} bpm</span>
              <span v-if="rec.weight" class="bg-purple-50 text-purple-700 text-xs px-2 py-1 rounded-lg">⚖️ {{ rec.weight }}</span>
              <span v-if="rec.temperature" class="bg-yellow-50 text-yellow-700 text-xs px-2 py-1 rounded-lg">🌡️ {{ rec.temperature }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- TAB: Ordonnances -->
      <div v-if="activeTab === 'prescriptions'">
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-lg font-semibold text-gray-800">Ordonnances émises</h2>
          <button @click="openPrescriptionForm(null)" class="btn-primary text-sm">+ Nouvelle ordonnance</button>
        </div>
        <div v-if="store.prescriptions.length === 0" class="card text-center py-12">
          <p class="text-4xl mb-3">📝</p>
          <p class="text-gray-500">Aucune ordonnance émise.</p>
        </div>
        <div v-else class="space-y-4">
          <div v-for="p in store.prescriptions" :key="p.id" class="card">
            <div class="flex justify-between items-start mb-3">
              <div>
                <p class="font-semibold text-gray-800">Ordonnance #{{ String(p.id).padStart(4,'0') }}</p>
                <p class="text-sm text-primary-600">Patient : {{ p.patient_name }}</p>
                <p class="text-xs text-gray-400">{{ formatDate(p.created_at) }}</p>
              </div>
              <a :href="`/api/prescriptions/${p.id}/pdf`" target="_blank" class="btn-secondary text-xs py-1.5 px-3">📄 PDF</a>
            </div>
            <div class="space-y-1">
              <div v-for="(m,i) in p.medications" :key="i" class="text-sm text-gray-700 bg-gray-50 rounded px-3 py-1.5">
                💊 <strong>{{ m.name }}</strong> — {{ m.dosage }}, {{ m.frequency }}, {{ m.duration }}
              </div>
            </div>
            <p class="text-xs text-green-600 mt-2">✅ Signé électroniquement</p>
          </div>
        </div>
      </div>

      <!-- Medical Record Modal -->
      <div v-if="showRecordModal" class="fixed inset-0 bg-black/50 z-50 flex items-center justify-center p-4 overflow-y-auto">
        <div class="bg-white rounded-2xl shadow-2xl p-6 w-full max-w-2xl my-4">
          <h3 class="text-lg font-bold mb-4">📋 Nouveau dossier médical</h3>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div v-if="!selectedAppt">
              <label class="label">ID Patient</label>
              <input v-model.number="recordForm.patient_id" type="number" class="input" placeholder="ID du patient" />
            </div>
            <div>
              <label class="label">Symptômes</label>
              <textarea v-model="recordForm.symptoms" class="input resize-none h-20" placeholder="Symptômes décrits par le patient..."></textarea>
            </div>
            <div>
              <label class="label">Diagnostic</label>
              <textarea v-model="recordForm.diagnosis" class="input resize-none h-20" placeholder="Diagnostic médical..."></textarea>
            </div>
            <div>
              <label class="label">Traitement prescrit</label>
              <textarea v-model="recordForm.treatment" class="input resize-none h-20" placeholder="Traitement recommandé..."></textarea>
            </div>
            <div>
              <label class="label">Tension artérielle</label>
              <input v-model="recordForm.blood_pressure" class="input" placeholder="Ex: 120/80 mmHg" />
            </div>
            <div>
              <label class="label">Fréquence cardiaque (bpm)</label>
              <input v-model.number="recordForm.heart_rate" type="number" class="input" placeholder="Ex: 72" />
            </div>
            <div>
              <label class="label">Poids</label>
              <input v-model="recordForm.weight" class="input" placeholder="Ex: 75 kg" />
            </div>
            <div>
              <label class="label">Température</label>
              <input v-model="recordForm.temperature" class="input" placeholder="Ex: 37.2°C" />
            </div>
            <div class="md:col-span-2">
              <label class="label">Allergies connues</label>
              <input v-model="recordForm.allergies" class="input" placeholder="Ex: Pénicilline, Aspirine..." />
            </div>
            <div class="md:col-span-2">
              <label class="label">Notes</label>
              <textarea v-model="recordForm.notes" class="input resize-none h-16" placeholder="Notes additionnelles..."></textarea>
            </div>
          </div>
          <div class="flex gap-3 mt-5">
            <button @click="showRecordModal = false" class="btn-secondary flex-1">Annuler</button>
            <button @click="saveRecord" class="btn-primary flex-1">Enregistrer le dossier</button>
          </div>
        </div>
      </div>

      <!-- Prescription Modal -->
      <div v-if="showPrescModal" class="fixed inset-0 bg-black/50 z-50 flex items-center justify-center p-4 overflow-y-auto">
        <div class="bg-white rounded-2xl shadow-2xl p-6 w-full max-w-2xl my-4">
          <h3 class="text-lg font-bold mb-4">💊 Nouvelle ordonnance</h3>
          <div class="space-y-4">
            <div v-if="!selectedAppt">
              <label class="label">ID Patient</label>
              <input v-model.number="prescForm.patient_id" type="number" class="input" />
            </div>
            <div>
              <label class="label">Diagnostic</label>
              <input v-model="prescForm.diagnosis" class="input" placeholder="Diagnostic..." />
            </div>
            <div>
              <div class="flex items-center justify-between mb-2">
                <label class="label mb-0">Médicaments</label>
                <button @click="addMed" class="text-primary-600 text-sm font-medium hover:text-primary-700">+ Ajouter</button>
              </div>
              <div v-for="(med, i) in prescForm.medications" :key="i" class="bg-gray-50 rounded-xl p-4 mb-3 border border-gray-200">
                <div class="flex justify-between items-center mb-3">
                  <span class="text-sm font-medium text-gray-700">Médicament {{ i+1 }}</span>
                  <button v-if="prescForm.medications.length > 1" @click="removeMed(i)" class="text-red-400 text-xs hover:text-red-600">✕ Supprimer</button>
                </div>
                <div class="grid grid-cols-2 gap-2">
                  <div class="col-span-2">
                    <label class="label text-xs">Nom du médicament</label>
                    <input v-model="med.name" class="input text-sm" placeholder="Ex: Amoxicilline" />
                  </div>
                  <div>
                    <label class="label text-xs">Dosage</label>
                    <input v-model="med.dosage" class="input text-sm" placeholder="Ex: 500mg" />
                  </div>
                  <div>
                    <label class="label text-xs">Fréquence</label>
                    <input v-model="med.frequency" class="input text-sm" placeholder="Ex: 3x/jour" />
                  </div>
                  <div>
                    <label class="label text-xs">Durée</label>
                    <input v-model="med.duration" class="input text-sm" placeholder="Ex: 7 jours" />
                  </div>
                  <div>
                    <label class="label text-xs">Instructions</label>
                    <input v-model="med.instructions" class="input text-sm" placeholder="Ex: Après repas" />
                  </div>
                </div>
              </div>
            </div>
            <div>
              <label class="label">Instructions générales</label>
              <textarea v-model="prescForm.instructions" class="input resize-none h-16" placeholder="Recommandations au patient..."></textarea>
            </div>
          </div>
          <div class="flex gap-3 mt-5">
            <button @click="showPrescModal = false" class="btn-secondary flex-1">Annuler</button>
            <button @click="savePrescription" class="btn-primary flex-1">Émettre l'ordonnance</button>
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
import api from '../services/api'
import Navbar from '../components/Navbar.vue'
import Sidebar from '../components/Sidebar.vue'

const auth = useAuthStore()
const store = useUserStore()
const router = useRouter()
const sidebarOpen = ref(false)
const activeTab = ref('appointments')
const user = computed(() => auth.user)

const showRecordModal = ref(false)
const showPrescModal = ref(false)
const selectedAppt = ref(null)

const tabs = [
  { id: 'appointments', label: 'Consultations', icon: '📅' },
  { id: 'records', label: 'Dossiers médicaux', icon: '📋' },
  { id: 'prescriptions', label: 'Ordonnances', icon: '💊' },
]

const recordForm = ref({ patient_id: null, appointment_id: null, symptoms: '', diagnosis: '', treatment: '', blood_pressure: '', heart_rate: null, weight: '', temperature: '', allergies: '', notes: '' })
const prescForm = ref({ patient_id: null, appointment_id: null, diagnosis: '', instructions: '', medications: [{ name: '', dosage: '', frequency: '', duration: '', instructions: '' }] })

const todayAppts = computed(() => {
  const today = new Date().toDateString()
  return store.appointments.filter(a => new Date(a.scheduled_at).toDateString() === today)
})
const pendingAppts = computed(() => store.appointments.filter(a => a.status === 'pending'))
const completedAppts = computed(() => store.appointments.filter(a => a.status === 'completed'))

function formatDate(d) {
  if (!d) return '—'
  return new Date(d).toLocaleDateString('fr-MA', { day: '2-digit', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit' })
}
function statusLabel(s) {
  return { pending: 'En attente', confirmed: 'Confirmé', completed: 'Terminé', cancelled: 'Annulé' }[s] || s
}
function joinVideo(id) { router.push(`/video/${id}`) }

function openRecordForm(appt) {
  selectedAppt.value = appt
  recordForm.value = { patient_id: appt?.patient_id || null, appointment_id: appt?.id || null, symptoms: '', diagnosis: '', treatment: '', blood_pressure: '', heart_rate: null, weight: '', temperature: '', allergies: '', notes: '' }
  showRecordModal.value = true
}

function openPrescriptionForm(appt) {
  selectedAppt.value = appt
  prescForm.value = { patient_id: appt?.patient_id || null, appointment_id: appt?.id || null, diagnosis: '', instructions: '', medications: [{ name: '', dosage: '', frequency: '', duration: '', instructions: '' }] }
  showPrescModal.value = true
}

function addMed() { prescForm.value.medications.push({ name: '', dosage: '', frequency: '', duration: '', instructions: '' }) }
function removeMed(i) { prescForm.value.medications.splice(i, 1) }

async function saveRecord() {
  await store.addMedicalRecord(recordForm.value)
  showRecordModal.value = false
}

async function savePrescription() {
  await store.createPrescription(prescForm.value)
  showPrescModal.value = false
}

async function completeAppt(id) {
  try {
    await api.post(`/appointments/${id}/complete`)
    await store.fetchAppointments()
  } catch (e) { console.error(e) }
}

onMounted(async () => {
  await Promise.all([
    store.fetchAppointments(),
    store.fetchPrescriptions(),
    store.fetchMedicalRecords(auth.user?.id),
  ])
})
</script>
