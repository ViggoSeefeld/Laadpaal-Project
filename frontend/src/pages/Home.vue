<!-- src/pages/Home.vue -->
<template>
  <div>
    <Sidebar />

    <div class="main">
      <h1>Overzicht Laadpalen</h1>

      <DateFilter />
      <DashboardMetrics />

      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Locatie</th>
            <th>Status</th>
            <th>Laatste sessie</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="charger in chargers" :key="charger.id">
            <td>{{ charger.id }}</td>
            <td>{{ charger.location }}</td>
            <td>{{ charger.status }}</td>
            <td>{{ charger.lastSession }}</td>
          </tr>
        </tbody>
      </table>

      <div class="actions">
        <button @click="confirmAction('on')">Alle laadpalen AAN</button>
        <button @click="confirmAction('off')">Alle laadpalen UIT</button>
      </div>
    </div>

    <!-- Confirm Modal -->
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

const chargers = ref([])
const showModal = ref(false)
const confirmMessage = ref('')
const actionType = ref(null)
const selectedCharger = ref(null)

const fetchChargers = async () => {
  // const res = await fetch('http://localhost:8000/chargers')
  // chargers.value = await res.json()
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
  await fetch(`http://localhost:8000/toggle/${actionType.value}`, {
    method: 'POST'
  })
  showModal.value = false
  fetchChargers()
}

const closeModal = () => {
  showModal.value = false
}

onMounted(fetchChargers)
</script>