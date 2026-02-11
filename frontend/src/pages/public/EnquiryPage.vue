<template>
  <q-page class="q-pa-lg">
    <div style="max-width: 700px; margin: 0 auto;">
      <div class="text-center q-mb-xl">
        <h2 class="section-title">Send Us an Enquiry</h2>
        <p class="section-subtitle">Interested in joining? Drop us a message and we'll get back to you!</p>
      </div>

      <q-card class="q-pa-lg" style="border-radius: 16px;">
        <q-form @submit="submitEnquiry" class="q-gutter-md">
          <q-input
            v-model="form.name"
            label="Full Name *"
            outlined
            :rules="[val => !!val || 'Name is required']"
          />

          <q-input
            v-model="form.email"
            label="Email"
            type="email"
            outlined
          />

          <q-input
            v-model="form.phone"
            label="Phone Number *"
            outlined
            :rules="[val => !!val || 'Phone is required']"
          />

          <q-select
            v-model="form.interested_plan"
            :options="planOptions"
            label="Interested Plan"
            outlined
            emit-value
            map-options
            clearable
          />

          <q-select
            v-model="form.source"
            :options="sourceOptions"
            label="How did you hear about us?"
            outlined
            emit-value
            map-options
          />

          <q-input
            v-model="form.message"
            label="Your Message"
            type="textarea"
            outlined
            rows="4"
          />

          <q-btn
            unelevated
            color="primary"
            label="Submit Enquiry"
            type="submit"
            class="full-width"
            size="lg"
            :loading="submitting"
          />
        </q-form>

        <div v-if="submitted" class="text-center q-mt-lg">
          <q-icon name="mdi-check-circle" color="positive" size="48px" />
          <div class="text-h6 text-positive q-mt-sm">Thank you for your enquiry!</div>
          <p class="text-grey-7">We'll get back to you shortly.</p>
        </div>
      </q-card>
    </div>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { api } from '../../boot/axios'
import { useQuasar } from 'quasar'

export default defineComponent({
  name: 'EnquiryPage',

  setup() {
    const $q = useQuasar()
    const submitting = ref(false)
    const submitted = ref(false)
    const planOptions = ref([])

    const form = ref({
      name: '',
      email: '',
      phone: '',
      message: '',
      interested_plan: null,
      source: 'website',
    })

    const sourceOptions = [
      { label: 'Website', value: 'website' },
      { label: 'Social Media', value: 'social_media' },
      { label: 'Referral', value: 'referral' },
      { label: 'Walk In', value: 'walk_in' },
      { label: 'Phone', value: 'phone' },
      { label: 'Other', value: 'other' },
    ]

    onMounted(async () => {
      try {
        const { data } = await api.get('/plans/plans/')
        const plans = data.results || data
        planOptions.value = plans.map(p => ({
          label: `${p.name} - ₹${p.effective_price}`,
          value: p.id,
        }))
      } catch (e) { /* ignore */ }
    })

    const submitEnquiry = async () => {
      submitting.value = true
      try {
        await api.post('/enquiries/', form.value)
        submitted.value = true
        $q.notify({ type: 'positive', message: 'Enquiry submitted successfully!' })
      } catch (error) {
        $q.notify({ type: 'negative', message: 'Failed to submit enquiry. Please try again.' })
      } finally {
        submitting.value = false
      }
    }

    return { form, sourceOptions, planOptions, submitting, submitted, submitEnquiry }
  },
})
</script>
