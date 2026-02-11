<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Gallery Management</div>

    <q-btn unelevated color="primary" icon="add" label="Add Image" class="q-mb-lg" @click="showAddDialog = true" />

    <q-table :rows="images" :columns="columns" row-key="id" :loading="loading" flat bordered>
      <template v-slot:body-cell-image="props">
        <q-td :props="props">
          <q-img :src="props.row.image" style="width: 60px; height: 40px;" fit="cover" />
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
  name: 'AdminGallery',

  setup() {
    const images = ref([])
    const loading = ref(true)
    const showAddDialog = ref(false)

    const columns = [
      { name: 'image', label: 'Image', field: 'image', align: 'center' },
      { name: 'title', label: 'Title', field: 'title', align: 'left' },
      { name: 'category', label: 'Category', field: 'category_name', align: 'left' },
      { name: 'featured', label: 'Featured', field: 'is_featured', align: 'center' },
    ]

    onMounted(async () => {
      try {
        const { data } = await api.get('/gallery/images/')
        images.value = data.results || data
      } catch (e) { console.error(e) } finally { loading.value = false }
    })

    return { images, columns, loading, showAddDialog }
  },
})
</script>
