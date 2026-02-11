<template>
  <q-page class="q-pa-lg">
    <div class="row items-center q-mb-lg">
      <div class="text-h5 text-weight-bold">Members Management</div>
      <q-space />
      <q-input v-model="search" placeholder="Search members..." outlined dense class="q-mr-md" style="width: 250px;">
        <template v-slot:prepend><q-icon name="search" /></template>
      </q-input>
    </div>

    <q-table
      :rows="members"
      :columns="columns"
      row-key="id"
      :loading="loading"
      :filter="search"
      flat bordered
    >
      <template v-slot:body-cell-status="props">
        <q-td :props="props">
          <q-badge :color="props.row.status === 'active' ? 'positive' : 'negative'">
            {{ props.row.status }}
          </q-badge>
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'AdminMembers',

  setup() {
    const members = ref([])
    const loading = ref(true)
    const search = ref('')

    const columns = [
      { name: 'member_id', label: 'Member ID', field: 'member_id', sortable: true, align: 'left' },
      { name: 'name', label: 'Name', field: 'full_name', sortable: true, align: 'left' },
      { name: 'email', label: 'Email', field: 'email', align: 'left' },
      { name: 'phone', label: 'Phone', field: 'phone', align: 'left' },
      { name: 'status', label: 'Status', field: 'status', align: 'center' },
      { name: 'joined', label: 'Joined', field: 'joined_date', sortable: true, align: 'left' },
      { name: 'expiry', label: 'Membership Expiry', field: 'membership_expiry', align: 'left' },
    ]

    onMounted(async () => {
      try {
        const { data } = await api.get('/members/')
        members.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return { members, columns, loading, search }
  },
})
</script>
