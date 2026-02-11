<template>
  <q-page class="auth-page flex flex-center">
    <q-card style="width: 420px; border-radius: 16px;" class="q-pa-lg">
      <div class="text-center q-mb-lg">
        <q-icon name="mdi-dumbbell" size="48px" color="primary" />
        <div class="text-h5 text-weight-bold q-mt-sm">Welcome Back</div>
        <p class="text-grey-6">Sign in to your Oxygen Fitness account</p>
      </div>

      <q-form @submit="handleLogin" class="q-gutter-md">
        <q-input
          v-model="form.username"
          label="Username"
          outlined
          :rules="[val => !!val || 'Username is required']"
        >
          <template v-slot:prepend><q-icon name="person" /></template>
        </q-input>

        <q-input
          v-model="form.password"
          :type="showPassword ? 'text' : 'password'"
          label="Password"
          outlined
          :rules="[val => !!val || 'Password is required']"
        >
          <template v-slot:prepend><q-icon name="lock" /></template>
          <template v-slot:append>
            <q-icon
              :name="showPassword ? 'visibility_off' : 'visibility'"
              class="cursor-pointer"
              @click="showPassword = !showPassword"
            />
          </template>
        </q-input>

        <div v-if="error" class="text-negative text-center">{{ error }}</div>

        <q-btn
          unelevated
          color="primary"
          label="Login"
          type="submit"
          class="full-width"
          size="lg"
          :loading="loading"
        />
      </q-form>

      <div class="text-center q-mt-lg">
        <span class="text-grey-6">Don't have an account?</span>
        <q-btn flat color="primary" label="Register" to="/register" dense />
      </div>

      <div class="text-center q-mt-sm">
        <q-btn flat color="grey-6" label="← Back to Home" to="/" dense />
      </div>
    </q-card>
  </q-page>
</template>

<script>
import { defineComponent, ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../../stores/auth'

export default defineComponent({
  name: 'LoginPage',

  setup() {
    const router = useRouter()
    const route = useRoute()
    const authStore = useAuthStore()
    const loading = ref(false)
    const showPassword = ref(false)
    const error = ref('')

    const form = ref({
      username: '',
      password: '',
    })

    const handleLogin = async () => {
      loading.value = true
      error.value = ''

      const result = await authStore.login(form.value.username, form.value.password)

      if (result.success) {
        const redirect = route.query.redirect || (authStore.isAdmin ? '/admin' : '/member')
        router.push(redirect)
      } else {
        error.value = result.error
      }

      loading.value = false
    }

    return { form, loading, showPassword, error, handleLogin }
  },
})
</script>
