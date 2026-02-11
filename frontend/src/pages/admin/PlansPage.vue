<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Membership Plans Management</div>

    <q-table :rows="plans" :columns="columns" row-key="id" :loading="loading" flat bordered>
      <template v-slot:body-cell-price="props">
        <q-td :props="props">
          <span v-if="props.row.discount_price" class="text-strike text-grey q-mr-sm">₹{{ props.row.price }}</span>
          <span class="text-weight-bold text-primary">₹{{ props.row.effective_price }}</span>
        </q-td>
      </template>
      <template v-slot:body-cell-featured="props">
        <q-td :props="props">
          <q-icon v-if="props.row.is_featured" name="mdi-star" color="warning" />
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'AdminPlans',

  setup() {
    const plans = ref([])
    const loading = ref(true)

    const columns = [
      { name: 'name', label: 'Plan', field: 'name', align: 'left' },
      { name: 'duration', label: 'Duration', field: 'duration_type', align: 'center' },
      { name: 'days', label: 'Days', field: 'duration_days', align: 'center' },
      { name: 'price', label: 'Price', field: 'effective_price', sortable: true, align: 'right' },
      { name: 'featured', label: 'Featured', field: 'is_featured', align: 'center' },
    ]

    onMounted(async () => {
      try {
        const { data } = await api.get('/plans/plans/')
        plans.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return { plans, columns, loading }
  },
})
</script>
