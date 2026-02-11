<template>
  <q-layout view="hHh Lpr lff">
    <q-header class="bg-secondary">
      <q-toolbar>
        <q-btn flat dense round icon="menu" @click="drawer = !drawer" />
        <q-toolbar-title>
          <span class="text-weight-bold">OXYGEN</span>
          <span class="text-primary"> Member Portal</span>
        </q-toolbar-title>
        <q-btn flat icon="mdi-bell" @click="showNotifications = true">
          <q-badge v-if="unreadCount > 0" color="negative" floating>{{ unreadCount }}</q-badge>
        </q-btn>
        <q-btn flat round>
          <q-avatar size="36px" color="primary" text-color="white">
            {{ authStore.user?.first_name?.charAt(0) || 'M' }}
          </q-avatar>
          <q-menu>
            <q-list style="min-width: 200px">
              <q-item clickable v-close-popup to="/member/profile">
                <q-item-section avatar><q-icon name="person" /></q-item-section>
                <q-item-section>Profile</q-item-section>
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

    <q-drawer v-model="drawer" bordered class="bg-dark" :width="260">
      <q-list>
        <q-item-label header class="text-grey-5">MEMBER MENU</q-item-label>

        <q-item clickable v-ripple to="/member" exact active-class="text-primary">
          <q-item-section avatar><q-icon name="dashboard" /></q-item-section>
          <q-item-section>Dashboard</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/member/bookings" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-calendar-check" /></q-item-section>
          <q-item-section>My Bookings</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/member/attendance" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-check-circle" /></q-item-section>
          <q-item-section>Attendance</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/member/payments" active-class="text-primary">
          <q-item-section avatar><q-icon name="mdi-credit-card" /></q-item-section>
          <q-item-section>Payments</q-item-section>
        </q-item>

        <q-item clickable v-ripple to="/member/profile" active-class="text-primary">
          <q-item-section avatar><q-icon name="person" /></q-item-section>
          <q-item-section>Profile</q-item-section>
        </q-item>

        <q-separator dark class="q-my-sm" />

        <q-item clickable v-ripple to="/">
          <q-item-section avatar><q-icon name="mdi-web" /></q-item-section>
          <q-item-section>Back to Website</q-item-section>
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
import { api } from '../boot/axios'

export default defineComponent({
  name: 'MemberLayout',

  setup() {
    const drawer = ref(true)
    const showNotifications = ref(false)
    const unreadCount = ref(0)
    const router = useRouter()
    const authStore = useAuthStore()

    onMounted(async () => {
      if (!authStore.user) {
        await authStore.fetchProfile()
      }
      try {
        const { data } = await api.get('/notifications/unread_count/')
        unreadCount.value = data.unread_count
      } catch (e) { /* ignore */ }
    })

    const handleLogout = () => {
      authStore.logout()
      router.push('/login')
    }

    return { drawer, showNotifications, unreadCount, authStore, handleLogout }
  },
})
</script>
