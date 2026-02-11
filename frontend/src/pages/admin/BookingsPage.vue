<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Bookings Management</div>

    <div class="row q-gutter-md q-mb-lg">
      <q-input v-model="dateFilter" type="date" outlined dense label="Filter by Date" />
      <q-select v-model="statusFilter" :options="statusOptions" outlined dense label="Status" clearable style="width: 150px;" />
    </div>

    <q-table :rows="bookings" :columns="columns" row-key="id" :loading="loading" flat bordered>
      <template v-slot:body-cell-status="props">
        <q-td :props="props">
          <q-badge :color="statusColor(props.row.status)">{{ props.row.status }}</q-badge>
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'AdminBookings',

  setup() {
    const bookings = ref([])
    const loading = ref(true)
    const dateFilter = ref('')
    const statusFilter = ref(null)
    const statusOptions = ['confirmed', 'checked_in', 'completed', 'cancelled', 'no_show']

    const columns = [
      { name: 'member', label: 'Member', field: 'member_name', align: 'left' },
      { name: 'slot', label: 'Slot', field: 'slot_name', align: 'left' },
      { name: 'time', label: 'Time', field: 'slot_time', align: 'left' },
      { name: 'date', label: 'Date', field: 'date', sortable: true, align: 'left' },
      { name: 'status', label: 'Status', field: 'status', align: 'center' },
    ]

    const statusColor = (status) => {
      const colors = { confirmed: 'positive', cancelled: 'negative', completed: 'info', no_show: 'warning', checked_in: 'primary' }
      return colors[status] || 'grey'
    }

    onMounted(async () => {
      try {
        const { data } = await api.get('/bookings/bookings/')
        bookings.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return { bookings, columns, loading, dateFilter, statusFilter, statusOptions, statusColor }
  },
})
</script>
