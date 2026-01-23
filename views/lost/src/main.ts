import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import { router } from './app/router'
import { vuetify } from './app/theme'
import { i18n } from './app/i18n'
import { setupVueQuery } from './app/queryClient'

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(vuetify)
app.use(i18n)
setupVueQuery(app)

app.mount('#app')
