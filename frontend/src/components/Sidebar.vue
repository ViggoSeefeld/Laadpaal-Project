<!-- src/components/Sidebar.vue -->
<template>
  <div class="sidebar">
    <div class="user-profile">
      <span>Welkom, </span>
      <span>{{ user.firstName }}</span>
      <span v-if="isAdmin" class="admin-badge">Admin</span>
    </div>

    <div>
      <div class="nav-links">
        <router-link
          v-for="page in pages"
          :key="page.link"
          :to="page.link"
        >
          {{ page.name }}
        </router-link>
      </div>
    </div>

    <a href="#" class="logout-btn" @click.prevent="logout">Log uit</a>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'

const user = ref({})
const pages = ref([])

const token = localStorage.getItem('user_token')

function parseJwt(token) {
  try {
    return JSON.parse(atob(token.split('.')[1]))
  } catch {
    return null
  }
}

const decoded = parseJwt(token)

const isAdmin = computed(() =>
  user.value.role?.toLowerCase() === 'admin'
)

const loadData = async () => {
  if (!decoded?.user_id) {
    localStorage.removeItem('user_token')
    // window.location.href = '/auth'
    return
  }

  // // Load pages
  // const pagesRes = await fetch(`http://localhost:8000/get_user_pages/${decoded.user_id}`)
  // const pagesData = await pagesRes.json()
  // pages.value = pagesData.pages

  // // Load user
  // const userRes = await fetch(`http://localhost:8000/get_user_details/${decoded.user_id}`)
  // const userData = await userRes.json()

  // if (userData.success) {
  //   user.value = userData.user
  // }
}

const logout = () => {
  localStorage.removeItem('user_token')
  // window.location.href = '/auth'
}

onMounted(loadData)
</script>