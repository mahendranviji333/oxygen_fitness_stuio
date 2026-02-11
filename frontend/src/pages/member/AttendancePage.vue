<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Attendance History</div>

    <q-table
      :rows="attendances"
      :columns="columns"
      row-key="id"
      :loading="loading"
      flat bordered
    >
      <template v-slot:body-cell-duration="props">
        <q-td :props="props">
          {{ props.row.duration_minutes ? `${props.row.duration_minutes} min` : 'In Progress' }}
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'MemberAttendance',

  setup() {
    const attendances = ref([])
    const loading = ref(true)

    const columns = [
      { name: 'date', label: 'Check In', field: 'check_in', sortable: true, align: 'left' },
      { name: 'checkout', label: 'Check Out', field: 'check_out', align: 'left' },
      { name: 'duration', label: 'Duration', field: 'duration_minutes', align: 'center' },
    ]

    onMounted(async () => {
      try {
        const { data } = await api.get('/attendance/')
        attendances.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return { attendances, columns, loading }
  },
})
</script>
