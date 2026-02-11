<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-md">
      <q-icon name="fingerprint" class="q-mr-sm" />
      Attendance
    </div>

    <!-- Clock In / Clock Out Card -->
    <q-card flat bordered class="q-mb-lg">
      <q-card-section>
        <div class="row items-center q-gutter-md">
          <!-- Status Indicator -->
          <div class="col-12 col-sm-auto">
            <q-chip
              :color="isCheckedIn ? 'green' : 'grey-5'"
              text-color="white"
              :icon="isCheckedIn ? 'radio_button_checked' : 'radio_button_unchecked'"
              size="lg"
            >
              {{ isCheckedIn ? 'Checked In' : 'Not Checked In' }}
            </q-chip>
          </div>

          <!-- Active session timer -->
          <div v-if="isCheckedIn && activeSession" class="col-12 col-sm-auto">
            <div class="text-caption text-grey-7">Session started</div>
            <div class="text-subtitle1 text-weight-medium">
              {{ formatDateTime(activeSession.check_in) }}
            </div>
            <div class="text-caption text-primary">
              <q-icon name="timer" size="xs" class="q-mr-xs" />
              {{ elapsedTime }}
            </div>
          </div>

          <q-space />

          <!-- Action Buttons -->
          <div class="col-12 col-sm-auto">
            <q-btn
              v-if="!isCheckedIn"
              color="primary"
              icon="login"
              label="Clock In"
              size="lg"
              :loading="actionLoading"
              @click="clockIn"
              class="full-width"
              unelevated
            />
            <q-btn
              v-else
              color="red-6"
              icon="logout"
              label="Clock Out"
              size="lg"
              :loading="actionLoading"
              @click="clockOut"
              class="full-width"
              unelevated
            />
          </div>
        </div>
      </q-card-section>
    </q-card>

    <!-- Gym Occupancy -->
    <q-card flat bordered class="q-mb-lg">
      <q-card-section horizontal>
        <q-card-section class="col">
          <div class="text-subtitle2 text-grey-7">Current Gym Occupancy</div>
          <div class="text-h6">
            {{ occupancy.current_occupancy }} / {{ occupancy.max_capacity }}
          </div>
          <q-linear-progress
            :value="(occupancy.occupancy_percent || 0) / 100"
            :color="occupancy.occupancy_percent > 80 ? 'red' : occupancy.occupancy_percent > 50 ? 'orange' : 'primary'"
            size="10px"
            rounded
            class="q-mt-sm"
          />
          <div class="text-caption text-grey q-mt-xs">
            {{ occupancy.occupancy_percent }}% full
          </div>
        </q-card-section>
      </q-card-section>
    </q-card>

    <!-- Attendance History -->
    <div class="text-h6 text-weight-bold q-mb-sm">
      <q-icon name="history" class="q-mr-sm" />
      Attendance History
    </div>
    <q-table
      :rows="attendances"
      :columns="columns"
      row-key="id"
      :loading="loading"
      flat bordered
      :pagination="{ rowsPerPage: 10 }"
    >
      <template v-slot:body-cell-check_in="props">
        <q-td :props="props">
          {{ formatDateTime(props.row.check_in) }}
        </q-td>
      </template>
      <template v-slot:body-cell-check_out="props">
        <q-td :props="props">
          <template v-if="props.row.check_out">
            {{ formatDateTime(props.row.check_out) }}
          </template>
          <q-badge v-else color="green" label="Active" />
        </q-td>
      </template>
      <template v-slot:body-cell-duration="props">
        <q-td :props="props">
          {{ props.row.duration_minutes ? `${props.row.duration_minutes} min` : '—' }}
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { defineComponent, ref, computed, onMounted, onUnmounted } from 'vue'
import { useQuasar } from 'quasar'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'MemberAttendance',

  setup() {
    const $q = useQuasar()
    const attendances = ref([])
    const loading = ref(true)
    const actionLoading = ref(false)
    const activeSession = ref(null)
    const occupancy = ref({ current_occupancy: 0, max_capacity: 100, occupancy_percent: 0 })
    const now = ref(Date.now())
    let timer = null

    const isCheckedIn = computed(() => !!activeSession.value)

    const elapsedTime = computed(() => {
      if (!activeSession.value) return ''
      const start = new Date(activeSession.value.check_in).getTime()
      const diff = Math.floor((now.value - start) / 1000)
      const hrs = Math.floor(diff / 3600)
      const mins = Math.floor((diff % 3600) / 60)
      const secs = diff % 60
      return `${hrs.toString().padStart(2, '0')}:${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
    })

    const columns = [
      { name: 'check_in', label: 'Check In', field: 'check_in', sortable: true, align: 'left' },
      { name: 'check_out', label: 'Check Out', field: 'check_out', align: 'left' },
      { name: 'duration', label: 'Duration', field: 'duration_minutes', align: 'center' },
    ]

    function formatDateTime(dt) {
      if (!dt) return '—'
      return new Date(dt).toLocaleString('en-IN', {
        day: '2-digit', month: 'short', year: 'numeric',
        hour: '2-digit', minute: '2-digit',
      })
    }

    async function fetchAttendances() {
      try {
        const { data } = await api.get('/attendance/')
        const records = data.results || data
        attendances.value = records

        // Detect active session (check_in exists, check_out is null)
        activeSession.value = records.find(r => r.check_in && !r.check_out) || null
      } catch (e) {
        console.error(e)
      } finally {
        loading.value = false
      }
    }

    async function fetchOccupancy() {
      try {
        const { data } = await api.get('/attendance/occupancy/')
        occupancy.value = data
      } catch (e) {
        console.error(e)
      }
    }

    async function clockIn() {
      actionLoading.value = true
      try {
        await api.post('/attendance/check_in/')
        $q.notify({ type: 'positive', message: 'Clocked In! Enjoy your workout 💪' })
        await fetchAttendances()
        await fetchOccupancy()
      } catch (e) {
        const msg = e.response?.data?.error || e.response?.data?.detail || 'Clock-in failed'
        $q.notify({ type: 'negative', message: msg })
      } finally {
        actionLoading.value = false
      }
    }

    async function clockOut() {
      actionLoading.value = true
      try {
        await api.post('/attendance/check_out/')
        $q.notify({ type: 'positive', message: 'Clocked Out! Great session 🎉' })
        await fetchAttendances()
        await fetchOccupancy()
      } catch (e) {
        const msg = e.response?.data?.error || e.response?.data?.detail || 'Clock-out failed'
        $q.notify({ type: 'negative', message: msg })
      } finally {
        actionLoading.value = false
      }
    }

    onMounted(() => {
      fetchAttendances()
      fetchOccupancy()
      // Update elapsed timer every second
      timer = setInterval(() => { now.value = Date.now() }, 1000)
    })

    onUnmounted(() => {
      if (timer) clearInterval(timer)
    })

    return {
      attendances, columns, loading, actionLoading,
      isCheckedIn, activeSession, elapsedTime,
      occupancy, clockIn, clockOut, formatDateTime,
    }
  },
})
</script>
