<template>
  <q-page class="q-pa-lg">
    <div style="max-width: 900px; margin: 0 auto;">
      <div class="text-center q-mb-xl">
        <h2 class="section-title">Book a Slot</h2>
        <p class="section-subtitle">Choose your preferred date and time to work out</p>
      </div>

      <!-- Date Picker -->
      <q-card class="q-pa-md q-mb-lg" style="border-radius: 12px;">
        <div class="text-h6 q-mb-md">Select Date</div>
        <q-date
          v-model="selectedDate"
          minimal
          :options="dateOptions"
          @update:model-value="fetchSlots"
          color="primary"
          class="full-width"
        />
      </q-card>

      <!-- Available Slots -->
      <q-card class="q-pa-md" style="border-radius: 12px;">
        <div class="text-h6 q-mb-md">
          Available Slots for {{ selectedDate || 'today' }}
        </div>

        <q-inner-loading :showing="loading" />

        <div class="row q-col-gutter-md">
          <div v-for="slot in slots" :key="slot.id" class="col-12 col-sm-6 col-md-4">
            <q-card
              flat
              bordered
              class="q-pa-md cursor-pointer"
              :class="{ 'bg-primary text-white': selectedSlot === slot.id }"
              style="border-radius: 12px;"
              @click="selectSlot(slot)"
            >
              <div class="text-subtitle1 text-weight-bold">{{ slot.name }}</div>
              <div class="text-caption">
                {{ slot.start_time }} - {{ slot.end_time }}
              </div>
              <div class="q-mt-sm">
                <q-badge
                  :color="slot.available_spots > 10 ? 'positive' : slot.available_spots > 0 ? 'warning' : 'negative'"
                >
                  {{ slot.available_spots }} spots available
                </q-badge>
              </div>
            </q-card>
          </div>
        </div>

        <div v-if="selectedSlot" class="q-mt-lg">
          <q-btn
            unelevated
            color="primary"
            label="Confirm Booking"
            size="lg"
            class="full-width"
            :loading="booking"
            @click="confirmBooking"
          />
          <div class="text-caption text-grey-6 text-center q-mt-sm">
            You need to be logged in to book a slot
          </div>
        </div>
      </q-card>
    </div>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useQuasar } from 'quasar'
import { api } from '../../boot/axios'
import { useAuthStore } from '../../stores/auth'

export default defineComponent({
  name: 'BookingPage',

  setup() {
    const $q = useQuasar()
    const router = useRouter()
    const authStore = useAuthStore()
    const selectedDate = ref(new Date().toISOString().split('T')[0].replace(/-/g, '/'))
    const slots = ref([])
    const selectedSlot = ref(null)
    const loading = ref(false)
    const booking = ref(false)

    const dateOptions = (date) => {
      return date >= new Date().toISOString().split('T')[0].replace(/-/g, '/')
    }

    const fetchSlots = async () => {
      loading.value = true
      try {
        const dateStr = selectedDate.value?.replace(/\//g, '-')
        const { data } = await api.get('/bookings/slots/availability/', {
          params: { date: dateStr },
        })
        slots.value = data
      } catch (e) {
        console.error(e)
      } finally {
        loading.value = false
      }
    }

    const selectSlot = (slot) => {
      if (slot.available_spots > 0) {
        selectedSlot.value = selectedSlot.value === slot.id ? null : slot.id
      }
    }

    const confirmBooking = async () => {
      if (!authStore.isAuthenticated) {
        $q.notify({ type: 'warning', message: 'Please login to book a slot' })
        router.push({ name: 'login', query: { redirect: '/booking' } })
        return
      }

      booking.value = true
      try {
        const dateStr = selectedDate.value?.replace(/\//g, '-')
        await api.post('/bookings/bookings/', {
          slot: selectedSlot.value,
          date: dateStr,
        })
        $q.notify({ type: 'positive', message: 'Slot booked successfully!' })
        selectedSlot.value = null
        fetchSlots()
      } catch (error) {
        const msg = error.response?.data?.detail || error.response?.data?.[0] || 'Booking failed'
        $q.notify({ type: 'negative', message: msg })
      } finally {
        booking.value = false
      }
    }

    onMounted(fetchSlots)

    return {
      selectedDate, slots, selectedSlot, loading, booking,
      dateOptions, fetchSlots, selectSlot, confirmBooking,
    }
  },
})
</script>
