// Import functions made by Vue
import { createWebHistory, createRouter } from 'vue-router'

// Import components from 'pages' directory
import HomeView from '../components/pages/HomeView.vue'
import AboutView from '../components/pages/AboutView.vue'

// Under here we have the routes array, with 2 route objects in it (home and about)
const routes = [
  { path: '/home', name: 'Home', component: HomeView }, // url, name of route, which view component to render
  { path: '/about', name: 'About', component: AboutView }, // url, name of route, which view component to render
]

// "export const router" = create constant called router and exports it so other files can use it (check main.js)
// 'createRouter' = Create the router instance (Tell Vue how my navigation system should work)
// This is a 'named export' (named export means exporting by name):
export const router = createRouter({
// createWebHistory() defines how URLs work in your app (like /home, /about).
  history: createWebHistory(),
  // use the array 'const routes' (see above)
  routes,
})