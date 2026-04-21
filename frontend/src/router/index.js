// src/router/index.js
import { createRouter, createWebHistory } from 'vue-router'

// Pages
import Home from '@/pages/Home.vue'
import Auth from '@/pages/Auth.vue'
import UserManagement from '@/pages/UserManagement.vue'
import EditUser from '@/pages/EditUser.vue'
import Laadpaalbeheer from '@/pages/Laadpaalbeheer.vue'
import Sessions from '@/pages/Sessions.vue'
import Locations from '@/pages/Locations.vue'
import Forbidden from '@/pages/Forbidden.vue'
import NotFound from '@/pages/NotFound.vue'

// Fake role helper (replace with real API call if needed)
// function getUserRole() {
//   const token = localStorage.getItem('user_token')
//   if (!token) return null

//   try {
//     const decoded = JSON.parse(atob(token.split('.')[1]))
//     return decoded.role
//   } catch {
//     return null
//   }
// }

const routes = [
  { path: '/', component: Home },
  { path: '/auth', component: Auth },
  { path: '/usermanagement', component: UserManagement, meta: { requiresRole: ['management', 'admin'] } },
  { path: '/edit_user', component: EditUser },
  { path: '/laadpaalbeheer', component: Laadpaalbeheer },
  { path: '/sessies', component: Sessions },
  { path: '/locaties', component: Locations },
  { path: '/403', component: Forbidden },
  { path: '/:pathMatch(.*)*', component: NotFound }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Auth + role guard (replaces PHP session logic)
// router.beforeEach((to, from, next) => {
//   const token = localStorage.getItem('user_token')

//   if (to.path !== '/auth' && !token) {
//     return next('/auth')
//   }

//   if (to.meta.requiresRole) {
//     const role = getUserRole()
//     if (!to.meta.requiresRole.includes(role)) {
//       return next('/403')
//     }
//   }

//   next()
// })

export default router