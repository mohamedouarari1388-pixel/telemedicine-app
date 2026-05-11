<template>
  <form @submit.prevent="handleSubmit" class="space-y-5">

    <!-- Quick demo login buttons -->
    <div class="bg-blue-50 border border-blue-200 rounded-xl p-4">
      <p class="text-xs font-bold text-blue-800 mb-3">🔑 Connexion rapide (comptes démo)</p>
      <div class="grid grid-cols-3 gap-2">
        <button type="button" @click="quickLogin('admin@telemed.ma','Admin@1234')"
          class="flex flex-col items-center gap-1 py-2 px-1 bg-purple-100 hover:bg-purple-200 text-purple-800 rounded-lg text-xs font-medium transition-colors">
          <span class="text-lg">⚙️</span>Admin
        </button>
        <button type="button" @click="quickLogin('dr.benali@telemed.ma','Doctor@1234')"
          class="flex flex-col items-center gap-1 py-2 px-1 bg-blue-100 hover:bg-blue-200 text-blue-800 rounded-lg text-xs font-medium transition-colors">
          <span class="text-lg">👨‍⚕️</span>Médecin
        </button>
        <button type="button" @click="quickLogin('patient@telemed.ma','Patient@1234')"
          class="flex flex-col items-center gap-1 py-2 px-1 bg-green-100 hover:bg-green-200 text-green-800 rounded-lg text-xs font-medium transition-colors">
          <span class="text-lg">🧑</span>Patient
        </button>
      </div>
    </div>

    <div class="relative flex items-center">
      <div class="flex-1 border-t border-gray-200"></div>
      <span class="mx-3 text-xs text-gray-400 bg-white px-1">ou connectez-vous manuellement</span>
      <div class="flex-1 border-t border-gray-200"></div>
    </div>

    <div>
      <label class="label">Adresse e-mail</label>
      <input v-model="form.email" type="email" class="input" placeholder="vous@exemple.com"
        autocomplete="email" />
    </div>

    <div>
      <label class="label">Mot de passe</label>
      <div class="relative">
        <input v-model="form.password" :type="showPwd ? 'text' : 'password'"
          class="input pr-10" placeholder="••••••••" autocomplete="current-password" />
        <button type="button" @click="showPwd = !showPwd"
          class="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path v-if="!showPwd" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
              d="M15 12a3 3 0 11-6 0 3 3 0 016 0zM2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
            <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
              d="M13.875 18.825A10.05 10.05 0 0112 19c-4.478 0-8.268-2.943-9.543-7a9.97 9.97 0 011.563-3.029m5.858.908a3 3 0 114.243 4.243M9.88 9.88l-3.29-3.29m7.532 7.532l3.29 3.29M3 3l18 18"/>
          </svg>
        </button>
      </div>
    </div>

    <!-- Error -->
    <div v-if="error" class="bg-red-50 border border-red-200 rounded-xl p-3 text-sm text-red-700">
      <p class="font-semibold">❌ {{ error }}</p>
      <p v-if="isNetworkError" class="text-xs mt-1 text-red-500">
        Le serveur backend n'est pas accessible. Vérifiez que <code class="bg-red-100 px-1 rounded">docker compose up</code> est en cours.
      </p>
    </div>

    <!-- Loading progress -->
    <div v-if="loading" class="w-full bg-gray-200 rounded-full h-1">
      <div class="bg-primary-600 h-1 rounded-full animate-pulse" style="width:60%"></div>
    </div>

    <button type="submit" class="btn-primary w-full py-3 text-base" :disabled="loading || !form.email || !form.password">
      {{ loading ? 'Connexion...' : 'Se connecter' }}
    </button>
  </form>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

const auth = useAuthStore()
const router = useRouter()
const form = ref({ email: '', password: '' })
const showPwd = ref(false)
const loading = ref(false)
const error = ref('')
const isNetworkError = ref(false)

async function quickLogin(email, password) {
  form.value.email = email
  form.value.password = password
  error.value = ''
  await handleSubmit()
}

async function handleSubmit() {
  if (!form.value.email || !form.value.password) return
  loading.value = true
  error.value = ''
  isNetworkError.value = false
  try {
    await auth.login(form.value.email, form.value.password)
    const routes = { doctor: '/doctor', patient: '/patient', admin: '/admin' }
    router.push(routes[auth.user?.role] || '/dashboard')
  } catch (e) {
    if (!e.response) {
      isNetworkError.value = true
      error.value = 'Impossible de contacter le serveur'
    } else if (e.response?.status === 401) {
      error.value = 'Email ou mot de passe incorrect'
    } else if (e.response?.status === 422) {
      error.value = 'Données invalides'
    } else {
      error.value = e.response?.data?.detail || `Erreur ${e.response?.status}`
    }
  } finally {
    loading.value = false
  }
}
</script>
