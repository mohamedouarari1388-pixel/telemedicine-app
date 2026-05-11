import { defineStore } from 'pinia'
import api from '../services/api'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('token') || null,
    loading: false,
  }),
  getters: {
    isAuthenticated: (s) => !!s.token,
    isDoctor:  (s) => s.user?.role === 'doctor',
    isPatient: (s) => s.user?.role === 'patient',
    isAdmin:   (s) => s.user?.role === 'admin',
  },
  actions: {
    async login(email, password) {
      this.loading = true
      try {
        const { data } = await api.post('/auth/login', { email, password })
        this.token = data.access_token
        this.user = data.user
        localStorage.setItem('token', data.access_token)
        return data
      } finally {
        this.loading = false
      }
    },
    async register(userData) {
      this.loading = true
      try {
        const { data } = await api.post('/auth/register', userData)
        return data
      } finally {
        this.loading = false
      }
    },
    async fetchMe() {
      try {
        const { data } = await api.get('/auth/me')
        this.user = data
        return data
      } catch {
        this.logout()
      }
    },
    logout() {
      localStorage.removeItem('token')
      this.user = null
      this.token = null
    }
  }
})
