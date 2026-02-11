<template>
  <q-page>
    <!-- Hero Section -->
    <section class="hero-section">
      <div class="container q-px-md" style="max-width: 1200px; margin: 0 auto;">
        <div class="row items-center q-col-gutter-xl">
          <div class="col-12 col-md-6">
            <h1 class="hero-title q-mb-md">
              Transform Your Body at
              <span class="text-primary-gradient">Oxygen Fitness</span>
            </h1>
            <p class="hero-subtitle q-mb-lg">
              State-of-the-art equipment, expert trainers, and a motivating atmosphere.
              Your fitness journey starts here.
            </p>
            <div class="row q-gutter-md">
              <q-btn unelevated size="lg" color="primary" label="Join Now" to="/register" />
              <q-btn outline size="lg" color="white" label="View Plans" to="/plans" />
            </div>

            <!-- Live Occupancy -->
            <div class="q-mt-xl">
              <q-card dark class="bg-dark q-pa-md" style="border-radius: 12px; max-width: 300px;">
                <div class="text-caption text-grey-5 q-mb-sm">LIVE GYM OCCUPANCY</div>
                <div class="row items-center q-mb-sm">
                  <q-icon name="mdi-account-group" :color="occupancyStore.occupancyColor" size="sm" class="q-mr-sm" />
                  <span class="text-h5 text-white text-weight-bold">
                    {{ occupancyStore.currentOccupancy }}
                  </span>
                  <span class="text-grey-5 q-ml-xs">/ {{ occupancyStore.maxCapacity }} members</span>
                </div>
                <q-linear-progress
                  :value="occupancyStore.occupancyPercent / 100"
                  :color="occupancyStore.occupancyColor"
                  track-color="grey-8"
                  rounded
                  size="10px"
                />
                <div class="text-caption q-mt-xs" :class="`text-${occupancyStore.occupancyColor}`">
                  {{ occupancyStore.occupancyLabel }} occupancy
                </div>
              </q-card>
            </div>
          </div>
          <div class="col-12 col-md-6 text-center">
            <q-icon name="mdi-dumbbell" size="250px" color="primary" style="opacity: 0.3" />
          </div>
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section class="q-py-xl">
      <div class="container q-px-md" style="max-width: 1200px; margin: 0 auto;">
        <div class="text-center q-mb-xl">
          <h2 class="section-title">Why Choose Oxygen Fitness?</h2>
          <p class="section-subtitle">Everything you need for your fitness journey</p>
        </div>

        <div class="row q-col-gutter-lg">
          <div v-for="feature in features" :key="feature.title" class="col-12 col-sm-6 col-md-4">
            <q-card flat bordered class="q-pa-lg text-center" style="border-radius: 16px; height: 100%;">
              <q-icon :name="feature.icon" color="primary" size="48px" class="q-mb-md" />
              <div class="text-h6 q-mb-sm">{{ feature.title }}</div>
              <p class="text-grey-7">{{ feature.description }}</p>
            </q-card>
          </div>
        </div>
      </div>
    </section>

    <!-- Plans Preview Section -->
    <section class="q-py-xl bg-grey-1">
      <div class="container q-px-md" style="max-width: 1200px; margin: 0 auto;">
        <div class="text-center q-mb-xl">
          <h2 class="section-title">Membership Plans</h2>
          <p class="section-subtitle">Choose the plan that fits your goals</p>
        </div>

        <div class="row q-col-gutter-lg justify-center">
          <div v-for="plan in featuredPlans" :key="plan.id" class="col-12 col-sm-6 col-md-4">
            <q-card class="plan-card q-pa-lg" :class="{ featured: plan.is_featured }">
              <q-badge v-if="plan.is_featured" color="primary" floating label="POPULAR" />
              <q-badge v-if="plan.discount_percent" color="negative" floating style="top: 30px" :label="`${plan.discount_percent}% OFF`" />

              <div class="text-h6 text-weight-bold q-mb-sm">{{ plan.name }}</div>
              <p class="text-grey-7 q-mb-md">{{ plan.description }}</p>

              <div class="q-mb-md">
                <span v-if="plan.discount_price" class="text-grey-5 text-strike q-mr-sm">₹{{ plan.price }}</span>
                <span class="text-h4 text-weight-bold text-primary">₹{{ plan.effective_price }}</span>
                <span class="text-grey-6"> / {{ plan.duration_type }}</span>
              </div>

              <q-list dense>
                <q-item v-for="feature in plan.features" :key="feature" dense>
                  <q-item-section avatar style="min-width: 30px;">
                    <q-icon name="mdi-check-circle" color="positive" size="xs" />
                  </q-item-section>
                  <q-item-section>{{ feature }}</q-item-section>
                </q-item>
              </q-list>

              <q-btn
                unelevated
                color="primary"
                label="Get Started"
                class="full-width q-mt-md"
                to="/register"
              />
            </q-card>
          </div>
        </div>

        <div class="text-center q-mt-lg">
          <q-btn flat color="primary" label="View All Plans →" to="/plans" />
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section class="q-py-xl bg-primary text-white text-center">
      <div class="container q-px-md" style="max-width: 800px; margin: 0 auto;">
        <h2 class="text-h3 text-weight-bold q-mb-md">Ready to Start Your Fitness Journey?</h2>
        <p class="text-h6 text-weight-light q-mb-lg">
          Join Oxygen Fitness today and get a free personal training session!
        </p>
        <div class="row justify-center q-gutter-md">
          <q-btn unelevated size="lg" color="white" text-color="primary" label="Join Now" to="/register" />
          <q-btn outline size="lg" color="white" label="Contact Us" to="/contact" />
        </div>
      </div>
    </section>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { useOccupancyStore } from '../../stores/occupancy'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'HomePage',

  setup() {
    const occupancyStore = useOccupancyStore()
    const featuredPlans = ref([])

    const features = [
      {
        icon: 'mdi-dumbbell',
        title: 'Modern Equipment',
        description: 'World-class gym equipment for all your training needs.',
      },
      {
        icon: 'mdi-account-supervisor',
        title: 'Expert Trainers',
        description: 'Certified personal trainers to guide your fitness journey.',
      },
      {
        icon: 'mdi-calendar-check',
        title: 'Flexible Slots',
        description: 'Book your preferred time slot and train at your convenience.',
      },
      {
        icon: 'mdi-yoga',
        title: 'Group Classes',
        description: 'Yoga, CrossFit, HIIT, Zumba, and more group sessions.',
      },
      {
        icon: 'mdi-shower',
        title: 'Premium Amenities',
        description: 'Locker rooms, showers, steam room, and sauna available.',
      },
      {
        icon: 'mdi-food-apple',
        title: 'Nutrition Guidance',
        description: 'Personalized diet plans from our nutrition experts.',
      },
    ]

    onMounted(async () => {
      try {
        const { data } = await api.get('/plans/plans/')
        const plans = data.results || data
        featuredPlans.value = plans.filter(p => p.is_featured).slice(0, 3)
        if (featuredPlans.value.length === 0) {
          featuredPlans.value = plans.slice(0, 3)
        }
      } catch (e) {
        /* ignore for public page */
      }
    })

    return { occupancyStore, features, featuredPlans }
  },
})
</script>
