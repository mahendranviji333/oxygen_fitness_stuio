<template>
  <q-layout view="hHh Lpr lff">
    <!-- Header -->
    <q-header class="bg-secondary">
      <q-toolbar class="q-px-md">
        <q-btn flat dense round icon="menu" class="lt-md" @click="drawer = !drawer" />

        <q-toolbar-title class="cursor-pointer" @click="$router.push('/')">
          <q-icon name="mdi-dumbbell" size="sm" color="primary" class="q-mr-sm" />
          <span class="text-weight-bold">OXYGEN</span>
          <span class="text-primary text-weight-light"> FITNESS</span>
        </q-toolbar-title>

        <!-- Desktop Nav -->
        <div class="gt-sm row items-center q-gutter-md">
          <q-btn flat label="Home" to="/" />
          <q-btn flat label="Plans" to="/plans" />
          <q-btn flat label="Trainers" to="/trainers" />
          <q-btn flat label="Gallery" to="/gallery" />
          <q-btn flat label="Book Slot" to="/booking" />
          <q-btn flat label="Enquiry" to="/enquiry" />
          <q-btn flat label="Contact" to="/contact" />

          <!-- Live Occupancy Badge -->
          <q-chip
            :color="occupancyStore.occupancyColor"
            text-color="white"
            icon="mdi-account-group"
            dense
          >
            {{ occupancyStore.currentOccupancy }} / {{ occupancyStore.maxCapacity }}
          </q-chip>

          <template v-if="authStore.isAuthenticated">
            <q-btn
              flat
              :label="authStore.user?.role === 'admin' ? 'Dashboard' : 'My Account'"
              :to="authStore.isAdmin ? '/admin' : '/member'"
              color="primary"
            />
            <q-btn flat icon="logout" @click="handleLogout" />
          </template>
          <template v-else>
            <q-btn outline label="Login" to="/login" color="primary" />
            <q-btn unelevated label="Join Now" to="/register" color="primary" />
          </template>
        </div>
      </q-toolbar>
    </q-header>

    <!-- Mobile Drawer -->
    <q-drawer v-model="drawer" bordered class="bg-secondary" :width="280" behavior="mobile">
      <q-list>
        <q-item-label header class="text-white text-h6 q-py-md">
          <q-icon name="mdi-dumbbell" color="primary" class="q-mr-sm" />
          OXYGEN FITNESS
        </q-item-label>

        <q-separator dark />

        <q-item clickable v-ripple to="/" exact active-class="text-primary">
          <q-item-section avatar><q-icon name="home" color="white" /></q-item-section>
          <q-item-section class="text-white">Home</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/plans" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-card-account-details" color="white" /></q-item-section>
          <q-item-section class="text-white">Plans</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/trainers" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-account-supervisor" color="white" /></q-item-section>
          <q-item-section class="text-white">Trainers</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/gallery" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-image-multiple" color="white" /></q-item-section>
          <q-item-section class="text-white">Gallery</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/booking" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-calendar-check" color="white" /></q-item-section>
          <q-item-section class="text-white">Book Slot</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/enquiry" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-help-circle" color="white" /></q-item-section>
          <q-item-section class="text-white">Enquiry</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/contact" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-map-marker" color="white" /></q-item-section>
          <q-item-section class="text-white">Contact</q-item-section>
        </q-item>

        <q-separator dark class="q-my-sm" />

        <template v-if="authStore.isAuthenticated">
          <q-item clickable v-ripple :to="authStore.isAdmin ? '/admin' : '/member'">
            <q-item-section avatar><q-icon name="dashboard" color="primary" /></q-item-section>
            <q-item-section class="text-primary">Dashboard</q-item-section>
          </q-item>
          <q-item clickable v-ripple @click="handleLogout">
            <q-item-section avatar><q-icon name="logout" color="negative" /></q-item-section>
            <q-item-section class="text-negative">Logout</q-item-section>
          </q-item>
        </template>
        <template v-else>
          <q-item clickable v-ripple to="/login">
            <q-item-section avatar><q-icon name="login" color="primary" /></q-item-section>
            <q-item-section class="text-primary">Login</q-item-section>
          </q-item>
          <q-item clickable v-ripple to="/register">
            <q-item-section avatar><q-icon name="person_add" color="primary" /></q-item-section>
            <q-item-section class="text-primary">Join Now</q-item-section>
          </q-item>
        </template>
      </q-list>
    </q-drawer>

    <!-- Page Content -->
    <q-page-container>
      <router-view />
    </q-page-container>

    <!-- Footer -->
    <q-footer class="bg-secondary q-pa-lg">
      <div class="row q-col-gutter-lg">
        <div class="col-12 col-md-4">
          <div class="text-h6 text-primary q-mb-sm">
            <q-icon name="mdi-dumbbell" class="q-mr-xs" />
            OXYGEN FITNESS STUDIO
          </div>
          <p class="text-grey-5">
            Transform your body, transform your life. Join our state-of-the-art
            fitness studio and start your journey to a healthier you.
          </p>
        </div>
        <div class="col-12 col-md-4">
          <div class="text-h6 q-mb-sm">Quick Links</div>
          <div class="column q-gutter-xs">
            <router-link to="/plans" class="text-grey-5 text-no-decoration">Membership Plans</router-link>
            <router-link to="/trainers" class="text-grey-5 text-no-decoration">Our Trainers</router-link>
            <router-link to="/gallery" class="text-grey-5 text-no-decoration">Gallery</router-link>
            <router-link to="/enquiry" class="text-grey-5 text-no-decoration">Enquiry</router-link>
          </div>
        </div>
        <div class="col-12 col-md-4">
          <div class="text-h6 q-mb-sm">Contact Info</div>
          <div class="text-grey-5">
            <p><q-icon name="mdi-map-marker" class="q-mr-xs" /> 123 Fitness Street, Chennai</p>
            <p><q-icon name="mdi-phone" class="q-mr-xs" /> +91 98765 43210</p>
            <p><q-icon name="mdi-email" class="q-mr-xs" /> info@oxygenfitness.com</p>
            <p><q-icon name="mdi-clock" class="q-mr-xs" /> Mon-Sat: 5:00 AM - 11:00 PM</p>
          </div>
        </div>
      </div>
      <q-separator dark class="q-my-md" />
      <div class="text-center text-grey-6 text-caption">
        © {{ new Date().getFullYear() }} Oxygen Fitness Studio. All rights reserved.
      </div>
    </q-footer>
  </q-layout>
</template>

<script>
import { defineComponent, ref, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useOccupancyStore } from '../stores/occupancy'

export default defineComponent({
  name: 'PublicLayout',

  setup() {
    const drawer = ref(false)
    const router = useRouter()
    const authStore = useAuthStore()
    const occupancyStore = useOccupancyStore()

    onMounted(() => {
      occupancyStore.startPolling()
      if (authStore.isAuthenticated && !authStore.user) {
        authStore.fetchProfile()
      }
    })

    onUnmounted(() => {
      occupancyStore.stopPolling()
    })

    const handleLogout = () => {
      authStore.logout()
      router.push('/')
    }

    return {
      drawer,
      authStore,
      occupancyStore,
      handleLogout,
    }
  },
})
</script>
