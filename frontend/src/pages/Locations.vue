<!-- src/pages/Locations.vue -->
<template>
  <div>
    <Sidebar />

    <div class="main">
      <h1>Overzicht Locaties</h1>

      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Naam</th>
            <th>Adres</th>
            <th>Stad</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="loc in locations" :key="loc.id">
            <td>{{ loc.id }}</td>
            <td>{{ loc.name }}</td>
            <td>{{ loc.address }}</td>
            <td>{{ loc.city }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Sidebar from '@/components/Sidebar.vue'

const locations = ref([])

const fetchLocations = async () => {
  const res = await fetch('http://localhost:8000/locations')
  locations.value = await res.json()
}

onMounted(fetchLocations)
</script>