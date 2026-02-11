<template>
  <q-page class="q-pa-lg">
    <div style="max-width: 1200px; margin: 0 auto;">
      <div class="text-center q-mb-xl">
        <h2 class="section-title">Membership Plans</h2>
        <p class="section-subtitle">Choose the perfect plan for your fitness goals</p>
      </div>

      <q-inner-loading :showing="loading" />

      <div class="row q-col-gutter-lg">
        <div v-for="plan in plans" :key="plan.id" class="col-12 col-sm-6 col-md-4">
          <q-card class="plan-card q-pa-lg" :class="{ featured: plan.is_featured }">
            <q-badge v-if="plan.is_featured" color="primary" floating label="POPULAR" />

            <div class="text-h5 text-weight-bold q-mb-sm">{{ plan.name }}</div>
            <p class="text-grey-7">{{ plan.description }}</p>

            <div class="q-my-md">
              <span v-if="plan.discount_price" class="text-grey-5 text-strike q-mr-sm text-h6">₹{{ plan.price }}</span>
              <span class="text-h3 text-weight-bold text-primary">₹{{ plan.effective_price }}</span>
              <div class="text-caption text-grey-6">{{ plan.duration_type }} ({{ plan.duration_days }} days)</div>
            </div>

            <q-separator class="q-my-md" />

            <q-list dense>
              <q-item v-for="feature in plan.features" :key="feature" dense>
                <q-item-section avatar style="min-width: 30px;">
                  <q-icon name="mdi-check-circle" color="positive" size="xs" />
                </q-item-section>
                <q-item-section class="text-body2">{{ feature }}</q-item-section>
              </q-item>
            </q-list>

            <div class="q-mt-md" v-if="plan.includes_trainer">
              <q-chip color="primary" text-color="white" icon="mdi-account-supervisor" dense>
                Personal Trainer Included
              </q-chip>
            </div>

            <q-btn
              unelevated
              :color="plan.is_featured ? 'primary' : 'secondary'"
              label="Get Started"
              class="full-width q-mt-lg"
              to="/register"
            />
          </q-card>
        </div>
      </div>
    </div>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'PlansPage',

  setup() {
    const plans = ref([])
    const loading = ref(true)

    onMounted(async () => {
      try {
        const { data } = await api.get('/plans/plans/')
        plans.value = data.results || data
      } catch (e) {
        console.error(e)
      } finally {
        loading.value = false
      }
    })

    return { plans, loading }
  },
})
</script>
