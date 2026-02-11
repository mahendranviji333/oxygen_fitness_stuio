<template>
  <q-page class="auth-page flex flex-center">
    <q-card style="width: 500px; border-radius: 16px;" class="q-pa-lg">
      <div class="text-center q-mb-lg">
        <q-icon name="mdi-dumbbell" size="48px" color="primary" />
        <div class="text-h5 text-weight-bold q-mt-sm">Join Oxygen Fitness</div>
        <p class="text-grey-6">Create your account and start your fitness journey</p>
      </div>

      <q-form @submit="handleRegister" class="q-gutter-md">
        <div class="row q-col-gutter-md">
          <div class="col-6">
            <q-input v-model="form.first_name" label="First Name *" outlined
              :rules="[val => !!val || 'Required']" />
          </div>
          <div class="col-6">
            <q-input v-model="form.last_name" label="Last Name *" outlined
              :rules="[val => !!val || 'Required']" />
          </div>
        </div>

        <q-input v-model="form.username" label="Username *" outlined
          :rules="[val => !!val || 'Required']"
          :error="!!errors.username"
          :error-message="errors.username?.[0]"
        />

        <q-input v-model="form.email" label="Email *" type="email" outlined
          :rules="[val => !!val || 'Required']" />

        <q-input v-model="form.phone" label="Phone Number *" outlined
          :rules="[val => !!val || 'Required']" />

        <q-input
          v-model="form.password"
          :type="showPassword ? 'text' : 'password'"
          label="Password *"
          outlined
          :rules="[val => !!val || 'Required', val => val.length >= 8 || 'Min 8 characters']"
          :error="!!errors.password"
          :error-message="errors.password?.[0]"
        />

        <q-input
          v-model="form.password_confirm"
          :type="showPassword ? 'text' : 'password'"
          label="Confirm Password *"
          outlined
          :rules="[val => val === form.password || 'Passwords must match']"
        />

        <q-toggle v-model="showPassword" label="Show passwords" />

        <q-btn
          unelevated
          color="primary"
          label="Create Account"
          type="submit"
          class="full-width"
          size="lg"
          :loading="loading"
        />
      </q-form>

      <div class="text-center q-mt-lg">
        <span class="text-grey-6">Already have an account?</span>
        <q-btn flat color="primary" label="Login" to="/login" dense />
      </div>
    </q-card>
  </q-page>
</template>

<script>
import { defineComponent, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useQuasar } from 'quasar'
import { useAuthStore } from '../../stores/auth'

export default defineComponent({
  name: 'RegisterPage',

  setup() {
    const $q = useQuasar()
    const router = useRouter()
    const authStore = useAuthStore()
    const loading = ref(false)
    const showPassword = ref(false)
    const errors = ref({})

    const form = ref({
      first_name: '',
      last_name: '',
      username: '',
      email: '',
      phone: '',
      password: '',
      password_confirm: '',
    })

    const handleRegister = async () => {
      loading.value = true
      errors.value = {}

      const result = await authStore.register(form.value)

      if (result.success) {
        $q.notify({ type: 'positive', message: 'Account created! Please login.' })
        router.push('/login')
      } else {
        errors.value = result.errors
      }

      loading.value = false
    }

    return { form, loading, showPassword, errors, handleRegister }
  },
})
</script>
