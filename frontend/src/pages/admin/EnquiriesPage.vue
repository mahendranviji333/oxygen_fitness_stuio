<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Enquiries Management</div>

    <div class="row q-gutter-md q-mb-lg">
      <q-select v-model="statusFilter" :options="statusOptions" outlined dense label="Status" clearable emit-value map-options style="width: 150px;" />
      <q-select v-model="sourceFilter" :options="sourceOptions" outlined dense label="Source" clearable emit-value map-options style="width: 150px;" />
    </div>

    <q-table :rows="filteredEnquiries" :columns="columns" row-key="id" :loading="loading" flat bordered>
      <template v-slot:body-cell-status="props">
        <q-td :props="props">
          <q-badge :color="statusColor(props.row.status)">{{ props.row.status }}</q-badge>
        </q-td>
      </template>
      <template v-slot:body-cell-actions="props">
        <q-td :props="props">
          <q-btn-group flat>
            <q-btn v-if="props.row.status === 'new'" flat dense color="primary" icon="mdi-phone" @click="updateStatus(props.row.id, 'contacted')" />
            <q-btn v-if="props.row.status !== 'converted'" flat dense color="positive" icon="mdi-check" @click="updateStatus(props.row.id, 'converted')" />
          </q-btn-group>
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { defineComponent, ref, computed, onMounted } from 'vue'
import { useQuasar } from 'quasar'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'AdminEnquiries',

  setup() {
    const $q = useQuasar()
    const enquiries = ref([])
    const loading = ref(true)
    const statusFilter = ref(null)
    const sourceFilter = ref(null)

    const statusOptions = [
      { label: 'New', value: 'new' },
      { label: 'Contacted', value: 'contacted' },
      { label: 'Follow Up', value: 'follow_up' },
      { label: 'Converted', value: 'converted' },
      { label: 'Lost', value: 'lost' },
    ]

    const sourceOptions = [
      { label: 'Website', value: 'website' },
      { label: 'Walk In', value: 'walk_in' },
      { label: 'Referral', value: 'referral' },
      { label: 'Social Media', value: 'social_media' },
      { label: 'Phone', value: 'phone' },
    ]

    const columns = [
      { name: 'name', label: 'Name', field: 'name', sortable: true, align: 'left' },
      { name: 'phone', label: 'Phone', field: 'phone', align: 'left' },
      { name: 'email', label: 'Email', field: 'email', align: 'left' },
      { name: 'source', label: 'Source', field: 'source', align: 'center' },
      { name: 'plan', label: 'Interested Plan', field: 'interested_plan_name', align: 'left' },
      { name: 'status', label: 'Status', field: 'status', align: 'center' },
      { name: 'date', label: 'Date', field: 'created_at', sortable: true, align: 'left' },
      { name: 'actions', label: 'Actions', field: 'actions', align: 'center' },
    ]

    const statusColor = (status) => {
      const colors = { new: 'info', contacted: 'primary', follow_up: 'warning', converted: 'positive', lost: 'negative' }
      return colors[status] || 'grey'
    }

    const filteredEnquiries = computed(() => {
      let result = enquiries.value
      if (statusFilter.value) result = result.filter(e => e.status === statusFilter.value)
      if (sourceFilter.value) result = result.filter(e => e.source === sourceFilter.value)
      return result
    })

    const updateStatus = async (id, newStatus) => {
      try {
        await api.patch(`/enquiries/${id}/`, { status: newStatus })
        const idx = enquiries.value.findIndex(e => e.id === id)
        if (idx >= 0) enquiries.value[idx].status = newStatus
        $q.notify({ type: 'positive', message: 'Enquiry updated' })
      } catch (e) {
        $q.notify({ type: 'negative', message: 'Update failed' })
      }
    }

    onMounted(async () => {
      try {
        const { data } = await api.get('/enquiries/')
        enquiries.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return {
      enquiries, columns, loading, statusFilter, sourceFilter,
      statusOptions, sourceOptions, statusColor, filteredEnquiries, updateStatus,
    }
  },
})
</script>
