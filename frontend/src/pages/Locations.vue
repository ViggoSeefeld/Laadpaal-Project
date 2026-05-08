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
  try {
    // We roepen de nieuwe Python route aan
    const res = await fetch('http://127.0.0.1:8080/get_locations')
    
    if (!res.ok) {
      throw new Error("Netwerk respons was niet ok");
    }
    
    locations.value = await res.json()
    console.log("Locaties geladen:", locations.value)
  } catch (error) {
    console.error("Fout bij ophalen locaties:", error)
    // Door de lijst leeg te laten in plaats van te crashen, 
    // voorkom je het rode scherm van de dood.
    locations.value = []
  }
}

onMounted(fetchLocations)
</script>