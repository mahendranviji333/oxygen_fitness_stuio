<template>
  <q-page class="q-pa-lg">
    <div class="text-h5 text-weight-bold q-mb-lg">My Profile</div>

    <q-card class="q-pa-lg" style="max-width: 600px; border-radius: 16px;">
      <q-form @submit="updateProfile" class="q-gutter-md">
        <div class="row q-col-gutter-md">
          <div class="col-6">
            <q-input v-model="form.first_name" label="First Name" outlined />
          </div>
          <div class="col-6">
            <q-input v-model="form.last_name" label="Last Name" outlined />
          </div>
        </div>

        <q-input v-model="form.email" label="Email" type="email" outlined />
        <q-input v-model="form.phone" label="Phone" outlined />
        <q-input v-model="form.address" label="Address" type="textarea" outlined rows="3" />
        <q-input v-model="form.emergency_contact_name" label="Emergency Contact Name" outlined />
        <q-input v-model="form.emergency_contact_phone" label="Emergency Contact Phone" outlined />

        <q-btn unelevated color="primary" label="Update Profile" type="submit" :loading="loading" />
      </q-form>
    </q-card>
  </q-page>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue'
import { useQuasar } from 'quasar'
import { useAuthStore } from '../../stores/auth'

export default defineComponent({
  name: 'MemberProfile',

  setup() {
    const $q = useQuasar()
    const authStore = useAuthStore()
    const loading = ref(false)

    const form = ref({
      first_name: '',
      last_name: '',
      email: '',
      phone: '',
      address: '',
      emergency_contact_name: '',
      emergency_contact_phone: '',
    })

    onMounted(async () => {
      if (!authStore.user) await authStore.fetchProfile()
      if (authStore.user) {
        Object.keys(form.value).forEach(key => {
          form.value[key] = authStore.user[key] || ''
        })
      }
    })

    const updateProfile = async () => {
      loading.value = true
      const result = await authStore.updateProfile(form.value)
      if (result.success) {
        $q.notify({ type: 'positive', message: 'Profile updated!' })
      } else {
        $q.notify({ type: 'negative', message: 'Update failed' })
      }
      loading.value = false
    }

    return { form, loading, updateProfile }
  },
})
</script>
