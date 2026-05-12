<template>
  <div>
    <Sidebar />

    <div class="wrapper">
      <h1>Gebruikersbeheer</h1>

      <input v-model="search" placeholder="Zoeken..." class="search-input" />

      <table v-if="users.length > 0">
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

      <div v-else class="no-data">
        Geen gebruikers gevonden of backend staat uit.
      </div>

      <button @click="showModal=true" class="add-btn">+ Gebruiker</button>

      <div v-if="showModal" class="modal-overlay">
        <div class="modal-content">
          <h2>Nieuwe gebruiker</h2>
          <input v-model="form.name" placeholder="Naam" />
          <input v-model="form.email" placeholder="Email" />
          <div class="modal-buttons">
            <button @click="addUser">Opslaan</button>
            <button @click="showModal=false">Cancel</button>
          </div>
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
const form = ref({ name: '', email: '' })

// FETCH FUNCTIE (Nu met juiste haakjes en URL)
// const fetchUsers = async () => {
//   try {
//     const res = await fetch('http://127.0.0.1:8080/get_users')
//     if (!res.ok) throw new Error("Server fout");
//     users.value = await res.json()
//     console.log("Data opgehaald:", users.value)
//   } catch (error) {
//     console.error("Fetch faal:", error)
//     users.value = [] 
//   }
// }

const fetchUsers = async () => {
  const res = await fetch('http://127.0.0.1:8000/users')
  users.value = await res.json()
}

// const filteredUsers = computed(() => {
//   if (!users.value) return []
//   return users.value.filter(u =>
//     u.name?.toLowerCase().includes(search.value.toLowerCase())
//   )
// })

// TEMPORARY FIX filteredUsers (sorry Roland)
const filteredUsers = computed(() =>
  users.value.filter(u =>
    u.email?.toLowerCase().includes(search.value.toLowerCase())
  )
)

// const addUser = async () => {
//   try {
//     await fetch('http://127.0.0.1:8080/get_users', { // Voor nu even naar dezelfde route
//       method: 'POST',
//       body: JSON.stringify(form.value),
//       headers: { 'Content-Type': 'application/json' }
//     })
//     showModal.value = false
//     fetchUsers()
//   } catch (error) {
//     console.error("Opslaan mislukt:", error)
//   }
// }

const addUser = async () => {
  await fetch('http://127.0.0.1:8000/users', {
    method: 'POST',
    body: JSON.stringify(form.value),
    headers: { 'Content-Type': 'application/json' }
  })

  showModal.value = false
  fetchUsers()
}

onMounted(fetchUsers)
</script>