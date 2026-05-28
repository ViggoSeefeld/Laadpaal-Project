<!-- src/pages/EditUser.vue -->
<template>
  <div>
    <Sidebar />

    <div class="main">
      <h1>Bewerk Account Gegevens</h1>

      <form @submit.prevent="updateUser">
        <input v-model="form.email" placeholder="Email" />
        <input v-model="form.password" placeholder="Wachtwoord" />
        <input v-model="form.address" placeholder="Adres" />
        <input v-model="form.zipcode" placeholder="Postcode" />
        <input v-model="form.country" placeholder="Land" />
        <input v-model="form.firstName" placeholder="Voornaam" />
        <input v-model="form.nameParticle" placeholder="Tussenvoegsel" />
        <input v-model="form.lastName" placeholder="Achternaam" />
        <input v-model="form.phone" placeholder="Telefoonnummer" />
        <input v-model="form.bankaccount" placeholder="Bank account" />

        <button type="submit">Opslaan</button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Sidebar from '@/components/Sidebar.vue'

const form = ref({})

function parseJwt(token) {
  try {
    return JSON.parse(atob(token.split('.')[1]))
  } catch {
    return null
  }
}

const token = localStorage.getItem('user_token')
const decoded = parseJwt(token)

const userId = decoded?.user_id

const loadUser = async () => {
  const res = await fetch(`http://localhost:8000/user/${userId}`)
  form.value = await res.json()
}

const updateUser = async () => {
  await fetch(`http://localhost:8000/user/${userId}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(form.value)
  })
}

onMounted(loadUser)
</script>