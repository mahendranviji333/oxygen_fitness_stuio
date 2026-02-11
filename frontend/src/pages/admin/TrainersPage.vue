<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Trainers Management</div>

    <q-table :rows="trainers" :columns="columns" row-key="id" :loading="loading" flat bordered>
      <template v-slot:body-cell-rating="props">
        <q-td :props="props">
          <q-icon name="mdi-star" color="warning" /> {{ props.row.rating }}
        </q-td>
      </template>
      <template v-slot:body-cell-available="props">
        <q-td :props="props">
          <q-badge :color="props.row.is_available ? 'positive' : 'negative'">
            {{ props.row.is_available ? 'Available' : 'Unavailable' }}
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
  name: 'AdminTrainers',

  setup() {
    const trainers = ref([])
    const loading = ref(true)

    const columns = [
      { name: 'name', label: 'Name', field: 'name', align: 'left' },
      { name: 'specialization', label: 'Specialization', field: 'specialization', align: 'left' },
      { name: 'experience', label: 'Experience', field: 'experience_years', align: 'center' },
      { name: 'rating', label: 'Rating', field: 'rating', sortable: true, align: 'center' },
      { name: 'available', label: 'Status', field: 'is_available', align: 'center' },
    ]

    onMounted(async () => {
      try {
        const { data } = await api.get('/trainers/')
        trainers.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return { trainers, columns, loading }
  },
})
</script>
