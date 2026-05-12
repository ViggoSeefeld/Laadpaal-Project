<!-- src/pages/UserManagement.vue -->
<template>
  <div>
    <Sidebar />

    <div class="wrapper">
      <h1>Gebruikersbeheer</h1>

      <input v-model="search" placeholder="Zoeken..." />

      <table>
        <thead>
          <tr>
            <th>Naam</th>
            <th>Email</th>
            <th>Telefoon</th>
            <th>Pasnummer</th>
            <th>Rol</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="user in filteredUsers" :key="user.id">
            <td>{{ user.firstName }}</td>
            <td>{{ user.email }}</td>
            <td>{{ user.phonenumber }}</td>
            <td>{{ user.pass }}</td>
            <td>{{ user.role }}</td>
          </tr>
        </tbody>
      </table>

      <button @click="showModal=true">+ Gebruiker</button>

      <!-- Add modal -->
      <div v-if="showModal" class="modal">
        <div class="modal-content">
          <h2>Nieuwe gebruiker</h2>

          <input v-model="form.name" placeholder="Naam" />
          <input v-model="form.email" placeholder="Email" />

          <button @click="addUser">Opslaan</button>
          <button @click="showModal=false">Cancel</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import Sidebar from '@/components/Sidebar.vue'

const users = ref([])
const search = ref('')
const showModal = ref(false)

const form = ref({})

const fetchUsers = async () => {
  const res = await fetch('http://localhost:8000/users')
  users.value = await res.json()
}

const filteredUsers = computed(() =>
  users.value.filter(u =>
    u.email?.toLowerCase().includes(search.value.toLowerCase())
  )
)

const addUser = async () => {
  await fetch('http://localhost:8000/users', {
    method: 'POST',
    body: JSON.stringify(form.value),
    headers: { 'Content-Type': 'application/json' }
  })

  showModal.value = false
  fetchUsers()
}

onMounted(fetchUsers)
</script>