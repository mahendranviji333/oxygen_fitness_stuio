<template>
  <q-page class="q-pa-lg">
    <div style="max-width: 1200px; margin: 0 auto;">
      <div class="text-center q-mb-xl">
        <h2 class="section-title">Our Expert Trainers</h2>
        <p class="section-subtitle">Meet the professionals who will guide your fitness journey</p>
      </div>

      <div class="row q-col-gutter-lg">
        <div v-for="trainer in trainers" :key="trainer.id" class="col-12 col-sm-6 col-md-4">
          <q-card class="trainer-card">
            <q-img
              :src="trainer.photo || 'https://via.placeholder.com/400x300?text=Trainer'"
              :ratio="4/3"
            >
              <div class="absolute-bottom text-h6">{{ trainer.name }}</div>
            </q-img>

            <q-card-section>
              <q-chip color="primary" text-color="white" dense>
                {{ trainer.specialization }}
              </q-chip>

              <p class="q-mt-sm text-grey-7">{{ trainer.bio }}</p>

              <div class="row items-center q-mt-sm">
                <q-icon name="mdi-star" color="warning" class="q-mr-xs" />
                <span class="text-weight-bold">{{ trainer.rating }}</span>
                <q-space />
                <span class="text-grey-6">{{ trainer.experience_years }} years exp.</span>
              </div>
            </q-card-section>

            <q-card-actions>
              <q-btn flat color="primary" label="Book Session" to="/booking" class="full-width" />
            </q-card-actions>
          </q-card>
        </div>
      </div>

      <div v-if="trainers.length === 0 && !loading" class="text-center q-pa-xl text-grey-5">
        <q-icon name="mdi-account-supervisor" size="64px" class="q-mb-md" />
        <div class="text-h6">No trainers available at the moment</div>
      </div>
    </div>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'TrainersPage',

  setup() {
    const trainers = ref([])
    const loading = ref(true)

    onMounted(async () => {
      try {
        const { data } = await api.get('/trainers/public/')
        trainers.value = data.results || data
      } catch (e) {
        console.error(e)
      } finally {
        loading.value = false
      }
    })

    return { trainers, loading }
  },
})
</script>
