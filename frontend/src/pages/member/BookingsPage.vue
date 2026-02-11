<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">My Bookings</div>

    <q-btn unelevated color="primary" icon="add" label="Book New Slot" to="/booking" class="q-mb-lg" />

    <q-table
      :rows="bookings"
      :columns="columns"
      row-key="id"
      :loading="loading"
      flat bordered
    >
      <template v-slot:body-cell-status="props">
        <q-td :props="props">
          <q-badge :color="statusColor(props.row.status)">
            {{ props.row.status }}
          </q-badge>
        </q-td>
      </template>
      <template v-slot:body-cell-actions="props">
        <q-td :props="props">
          <q-btn
            v-if="props.row.status === 'confirmed'"
            flat dense
            color="negative"
            label="Cancel"
            @click="cancelBooking(props.row.id)"
          />
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { useQuasar } from 'quasar'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'MemberBookings',

  setup() {
    const $q = useQuasar()
    const bookings = ref([])
    const loading = ref(true)

    const columns = [
      { name: 'date', label: 'Date', field: 'date', sortable: true, align: 'left' },
      { name: 'slot', label: 'Slot', field: 'slot_name', align: 'left' },
      { name: 'time', label: 'Time', field: 'slot_time', align: 'left' },
      { name: 'status', label: 'Status', field: 'status', align: 'center' },
      { name: 'actions', label: 'Actions', field: 'actions', align: 'center' },
    ]

    const statusColor = (status) => {
      const colors = { confirmed: 'positive', cancelled: 'negative', completed: 'info', no_show: 'warning', checked_in: 'primary' }
      return colors[status] || 'grey'
    }

    const fetchBookings = async () => {
      try {
        const { data } = await api.get('/bookings/bookings/')
        bookings.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    }

    const cancelBooking = async (id) => {
      try {
        await api.post(`/bookings/bookings/${id}/cancel/`)
        $q.notify({ type: 'positive', message: 'Booking cancelled' })
        fetchBookings()
      } catch (e) {
        $q.notify({ type: 'negative', message: 'Failed to cancel' })
      }
    }

    onMounted(fetchBookings)
    return { bookings, columns, loading, statusColor, cancelBooking }
  },
})
</script>
