<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">
      Welcome, {{ authStore.user?.first_name || 'Member' }}! 👋
    </div>

    <div class="row q-col-gutter-lg">
      <!-- Membership Status -->
      <div class="col-12 col-md-6">
        <q-card class="stat-card bg-primary text-white">
          <div class="text-overline">MEMBERSHIP STATUS</div>
          <div class="stat-value">{{ membership?.status || 'N/A' }}</div>
          <div class="stat-label text-white" v-if="membership">
            Plan: {{ membership.plan_name }} | Expires: {{ membership.end_date }}
          </div>
        </q-card>
      </div>

      <!-- Next Booking -->
      <div class="col-12 col-md-6">
        <q-card class="stat-card">
          <div class="text-overline">NEXT BOOKING</div>
          <div class="stat-value text-secondary">{{ nextBooking?.date || 'None' }}</div>
          <div class="stat-label" v-if="nextBooking">
            {{ nextBooking.slot_name }} ({{ nextBooking.slot_time }})
          </div>
        </q-card>
      </div>

      <!-- Recent Attendance -->
      <div class="col-12 col-md-6">
        <q-card class="stat-card">
          <div class="text-overline">THIS MONTH ATTENDANCE</div>
          <div class="stat-value text-positive">{{ monthlyAttendance }}</div>
          <div class="stat-label">sessions</div>
        </q-card>
      </div>

      <!-- Total Payments -->
      <div class="col-12 col-md-6">
        <q-card class="stat-card">
          <div class="text-overline">TOTAL PAYMENTS</div>
          <div class="stat-value text-info">₹{{ totalPayments }}</div>
          <div class="stat-label">lifetime</div>
        </q-card>
      </div>
    </div>

    <!-- Quick Actions -->
    <div class="text-h6 q-mt-xl q-mb-md">Quick Actions</div>
    <div class="row q-gutter-md">
      <q-btn unelevated color="primary" icon="mdi-calendar-check" label="Book Slot" to="/booking" />
      <q-btn outline color="secondary" icon="mdi-history" label="View Attendance" to="/member/attendance" />
      <q-btn outline color="secondary" icon="mdi-credit-card" label="Payment History" to="/member/payments" />
    </div>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { useAuthStore } from '../../stores/auth'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'MemberDashboard',

  setup() {
    const authStore = useAuthStore()
    const membership = ref(null)
    const nextBooking = ref(null)
    const monthlyAttendance = ref(0)
    const totalPayments = ref(0)

    onMounted(async () => {
      try {
        const [membershipsRes, bookingsRes, attendanceRes, paymentsRes] = await Promise.all([
          api.get('/plans/memberships/').catch(() => ({ data: { results: [] } })),
          api.get('/bookings/bookings/').catch(() => ({ data: { results: [] } })),
          api.get('/attendance/').catch(() => ({ data: { results: [] } })),
          api.get('/payments/').catch(() => ({ data: { results: [] } })),
        ])

        const memberships = membershipsRes.data.results || membershipsRes.data
        membership.value = memberships.find(m => m.status === 'active') || memberships[0]

        const bookings = bookingsRes.data.results || bookingsRes.data
        nextBooking.value = bookings.find(b => b.status === 'confirmed')

        const attendances = attendanceRes.data.results || attendanceRes.data
        monthlyAttendance.value = attendances.length

        const payments = paymentsRes.data.results || paymentsRes.data
        totalPayments.value = payments.reduce((sum, p) => sum + parseFloat(p.amount || 0), 0)
      } catch (e) {
        console.error(e)
      }
    })

    return { authStore, membership, nextBooking, monthlyAttendance, totalPayments }
  },
})
</script>
