<template>
  <form @submit.prevent="handleSubmit" class="space-y-4">
    <div class="grid grid-cols-1 gap-4">
      <div>
        <label class="label">Nom complet</label>
        <input v-model="form.full_name" type="text" class="input" placeholder="Mohammed El Fassi" required />
      </div>
      <div>
        <label class="label">Adresse e-mail</label>
        <input v-model="form.email" type="email" class="input" placeholder="vous@exemple.com" required />
      </div>
      <div>
        <label class="label">Téléphone</label>
        <input v-model="form.phone" type="tel" class="input" placeholder="+212 6XX XXX XXX" />
      </div>
      <div>
        <label class="label">Rôle</label>
        <select v-model="form.role" class="input">
          <option value="patient">🧑‍💼 Patient</option>
          <option value="doctor">👨‍⚕️ Médecin</option>
        </select>
      </div>
      <template v-if="form.role === 'doctor'">
        <div>
          <label class="label">Spécialité</label>
          <select v-model="form.speciality" class="input">
            <option value="">Sélectionner...</option>
            <option v-for="s in specialities" :key="s" :value="s">{{ s }}</option>
          </select>
        </div>
        <div>
          <label class="label">Numéro d'ordre médical</label>
          <input v-model="form.license_number" type="text" class="input" placeholder="Ex: MA-2024-12345" />
        </div>
      </template>
      <div>
        <label class="label">Mot de passe</label>
        <div class="relative">
          <input v-model="form.password" :type="showPwd ? 'text' : 'password'" class="input pr-10"
            placeholder="Minimum 8 caractères" required minlength="8" />
          <button type="button" @click="showPwd = !showPwd" class="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
          </button>
        </div>
      </div>
    </div>

    <div v-if="error" class="bg-red-50 border border-red-200 text-red-700 text-sm rounded-lg px-4 py-3">{{ error }}</div>
    <div v-if="success" class="bg-green-50 border border-green-200 text-green-700 text-sm rounded-lg px-4 py-3">
      ✅ Compte créé ! Redirection vers la connexion...
    </div>

    <button type="submit" class="btn-primary w-full py-2.5" :disabled="loading">
      <span v-if="loading">Création en cours...</span>
      <span v-else>Créer mon compte</span>
    </button>
  </form>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

const auth = useAuthStore()
const router = useRouter()
const showPwd = ref(false)
const loading = ref(false)
const error = ref('')
const success = ref(false)

const specialities = ['Médecine générale','Cardiologie','Dermatologie','Pédiatrie','Neurologie','Orthopédie','Psychiatrie','Gynécologie','Ophtalmologie','ORL']

const form = ref({ full_name:'', email:'', phone:'', role:'patient', password:'', speciality:'', license_number:'' })

async function handleSubmit() {
  loading.value = true; error.value = ''
  try {
    await auth.register(form.value)
    success.value = true
    setTimeout(() => router.push('/login'), 1500)
  } catch (e) {
    error.value = e.response?.data?.detail || 'Erreur lors de l\'inscription'
  } finally { loading.value = false }
}
</script>
