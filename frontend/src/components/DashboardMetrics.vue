<template>
  <div class="dashboard-metrics-container">
    <div>
      <div>{{ energy }} kWh</div>
      <div>Totale Energie</div>
    </div>

    <div>
      <div>€ {{ cost }}</div>
      <div>Totale Kosten</div>
    </div>

    <div>
      <div>{{ sessions }}</div>
      <div>Sessies</div>
    </div>

    <div>
      <div>{{ chargers }}</div>
      <div>Actieve laadpalen</div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const energy = ref(0);
const cost = ref(0);
const sessions = ref(0);
const chargers = ref(0);

const API = 'http://localhost:8001';

async function load(start, end) {
  try {
    const res = await fetch(`${API}/dashboard/metrics?start_date=${start}&end_date=${end}`);
    const data = await res.json();

    energy.value = data.totalEnergy;
    cost.value = data.totalCost;
    sessions.value = data.totalSessions;
    chargers.value = data.activeChargers;
  } catch {
    energy.value = cost.value = sessions.value = chargers.value = 'Fout';
  }
}

defineExpose({ load });
</script>