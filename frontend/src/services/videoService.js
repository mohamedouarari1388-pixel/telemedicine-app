import api from './api'

export const videoService = {
  async getRoomConfig(appointmentId) {
    const { data } = await api.get(`/video/room/${appointmentId}`)
    return data
  },
  initJitsi(containerId, roomConfig, displayName) {
    if (typeof JitsiMeetExternalAPI === 'undefined') {
      console.warn('Jitsi API not loaded')
      return null
    }
    return new JitsiMeetExternalAPI(roomConfig.domain, {
      roomName: roomConfig.room_id,
      parentNode: document.getElementById(containerId),
      userInfo: { displayName },
      configOverwrite: roomConfig.config || {},
      interfaceConfigOverwrite: roomConfig.interface_config || {},
    })
  }
}
