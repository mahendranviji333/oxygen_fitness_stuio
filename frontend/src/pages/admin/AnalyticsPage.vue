<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">Analytics & Reports</div>

    <q-tabs v-model="tab" class="text-primary q-mb-lg" align="left" dense>
      <q-tab name="traffic" label="Traffic Analysis" icon="mdi-chart-line" />
      <q-tab name="revenue" label="Revenue" icon="mdi-cash" />
      <q-tab name="slots" label="Slot Utilization" icon="mdi-calendar-clock" />
      <q-tab name="conversion" label="Enquiry Conversion" icon="mdi-swap-horizontal" />
    </q-tabs>

    <q-tab-panels v-model="tab" animated>
      <!-- Traffic Analysis -->
      <q-tab-panel name="traffic">
        <div class="text-h6 q-mb-md">Gym Traffic Analysis</div>
        <div class="row q-col-gutter-lg">
          <div class="col-12 col-md-4">
            <q-card class="q-pa-md stat-card">
              <div class="text-caption text-grey-6">Avg. Session Duration</div>
              <div class="stat-value">{{ traffic.avg_session_duration_minutes || 0 }} min</div>
            </q-card>
          </div>
        </div>

        <q-card class="q-pa-md q-mt-lg">
          <div class="text-subtitle1 q-mb-md">Daily Check-ins (Last 30 Days)</div>
          <q-list dense>
            <q-item v-for="day in traffic.daily_traffic?.slice(0, 15)" :key="day.date">
              <q-item-section>{{ day.date }}</q-item-section>
              <q-item-section side>
                <q-badge color="primary">{{ day.count }} check-ins</q-badge>
              </q-item-section>
            </q-item>
          </q-list>
        </q-card>
      </q-tab-panel>

      <!-- Revenue -->
      <q-tab-panel name="revenue">
        <div class="text-h6 q-mb-md">Revenue Reports</div>

        <div class="row q-col-gutter-lg q-mb-lg">
          <div class="col-12 col-md-6">
            <q-card class="q-pa-md">
              <div class="text-subtitle1 q-mb-md">Monthly Revenue Trend</div>
              <q-list dense>
                <q-item v-for="month in revenue.monthly_revenue" :key="month.month">
                  <q-item-section>{{ month.month }}</q-item-section>
                  <q-item-section side>
                    <span class="text-weight-bold text-primary">₹{{ month.total }}</span>
                    <span class="text-caption q-ml-sm">({{ month.count }} transactions)</span>
                  </q-item-section>
                </q-item>
              </q-list>
            </q-card>
          </div>

          <div class="col-12 col-md-6">
            <q-card class="q-pa-md">
              <div class="text-subtitle1 q-mb-md">Revenue by Type</div>
              <q-list dense>
                <q-item v-for="item in revenue.revenue_by_type" :key="item.payment_type">
                  <q-item-section>{{ item.payment_type }}</q-item-section>
                  <q-item-section side>
                    <span class="text-weight-bold">₹{{ item.total }}</span>
                  </q-item-section>
                </q-item>
              </q-list>
            </q-card>
          </div>
        </div>
      </q-tab-panel>

      <!-- Slot Utilization -->
      <q-tab-panel name="slots">
        <div class="text-h6 q-mb-md">Slot Utilization</div>
        <q-table :rows="slotUtilization" :columns="slotColumns" row-key="slot_id" flat bordered>
          <template v-slot:body-cell-utilization="props">
            <q-td :props="props">
              <q-linear-progress
                :value="props.row.utilization_percent / 100"
                :color="props.row.utilization_percent > 70 ? 'negative' : props.row.utilization_percent > 40 ? 'warning' : 'positive'"
                style="width: 100px; height: 10px;"
                rounded
              />
              <span class="q-ml-sm text-caption">{{ props.row.utilization_percent }}%</span>
            </q-td>
          </template>
        </q-table>
      </q-tab-panel>

      <!-- Enquiry Conversion -->
      <q-tab-panel name="conversion">
        <div class="text-h6 q-mb-md">Enquiry Conversion Tracking</div>

        <div class="row q-col-gutter-lg q-mb-lg">
          <div class="col-6 col-md-3">
            <q-card class="q-pa-md stat-card">
              <div class="stat-value">{{ conversion.overall?.total || 0 }}</div>
              <div class="stat-label">Total Enquiries</div>
            </q-card>
          </div>
          <div class="col-6 col-md-3">
            <q-card class="q-pa-md stat-card">
              <div class="stat-value text-positive">{{ conversion.overall?.converted || 0 }}</div>
              <div class="stat-label">Converted</div>
            </q-card>
          </div>
          <div class="col-6 col-md-3">
            <q-card class="q-pa-md stat-card">
              <div class="stat-value text-primary">{{ conversion.overall?.rate || 0 }}%</div>
              <div class="stat-label">Conversion Rate</div>
            </q-card>
          </div>
        </div>

        <q-card class="q-pa-md">
          <div class="text-subtitle1 q-mb-md">Conversion by Source</div>
          <q-list dense>
            <q-item v-for="item in conversion.by_source" :key="item.source">
              <q-item-section>{{ item.source }}</q-item-section>
              <q-item-section side>
                {{ item.converted }}/{{ item.total }}
                <q-badge :color="item.rate > 50 ? 'positive' : 'warning'" class="q-ml-sm">
                  {{ Math.round(item.rate) }}%
                </q-badge>
              </q-item-section>
            </q-item>
          </q-list>
        </q-card>
      </q-tab-panel>
    </q-tab-panels>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'AdminAnalytics',

  setup() {
    const tab = ref('traffic')
    const traffic = ref({})
    const revenue = ref({})
    const slotUtilization = ref([])
    const conversion = ref({})

    const slotColumns = [
      { name: 'name', label: 'Slot', field: 'slot_name', align: 'left' },
      { name: 'time', label: 'Time', field: row => `${row.start_time} - ${row.end_time}`, align: 'left' },
      { name: 'bookings', label: 'Bookings', field: 'total_bookings', sortable: true, align: 'center' },
      { name: 'capacity', label: 'Capacity', field: 'max_capacity', align: 'center' },
      { name: 'utilization', label: 'Utilization', field: 'utilization_percent', sortable: true, align: 'left' },
    ]

    onMounted(async () => {
      try {
        const [trafficRes, revenueRes, slotsRes, convRes] = await Promise.all([
          api.get('/analytics/traffic/').catch(() => ({ data: {} })),
          api.get('/analytics/revenue/').catch(() => ({ data: {} })),
          api.get('/analytics/slot-utilization/').catch(() => ({ data: [] })),
          api.get('/analytics/enquiry-conversion/').catch(() => ({ data: {} })),
        ])
        traffic.value = trafficRes.data
        revenue.value = revenueRes.data
        slotUtilization.value = slotsRes.data
        conversion.value = convRes.data
      } catch (e) {
        console.error(e)
      }
    })

    return { tab, traffic, revenue, slotUtilization, conversion, slotColumns }
  },
})
</script>
