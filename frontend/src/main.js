import { createApp } from 'vue'
import App from './App.vue'
// Adding the brackets ({}) means that we are importing a named export called 'router' from './router'
// (JavaScript will look for an export const with that exact name)
// (check it out by holding CTRL and click on word 'router')
import { router } from './router'

createApp(App)
// When we create the app, we are telling the app to use the router:
.use(router)
.mount('#app')