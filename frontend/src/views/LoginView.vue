<template>
  <div class="min-h-screen bg-gradient-to-br from-primary-700 via-primary-600 to-primary-800 flex items-center justify-center p-4">
    <div class="w-full max-w-4xl grid grid-cols-1 md:grid-cols-2 bg-white rounded-2xl shadow-2xl overflow-hidden">
      <!-- Left panel -->
      <div class="hidden md:flex flex-col justify-between bg-gradient-to-br from-primary-700 to-primary-900 p-10 text-white">
        <div>
          <div class="flex items-center gap-3 mb-8">
            <div class="w-10 h-10 bg-white/20 rounded-xl flex items-center justify-center">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
            </div>
            <span class="text-2xl font-bold">TéléMéd</span>
          </div>
          <h2 class="text-3xl font-bold leading-tight mb-4">La médecine à portée de clic</h2>
          <p class="text-primary-200 text-sm leading-relaxed">Consultez un médecin depuis chez vous, accédez à votre dossier médical et gérez vos ordonnances en toute sécurité.</p>
        </div>
        <div class="space-y-3">
          <div v-for="feat in features" :key="feat.text" class="flex items-center gap-3 text-sm text-primary-100">
            <span class="text-lg">{{ feat.icon }}</span>
            <span>{{ feat.text }}</span>
          </div>
        </div>
        <div class="bg-white/10 rounded-xl p-4 mt-4">
          <p class="text-xs text-primary-200 font-medium mb-2">🔑 Comptes de démonstration :</p>
          <div class="space-y-1 text-xs text-primary-100">
            <p><span class="font-mono bg-white/10 px-1 rounded">admin@telemed.ma</span> / Admin@1234</p>
            <p><span class="font-mono bg-white/10 px-1 rounded">dr.benali@telemed.ma</span> / Doctor@1234</p>
            <p><span class="font-mono bg-white/10 px-1 rounded">patient@telemed.ma</span> / Patient@1234</p>
          </div>
        </div>
      </div>

      <!-- Right panel -->
      <div class="p-8 md:p-10 flex flex-col justify-center">
        <div class="mb-8">
          <div class="flex items-center gap-2 md:hidden mb-6">
            <div class="w-8 h-8 bg-primary-600 rounded-lg flex items-center justify-center">
              <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
            </div>
            <span class="font-bold text-primary-700 text-xl">TéléMéd</span>
          </div>
          <h1 class="text-2xl font-bold text-gray-900">Connexion</h1>
          <p class="text-gray-500 text-sm mt-1">Bienvenue ! Entrez vos identifiants pour continuer.</p>
        </div>
        <LoginForm />
        <p class="text-center text-sm text-gray-500 mt-6">
          Pas encore de compte ?
          <router-link to="/register" class="text-primary-600 font-medium hover:underline">S'inscrire</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
const features = [
  { icon: '📅', text: 'Prise de rendez-vous en ligne' },
  { icon: '🎥', text: 'Consultations vidéo sécurisées' },
  { icon: '📋', text: 'Dossier médical électronique' },
  { icon: '💊', text: 'Ordonnances numériques signées' },
  { icon: '⏰', text: 'Rappels de médicaments' },
]
</script>

<script>
import LoginForm from '../components/LoginForm.vue'
export default { components: { LoginForm } }
</script>
