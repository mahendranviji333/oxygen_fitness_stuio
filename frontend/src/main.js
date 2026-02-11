import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { Quasar, Notify, Dialog, Loading, LocalStorage } from 'quasar'
import router from './router'
import App from './App.vue'

// Import icon libraries
import '@quasar/extras/roboto-font/roboto-font.css'
import '@quasar/extras/material-icons/material-icons.css'
import '@quasar/extras/mdi-v7/mdi-v7.css'

// Import Quasar css
import 'quasar/src/css/index.sass'

// Import app styles
import './css/app.scss'

const app = createApp(App)
const pinia = createPinia()

app.use(Quasar, {
  plugins: {
    Notify,
    Dialog,
    Loading,
    LocalStorage,
  },
  config: {
    notify: {
      position: 'top-right',
      timeout: 3000,
    },
  },
})

app.use(pinia)
app.use(router)
app.mount('#q-app')
