<template>
  <div class="min-h-screen bg-gradient-to-br from-primary-700 to-primary-900 flex items-center justify-center p-4">
    <div class="w-full max-w-lg bg-white rounded-2xl shadow-2xl overflow-hidden">
      <div class="bg-gradient-to-r from-primary-600 to-primary-700 px-8 py-6">
        <div class="flex items-center gap-3">
          <div class="w-9 h-9 bg-white/20 rounded-xl flex items-center justify-center">
            <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
          </div>
          <span class="text-white font-bold text-xl">TéléMéd</span>
        </div>
        <h1 class="text-white text-2xl font-bold mt-4">Créer un compte</h1>
        <p class="text-primary-200 text-sm mt-1">Rejoignez la plateforme de télémédecine</p>
      </div>
      <div class="p-8">
        <RegisterForm />
        <p class="text-center text-sm text-gray-500 mt-6">
          Déjà inscrit ?
          <router-link to="/login" class="text-primary-600 font-medium hover:underline">Se connecter</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import RegisterForm from '../components/RegisterForm.vue'
</script>
