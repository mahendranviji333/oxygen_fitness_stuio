import { defineStore } from 'pinia'
import { api } from '../boot/axios'

export const useBookingsStore = defineStore('bookings', {
  state: () => ({
    slots: [],
    bookings: [],
    loading: false,
  }),

  actions: {
    async fetchSlots(date) {
      this.loading = true
      try {
        const params = date ? { date } : {}
        const { data } = await api.get('/bookings/slots/availability/', { params })
        this.slots = data
      } catch (error) {
        console.error('Failed to fetch slots:', error)
      } finally {
        this.loading = false
      }
    },

    async fetchBookings() {
      this.loading = true
      try {
        const { data } = await api.get('/bookings/bookings/')
        this.bookings = data.results || data
      } catch (error) {
        console.error('Failed to fetch bookings:', error)
      } finally {
        this.loading = false
      }
    },

    async createBooking(bookingData) {
      try {
        await api.post('/bookings/bookings/', bookingData)
        return { success: true }
      } catch (error) {
        return {
          success: false,
          error: error.response?.data || 'Booking failed',
        }
      }
    },

    async cancelBooking(id) {
      try {
        await api.post(`/bookings/bookings/${id}/cancel/`)
        return { success: true }
      } catch (error) {
        return { success: false, error: error.response?.data }
      }
    },
  },
})
