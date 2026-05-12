<!-- src/pages/Sessions.vue -->
<template>
  <div>
    <Sidebar />

    <div class="main">
      <h1>Overzicht Sessies</h1>

      <DateFilter />

      <table>
        <thead>
          <tr>
            <th>Sessie ID</th>
            <th>Laadpaal</th>
            <th>Locatie</th>
            <th>Gebruiker</th>
            <th>Start</th>
            <th>Eind</th>
            <th>kWh</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="s in sessions" :key="s.id">
            <td>{{ s.id }}</td>
            <td>{{ s.charger }}</td>
            <td>{{ s.location }}</td>
            <td>{{ s.user }}</td>
            <td>{{ s.start }}</td>
            <td>{{ s.end }}</td>
            <td>{{ s.kwh }}</td>
            <td>{{ s.status }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Sidebar from '@/components/Sidebar.vue'
import DateFilter from '@/components/DateFilter.vue'

const sessions = ref([])

const fetchSessions = async () => {
  const res = await fetch('http://localhost:8000/sessions')
  sessions.value = await res.json()
}

onMounted(fetchSessions)
</script>