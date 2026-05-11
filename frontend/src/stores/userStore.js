import { defineStore } from 'pinia'
import api from '../services/api'

export const useUserStore = defineStore('user', {
  state: () => ({
    doctors: [],
    appointments: [],
    medicalRecords: [],
    prescriptions: [],
    reminders: [],
    users: [],
    stats: null,
    loading: false,
  }),
  actions: {
    async fetchDoctors() {
      const { data } = await api.get('/users/doctors')
      this.doctors = data
    },
    async fetchAppointments() {
      this.loading = true
      try {
        const { data } = await api.get('/appointments/')
        this.appointments = data
      } finally { this.loading = false }
    },
    async bookAppointment(payload) {
      const { data } = await api.post('/appointments/', payload)
      this.appointments.unshift(data)
      return data
    },
    async cancelAppointment(id) {
      const { data } = await api.post(`/appointments/${id}/cancel`)
      const idx = this.appointments.findIndex(a => a.id === id)
      if (idx !== -1) this.appointments[idx] = data
    },
    async fetchMedicalRecords(patientId) {
      const { data } = await api.get(`/medical-records/patient/${patientId}`)
      this.medicalRecords = data
    },
    async addMedicalRecord(payload) {
      const { data } = await api.post('/medical-records/', payload)
      this.medicalRecords.unshift(data)
      return data
    },
    async fetchPrescriptions() {
      const { data } = await api.get('/prescriptions/')
      this.prescriptions = data
    },
    async createPrescription(payload) {
      const { data } = await api.post('/prescriptions/', payload)
      this.prescriptions.unshift(data)
      return data
    },
    async fetchReminders() {
      const { data } = await api.get('/medical-records/reminders/me')
      this.reminders = data
    },
    async addReminder(payload) {
      const { data } = await api.post('/medical-records/reminders', payload)
      this.reminders.unshift(data)
      return data
    },
    async deleteReminder(id) {
      await api.delete(`/medical-records/reminders/${id}`)
      this.reminders = this.reminders.filter(r => r.id !== id)
    },
    async fetchUsers() {
      const { data } = await api.get('/users/')
      this.users = data
    },
    async fetchStats() {
      const { data } = await api.get('/users/stats')
      this.stats = data
    },
  }
})
