<template>
  <q-page class="flex flex-center" style="min-height: 80vh;">
    <div class="text-center">
      <div class="text-h1 text-weight-bold text-primary q-mb-md">404</div>
      <div class="text-h5 text-grey-7 q-mb-lg">Oops! Page not found</div>
      <q-btn unelevated color="primary" label="Go Home" to="/" />
    </div>
  </q-page>
</template>

<script>
import { defineComponent } from 'vue'

export default defineComponent({
  name: 'ErrorNotFound',
})
</script>
