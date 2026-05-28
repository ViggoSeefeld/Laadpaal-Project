<template>
  <div class="dashboard-metrics-container">
    <div class="dashboard-energy">
      <div class="energy-icon">🔌</div>
      <div class="energy-value">{{ energy }} kWh</div>
      <div  class="energy-label">Totale Energie</div>
      <div class="energy-subtext">Geleverde energie in geselecteerde periode</div>
    </div>

    <div class="dashboard-energy">
      <div class="energy-icon">€</div>
      <div  class="energy-value">{{ cost }}</div>
      <div class="energy-label">Totale Kosten</div>
      <div class="energy-subtext">Kosten in geselecteerde periode</div>
    </div>

    <div class="dashboard-session">
      <div class="session-icon">📈</div>
      <div class="session-value">{{ sessions }}</div>
      <div class="session-label">Sessies</div>
      <div class="session-subtext">Aantal laadbeurten in geselecteerde periode</div>
    </div>

    <div class="dashboard-total-active">
      <div class="total-active-icon">🔋</div>
      <div class="total-active-value">{{ chargers }}</div>
      <div class="total-active-label">Actieve laadpalen</div>
      <div class="total-active-subtext">Momenteel actief</div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const energy = ref(0);
const cost = ref(0);
const sessions = ref(0);
const chargers = ref(0);

const API = 'http://localhost:8000';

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