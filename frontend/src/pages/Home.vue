<template>
  <div>
    <Sidebar />

    <div class="main">
      <h1>Overzicht Laadpalen</h1>

      <DateFilter />
      <DashboardMetrics />

      <table v-if="evboxes.length > 0">
        <thead>
          <tr>
            <th>ID</th>
            <th>Locatie</th>
            <th>Status</th>
            <th>Vermogen</th> </tr>
        </thead>
        <tbody>
          <tr v-for="evbox in evboxes" :key="evbox.id">
            <td>{{ evbox.EVBOXID }}</td>
            <td>{{ evbox.locationName }}</td>
            <td>{{ evbox.status }}</td>
            <td>{{ evbox.vermogen }}</td>
            <td>{{ evbox.sessionEnd }}</td>
          </tr>
        </tbody>
      </table>
      
      <div v-else class="no-data" style="margin-top: 20px; color: gray;">
        Geen laadpalen gevonden of backend staat uit.
      </div>

      <div class="actions">
        <button @click="confirmAction('on')">Alle laadpalen AAN</button>
        <button @click="confirmAction('off')">Alle laadpalen UIT</button>
      </div>
    </div>

    <div v-if="showModal" class="modal">
      <div class="modal-content">
        <p>{{ confirmMessage }}</p>
        <div class="modal-actions">
          <button @click="executeAction">Ja</button>
          <button @click="closeModal">Nee</button>
        </div>
      </div>
    </div>

    <EVBoxModal v-if="selectedCharger" :charger="selectedCharger" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Sidebar from '@/components/Sidebar.vue'
import DateFilter from '@/components/DateFilter.vue'
import DashboardMetrics from '@/components/DashboardMetrics.vue'
import EVBoxModal from '@/components/EVBoxModal.vue'

const evboxes = ref([])
const showModal = ref(false)
const confirmMessage = ref('')
const actionType = ref(null)
const selectedCharger = ref(null)

const fetchEVBoxes = async () => {
  try {
    // Aangepast naar poort 8000 en de juiste backend route /get_chargers
    const res = await fetch('http://127.0.0.1:8000/get_chargers')
    if (!res.ok) throw new Error("Server fout bij ophalen laadpalen")
    evboxes.value = await res.json()
  } catch (error) {
    console.error("Fetch faal:", error)
    evboxes.value = []
  }
}

const confirmAction = (type) => {
  actionType.value = type
  confirmMessage.value =
    type === 'on'
      ? 'Weet je zeker dat je ALLE laadpalen wilt AAN zetten?'
      : 'Weet je zeker dat je ALLE laadpalen wilt UIT zetten?'

  showModal.value = true
}

const executeAction = async () => {
  try {
    // Let op: Ik heb poort 8000 toegevoegd, maar check later of deze /toggle/ route echt in je backend staat!
    await fetch(`http://127.0.0.1:8000/toggle/${actionType.value}`, {
      method: 'POST'
    })
    showModal.value = false
    fetchEVBoxes()
  } catch (error) {
    console.error("Actie mislukt:", error)
    showModal.value = false
  }
}

const closeModal = () => {
  showModal.value = false
}

onMounted(fetchEVBoxes)
</script>