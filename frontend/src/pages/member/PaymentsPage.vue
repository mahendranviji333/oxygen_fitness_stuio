<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Payment History</div>

    <q-table
      :rows="payments"
      :columns="columns"
      row-key="id"
      :loading="loading"
      flat bordered
    >
      <template v-slot:body-cell-amount="props">
        <q-td :props="props">
          <span class="text-weight-bold">₹{{ props.row.amount }}</span>
        </q-td>
      </template>
      <template v-slot:body-cell-status="props">
        <q-td :props="props">
          <q-badge :color="props.row.status === 'completed' ? 'positive' : 'warning'">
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
  name: 'MemberPayments',

  setup() {
    const payments = ref([])
    const loading = ref(true)

    const columns = [
      { name: 'receipt', label: 'Receipt #', field: 'receipt_number', align: 'left' },
      { name: 'type', label: 'Type', field: 'payment_type', align: 'left' },
      { name: 'amount', label: 'Amount', field: 'amount', sortable: true, align: 'right' },
      { name: 'method', label: 'Method', field: 'payment_method', align: 'center' },
      { name: 'status', label: 'Status', field: 'status', align: 'center' },
      { name: 'date', label: 'Date', field: 'paid_at', sortable: true, align: 'left' },
    ]

    onMounted(async () => {
      try {
        const { data } = await api.get('/payments/')
        payments.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return { payments, columns, loading }
  },
})
</script>
