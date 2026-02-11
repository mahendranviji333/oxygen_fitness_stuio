import { defineStore } from 'pinia'
import { api } from '../boot/axios'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    accessToken: localStorage.getItem('access_token') || null,
    refreshToken: localStorage.getItem('refresh_token') || null,
    isAuthenticated: !!localStorage.getItem('access_token'),
  }),

  getters: {
    isAdmin: (state) => state.user?.role === 'admin' || state.user?.role === 'staff',
    isMember: (state) => state.user?.role === 'member',
    isTrainer: (state) => state.user?.role === 'trainer',
    fullName: (state) => state.user ? `${state.user.first_name} ${state.user.last_name}` : '',
  },

  actions: {
    async login(username, password) {
      try {
        const { data } = await api.post('/auth/login/', { username, password })
        this.accessToken = data.access
        this.refreshToken = data.refresh
        localStorage.setItem('access_token', data.access)
        localStorage.setItem('refresh_token', data.refresh)
        this.isAuthenticated = true
        await this.fetchProfile()
        return { success: true }
      } catch (error) {
        return {
          success: false,
          error: error.response?.data?.detail || 'Login failed',
        }
      }
    },

    async register(userData) {
      try {
        await api.post('/auth/register/', userData)
        return { success: true }
      } catch (error) {
        return {
          success: false,
          errors: error.response?.data || { detail: 'Registration failed' },
        }
      }
    },

    async fetchProfile() {
      try {
        const { data } = await api.get('/auth/profile/')
        this.user = data
        localStorage.setItem('user_role', data.role)
        return data
      } catch (error) {
        this.logout()
      }
    },

    async updateProfile(profileData) {
      try {
        const { data } = await api.patch('/auth/profile/', profileData)
        this.user = data
        return { success: true }
      } catch (error) {
        return {
          success: false,
          errors: error.response?.data || {},
        }
      }
    },

    logout() {
      this.user = null
      this.accessToken = null
      this.refreshToken = null
      this.isAuthenticated = false
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
      localStorage.removeItem('user_role')
    },
  },
})
