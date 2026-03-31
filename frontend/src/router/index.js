import { createWebHistory, createRouter } from 'vue-router'

import HomeView from '../components/pages/HomeView.vue'
import AboutView from '../components/pages/AboutView.vue'

// routes: define routes themselves, mapping URL paths to components.

// the component specified by the component option is the one that will be rendered 
// by the <RouterView> in the App.vue.

const routes = [
  { path: '/home', name: 'Home', component: HomeView },
  { path: '/about', name: 'About', component: AboutView },
]

// This is a named export, not a default export:
export const router = createRouter({
// history: controls how routes are mapped onto URLS and vice versa.
  history: createWebHistory(),
  routes, // use 'const routes' (see above)
})

export default router