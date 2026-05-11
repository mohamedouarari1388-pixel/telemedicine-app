<template>
  <div class="relative w-full h-full bg-gray-900 rounded-xl overflow-hidden">
    <!-- Jitsi container -->
    <div id="jitsi-container" class="w-full h-full min-h-[500px]"></div>

    <!-- Fallback if Jitsi not available -->
    <div v-if="!jitsiLoaded" class="absolute inset-0 flex flex-col items-center justify-center text-white bg-gray-900">
      <div class="text-center max-w-md px-6">
        <div class="w-20 h-20 bg-primary-600 rounded-full flex items-center justify-center mx-auto mb-4">
          <svg class="w-10 h-10 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 10l4.553-2.069A1 1 0 0121 8.82v6.36a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z"/></svg>
        </div>
        <h3 class="text-xl font-bold mb-2">Salle de téléconsultation</h3>
        <p class="text-gray-300 text-sm mb-4">ID de salle : <code class="bg-gray-700 px-2 py-1 rounded text-primary-300">{{ roomId }}</code></p>
        <a :href="jitsiUrl" target="_blank" class="inline-flex items-center gap-2 bg-primary-600 hover:bg-primary-700 text-white px-6 py-3 rounded-lg font-medium transition-colors">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
          Rejoindre via Jitsi Meet
        </a>
        <p class="text-gray-500 text-xs mt-4">Ou copiez le lien et partagez-le avec votre patient/médecin</p>
        <div class="flex items-center gap-2 mt-2 bg-gray-800 rounded-lg px-3 py-2">
          <span class="text-gray-300 text-xs truncate flex-1">{{ jitsiUrl }}</span>
          <button @click="copyLink" class="text-primary-400 hover:text-primary-300 text-xs font-medium whitespace-nowrap">
            {{ copied ? '✓ Copié' : 'Copier' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { useAuthStore } from '../stores/authStore'

const props = defineProps({
  roomId: { type: String, required: true },
  domain: { type: String, default: 'meet.jit.si' },
})

const auth = useAuthStore()
const jitsiLoaded = ref(false)
const copied = ref(false)
const jitsiUrl = ref(`https://${props.domain}/${props.roomId}`)
let api = null

function copyLink() {
  navigator.clipboard.writeText(jitsiUrl.value)
  copied.value = true
  setTimeout(() => copied.value = false, 2000)
}

function loadJitsi() {
  if (typeof JitsiMeetExternalAPI !== 'undefined') {
    try {
      api = new JitsiMeetExternalAPI(props.domain, {
        roomName: props.roomId,
        parentNode: document.getElementById('jitsi-container'),
        userInfo: { displayName: auth.user?.full_name || 'Utilisateur' },
        configOverwrite: { startWithAudioMuted: false, startWithVideoMuted: false, prejoinPageEnabled: false },
        interfaceConfigOverwrite: { TOOLBAR_BUTTONS: ['microphone','camera','desktop','fullscreen','hangup','chat','raisehand','tileview'] },
      })
      jitsiLoaded.value = true
      api.addEventListener('videoConferenceLeft', () => { jitsiLoaded.value = false })
    } catch { jitsiLoaded.value = false }
  } else {
    // Try to load Jitsi script dynamically
    const script = document.createElement('script')
    script.src = `https://${props.domain}/external_api.js`
    script.onload = () => loadJitsi()
    script.onerror = () => { jitsiLoaded.value = false }
    document.head.appendChild(script)
  }
}

onMounted(() => loadJitsi())
onUnmounted(() => { if (api) api.dispose() })
</script>
