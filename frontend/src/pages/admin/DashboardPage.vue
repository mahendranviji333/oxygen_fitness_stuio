<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Admin Dashboard</div>

    <q-inner-loading :showing="loading" />

    <!-- Key Metrics -->
    <div class="row q-col-gutter-lg q-mb-xl">
      <div class="col-6 col-md-3">
        <q-card class="stat-card">
          <q-icon name="mdi-account-group" color="primary" size="md" />
          <div class="stat-value">{{ stats.members?.total || 0 }}</div>
          <div class="stat-label">Total Members</div>
        </q-card>
      </div>
      <div class="col-6 col-md-3">
        <q-card class="stat-card">
          <q-icon name="mdi-account-check" color="positive" size="md" />
          <div class="stat-value text-positive">{{ stats.members?.active || 0 }}</div>
          <div class="stat-label">Active Members</div>
        </q-card>
      </div>
      <div class="col-6 col-md-3">
        <q-card class="stat-card">
          <q-icon name="mdi-cash" color="info" size="md" />
          <div class="stat-value text-info">₹{{ stats.revenue?.monthly || 0 }}</div>
          <div class="stat-label">Monthly Revenue</div>
        </q-card>
      </div>
      <div class="col-6 col-md-3">
        <q-card class="stat-card">
          <q-icon name="mdi-account-group" color="warning" size="md" />
          <div class="stat-value text-warning">{{ stats.attendance?.current_occupancy || 0 }}</div>
          <div class="stat-label">Current Occupancy</div>
        </q-card>
      </div>
    </div>

    <!-- Second Row -->
    <div class="row q-col-gutter-lg q-mb-xl">
      <div class="col-6 col-md-3">
        <q-card class="stat-card">
          <q-icon name="mdi-account-plus" color="accent" size="md" />
          <div class="stat-value">{{ stats.members?.new_this_month || 0 }}</div>
          <div class="stat-label">New This Month</div>
        </q-card>
      </div>
      <div class="col-6 col-md-3">
        <q-card class="stat-card">
          <q-icon name="mdi-calendar-check" color="primary" size="md" />
          <div class="stat-value">{{ stats.bookings?.today || 0 }}</div>
          <div class="stat-label">Today's Bookings</div>
        </q-card>
      </div>
      <div class="col-6 col-md-3">
        <q-card class="stat-card">
          <q-icon name="mdi-comment-question" color="info" size="md" />
          <div class="stat-value">{{ stats.enquiries?.new || 0 }}</div>
          <div class="stat-label">New Enquiries</div>
        </q-card>
      </div>
      <div class="col-6 col-md-3">
        <q-card class="stat-card">
          <q-icon name="mdi-swap-horizontal" color="positive" size="md" />
          <div class="stat-value text-positive">{{ stats.enquiries?.conversion_rate || 0 }}%</div>
          <div class="stat-label">Conversion Rate</div>
        </q-card>
      </div>
    </div>

    <!-- Quick Stats Cards -->
    <div class="row q-col-gutter-lg">
      <div class="col-12 col-md-6">
        <q-card class="q-pa-lg">
          <div class="text-h6 q-mb-md">Revenue Overview</div>
          <div class="row q-gutter-md">
            <div>
              <div class="text-caption text-grey-6">Total Revenue</div>
              <div class="text-h5 text-weight-bold">₹{{ stats.revenue?.total || 0 }}</div>
            </div>
            <div>
              <div class="text-caption text-grey-6">This Month</div>
              <div class="text-h5 text-weight-bold text-primary">₹{{ stats.revenue?.monthly || 0 }}</div>
            </div>
          </div>
        </q-card>
      </div>

      <div class="col-12 col-md-6">
        <q-card class="q-pa-lg">
          <div class="text-h6 q-mb-md">Enquiry Pipeline</div>
          <div class="row q-gutter-md">
            <div>
              <div class="text-caption text-grey-6">Total</div>
              <div class="text-h5 text-weight-bold">{{ stats.enquiries?.total || 0 }}</div>
            </div>
            <div>
              <div class="text-caption text-grey-6">Converted</div>
              <div class="text-h5 text-weight-bold text-positive">{{ stats.enquiries?.converted || 0 }}</div>
            </div>
            <div>
              <div class="text-caption text-grey-6">Pending</div>
              <div class="text-h5 text-weight-bold text-warning">{{ stats.enquiries?.new || 0 }}</div>
            </div>
          </div>
        </q-card>
      </div>
    </div>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'AdminDashboard',

  setup() {
    const stats = ref({})
    const loading = ref(true)

    onMounted(async () => {
      try {
        const { data } = await api.get('/analytics/dashboard/')
        stats.value = data
      } catch (e) {
        console.error(e)
      } finally {
        loading.value = false
      }
    })

    return { stats, loading }
  },
})
</script>
