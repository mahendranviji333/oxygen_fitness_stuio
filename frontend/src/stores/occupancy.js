import { defineStore } from 'pinia'
import { api } from '../boot/axios'

export const useOccupancyStore = defineStore('occupancy', {
  state: () => ({
    currentOccupancy: 0,
    maxCapacity: 100,
    occupancyPercent: 0,
    loading: false,
  }),

  getters: {
    occupancyColor: (state) => {
      if (state.occupancyPercent < 40) return 'positive'
      if (state.occupancyPercent < 70) return 'warning'
      return 'negative'
    },
    occupancyLabel: (state) => {
      if (state.occupancyPercent < 40) return 'Low'
      if (state.occupancyPercent < 70) return 'Moderate'
      return 'High'
    },
  },

  actions: {
    async fetchOccupancy() {
      try {
        const { data } = await api.get('/attendance/occupancy/')
        this.currentOccupancy = data.current_occupancy
        this.maxCapacity = data.max_capacity
        this.occupancyPercent = data.occupancy_percent
      } catch (error) {
        console.error('Failed to fetch occupancy:', error)
      }
    },

    startPolling() {
      this.fetchOccupancy()
      this._interval = setInterval(() => this.fetchOccupancy(), 30000) // 30 seconds
    },

    stopPolling() {
      if (this._interval) {
        clearInterval(this._interval)
      }
    },
  },
})
