<template>
  <div>
    <Sidebar />

    <div class="wrapper">
      <div class="heading">
        <div>
          <h1>Laadpaalbeheer</h1>
          <p>Configureer en beheer uw laadpalen</p>
        </div>
        <button @click="showAddModal = true">Laadpaal Toevoegen</button>
      </div>

      <div class="status-counters">
        <div>Totaal: {{ counters.total }}</div>
        <div>Online: {{ counters.online }}</div>
        <div>Offline: {{ counters.offline }}</div>
        <div>Onderhoud: {{ counters.maintenance }}</div>
      </div>

      <table>
        <thead>
          <tr>
            <th>Naam</th>
            <th>Locatie</th>
            <th>Status</th>
            <th>Vermogen</th>
            <th>Prijs</th>
            <th>Verbruik</th>
            <th>Acties</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="charger in chargers" :key="charger.id">
            <td>{{ charger.name }}</td>
            <td>{{ charger.location }}</td>
            <td>{{ charger.status }}</td>
            <td>{{ charger.power }}</td>
            <td>{{ charger.price }}</td>
            <td>{{ charger.usage }}</td>
            <td>
              <button @click="edit(charger)">Edit</button>
            </td>
          </tr>
        </tbody>
      </table>

      <div v-if="showAddModal" class="modal">
        <div class="modal-content">
          <h2>Laadpaal Toevoegen</h2>
          <input v-model="form.name" placeholder="Naam" />
          <input v-model="form.location" placeholder="Locatie" />
          <button @click="addCharger">Toevoegen</button>
          <button @click="showAddModal=false">Annuleren</button>
        </div>
      </div>

      <div v-if="showEditModal" class="modal">
        <div class="modal-content">
          <h2>Bewerken</h2>
          <input v-model="form.name" />
          <input v-model="form.location" />
          <button @click="updateCharger">Opslaan</button>
          <button @click="showEditModal=false">Annuleren</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import Sidebar from '@/components/Sidebar.vue'

const chargers = ref([])
const showAddModal = ref(false)
const showEditModal = ref(false)

const form = ref({})
const selectedId = ref(null)

const fetchChargers = async () => {
  try {
    const res = await fetch('http://localhost:8000/get_chargers') // Gefixt naar 8000
    if (!res.ok) throw new Error("Fout");
    chargers.value = await res.json()
  } catch (error) {
    console.error("Error:", error)
    chargers.value = []
  }
}

const counters = computed(() => {
  return {
    total: chargers.value.length,
    online: chargers.value.filter(c => c.status === 'on').length,
    offline: chargers.value.filter(c => c.status === 'off').length,
    maintenance: chargers.value.filter(c => c.status === 'ond').length
  }
})

const addCharger = async () => {
  try {
    await fetch('http://localhost:8000/get_chargers', { // Gefixt naar 8000
      method: 'POST',
      body: JSON.stringify(form.value),
      headers: { 'Content-Type': 'application/json' }
    })
    showAddModal.value = false
    fetchChargers()
  } catch (error) {
    console.error(error)
  }
}

const edit = (charger) => {
  form.value = { ...charger }
  selectedId.value = charger.id
  showEditModal.value = true
}

const updateCharger = async () => {
  try {
    await fetch(`http://localhost:8000/get_chargers/${selectedId.value}`, { // Gefixt naar 8000
      method: 'PUT',
      body: JSON.stringify(form.value),
      headers: { 'Content-Type': 'application/json' }
    })
    showEditModal.value = false
    fetchChargers()
  } catch (error) {
    console.error(error)
  }
}

onMounted(fetchChargers)
</script>