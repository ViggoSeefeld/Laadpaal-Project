<template>
  <div class="sidebar">
    <div class="user-profile">
      <div class="user-info">
        <span>Welkom, </span>
        <span class="user-name">{{ user.name || 'Gebruiker' }}</span>
      </div>
      <span v-if="isAdmin" class="user-role-badge">Admin</span>
    </div>

    <div class="nav-links">
      <router-link
        v-for="page in navigationPages"
        :key="page.path"
        :to="page.path"
        class="nav-item"
      >
        <span class="nav-icon">{{ page.icon }}</span>
        <span class="nav-label">{{ page.name }}</span>
      </router-link>
    </div>

    <div class="sidebar-footer">
      <a href="#" class="logout-btn" @click.prevent="logout">Log uit</a>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'

const user = ref({
  name: '',
  role: ''
})

onMounted(() => {

  user.value.name =
    localStorage.getItem('user_name') || 'Gebruiker'

  user.value.role =
    localStorage.getItem('user_role') || ''
})

// Centrale lijst met alle functies (makkelijk uit te breiden!)
const navigationPages = [
  { name: 'Dashboard', path: '/', icon: '📊' },
  { name: 'Gebruikers', path: '/usermanagement', icon: '👥' },
  { name: 'Laadpalen', path: '/laadpaalbeheer', icon: '🔌' },
  { name: 'Sessies', path: '/sessies', icon: '⏱️' },
  { name: 'Locaties', path: '/locaties', icon: '📍' }
]

// Helper functie om JWT te lezen (voor de gebruikersnaam)
function parseJwt(token) {
  try {
    return JSON.parse(atob(token.split('.')[1]))
  } catch {
    return null
  }
}

const isAdmin = computed(() =>
  user.value.role?.toLowerCase() === 'admin'
)

const loadUserData = () => {
  const token = localStorage.getItem('user_token')
  if (token) {
    const decoded = parseJwt(token)
    if (decoded) {
      // Hier kun je eventueel nog een fetch doen naar je backend
      // Voor nu vullen we de naam uit het token (als die erin staat)
      user.value.name =
  localStorage.getItem('user_name') || 'Gebruiker'
      user.value.role = decoded.role || 'user'
    }
  }
}

const logout = () => {
  localStorage.removeItem('user_token')
  window.location.href = '/auth'
}

onMounted(loadUserData)
</script>