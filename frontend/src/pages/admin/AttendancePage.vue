<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Attendance Tracking</div>

    <!-- Quick Actions -->
    <div class="row q-gutter-md q-mb-lg">
      <q-card class="q-pa-md stat-card col">
        <q-icon name="mdi-account-group" color="primary" size="md" />
        <div class="stat-value">{{ occupancy.current_occupancy }}</div>
        <div class="stat-label">Currently Inside</div>
      </q-card>
      <q-card class="q-pa-md stat-card col">
        <q-icon name="mdi-login" color="positive" size="md" />
        <div class="stat-value text-positive">{{ todayCheckIns }}</div>
        <div class="stat-label">Today's Check-ins</div>
      </q-card>
    </div>

    <q-table :rows="attendances" :columns="columns" row-key="id" :loading="loading" flat bordered>
      <template v-slot:body-cell-duration="props">
        <q-td :props="props">
          {{ props.row.duration_minutes ? `${props.row.duration_minutes} min` : 'Still Inside' }}
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'AdminAttendance',

  setup() {
    const attendances = ref([])
    const loading = ref(true)
    const occupancy = ref({ current_occupancy: 0, max_capacity: 100 })
    const todayCheckIns = ref(0)

    const columns = [
      { name: 'member', label: 'Member', field: 'member_name', align: 'left' },
      { name: 'memberId', label: 'Member ID', field: 'member_id', align: 'left' },
      { name: 'checkin', label: 'Check In', field: 'check_in', sortable: true, align: 'left' },
      { name: 'checkout', label: 'Check Out', field: 'check_out', align: 'left' },
      { name: 'duration', label: 'Duration', field: 'duration_minutes', align: 'center' },
    ]

    onMounted(async () => {
      try {
        const [attRes, occRes] = await Promise.all([
          api.get('/attendance/'),
          api.get('/attendance/occupancy/'),
        ])
        attendances.value = attRes.data.results || attRes.data
        occupancy.value = occRes.data
        todayCheckIns.value = attendances.value.length
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return { attendances, columns, loading, occupancy, todayCheckIns }
  },
})
</script>
