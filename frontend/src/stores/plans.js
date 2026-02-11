import { defineStore } from 'pinia'
import { api } from '../boot/axios'

export const usePlansStore = defineStore('plans', {
  state: () => ({
    plans: [],
    loading: false,
  }),

  actions: {
    async fetchPlans() {
      this.loading = true
      try {
        const { data } = await api.get('/plans/plans/')
        this.plans = data.results || data
      } catch (error) {
        console.error('Failed to fetch plans:', error)
      } finally {
        this.loading = false
      }
    },
  },
})
