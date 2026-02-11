<template>
  <q-layout view="hHh Lpr lff">
    <q-header class="bg-dark">
      <q-toolbar>
        <q-btn flat dense round icon="menu" @click="drawer = !drawer" />
        <q-toolbar-title>
          <span class="text-weight-bold">OXYGEN</span>
          <span class="text-primary"> Admin Dashboard</span>
        </q-toolbar-title>
        <q-space />
        <q-btn flat icon="mdi-bell">
          <q-badge color="negative" floating>3</q-badge>
        </q-btn>
        <q-btn flat round>
          <q-avatar size="36px" color="primary" text-color="white">
            {{ authStore.user?.first_name?.charAt(0) || 'A' }}
          </q-avatar>
          <q-menu>
            <q-list style="min-width: 200px">
              <q-item>
                <q-item-section>
                  <q-item-label>{{ authStore.fullName }}</q-item-label>
                  <q-item-label caption>{{ authStore.user?.role }}</q-item-label>
                </q-item-section>
              </q-item>
              <q-separator />
              <q-item clickable v-close-popup @click="handleLogout">
                <q-item-section avatar><q-icon name="logout" color="negative" /></q-item-section>
                <q-item-section class="text-negative">Logout</q-item-section>
              </q-item>
            </q-list>
          </q-menu>
        </q-btn>
      </q-toolbar>
    </q-header>

    <q-drawer v-model="drawer" bordered class="bg-dark" :width="280">
      <q-list>
        <q-item class="q-py-md">
          <q-item-section avatar>
            <q-icon name="mdi-dumbbell" color="primary" size="md" />
          </q-item-section>
          <q-item-section>
            <q-item-label class="text-h6 text-white">Admin CRM</q-item-label>
          </q-item-section>
        </q-item>

        <q-separator dark />

        <q-item-label header class="text-grey-5">MAIN</q-item-label>

        <q-item clickable v-ripple to="/admin" exact active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="dashboard" /></q-item-section>
          <q-item-section>Dashboard</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/admin/members" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-account-group" /></q-item-section>
          <q-item-section>Members</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/admin/trainers" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-account-supervisor" /></q-item-section>
          <q-item-section>Trainers</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/admin/plans" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-card-account-details" /></q-item-section>
          <q-item-section>Plans</q-item-section>
        </q-item>

        <q-item-label header class="text-grey-5">OPERATIONS</q-item-label>

        <q-item clickable v-ripple to="/admin/bookings" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-calendar-check" /></q-item-section>
          <q-item-section>Bookings</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/admin/attendance" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-check-decagram" /></q-item-section>
          <q-item-section>Attendance</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/admin/payments" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-cash-register" /></q-item-section>
          <q-item-section>Payments</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/admin/enquiries" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-comment-question" /></q-item-section>
          <q-item-section>Enquiries</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/admin/gallery" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-image-multiple" /></q-item-section>
          <q-item-section>Gallery</q-item-section>
        </q-item>

        <q-item-label header class="text-grey-5">ANALYTICS</q-item-label>

        <q-item clickable v-ripple to="/admin/analytics" active-class="text-primary bg-dark">
          <q-item-section avatar><q-icon name="mdi-chart-bar" /></q-item-section>
          <q-item-section>Analytics & Reports</q-item-section>
        </q-item>

        <q-separator dark class="q-my-sm" />

        <q-item clickable v-ripple to="/">
          <q-item-section avatar><q-icon name="mdi-web" /></q-item-section>
          <q-item-section>View Website</q-item-section>
        </q-item>
      </q-list>
    </q-drawer>

    <q-page-container>
      <router-view />
    </q-page-container>
  </q-layout>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

export default defineComponent({
  name: 'AdminLayout',

  setup() {
    const drawer = ref(true)
    const router = useRouter()
    const authStore = useAuthStore()

    onMounted(async () => {
      if (!authStore.user) {
        await authStore.fetchProfile()
      }
    })

    const handleLogout = () => {
      authStore.logout()
      router.push('/login')
    }

    return { drawer, authStore, handleLogout }
  },
})
</script>
