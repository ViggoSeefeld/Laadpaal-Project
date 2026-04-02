import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

// Import CSS files
import '@/assets/css/auth.css'
import '@/assets/css/confirmationModel.css'
import '@/assets/css/dashboardMetrics.css'
import '@/assets/css/dateFilter.css'
import '@/assets/css/edit_user.css'
import '@/assets/css/evboxModal.css'
import '@/assets/css/home.css'
import '@/assets/css/laadpaalbeheer.css'
import '@/assets/css/nav.css'
import '@/assets/css/popupModel.css'
import '@/assets/css/usermanagement.css'

createApp(App).use(router).mount('#app')
