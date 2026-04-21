<template>
  <div v-if="visible" class="modal" @click.self="close">
    <div class="modal-content">
      <div class="modal-header">
        <h2>{{ title }}</h2>
        <span class="close" @click="close">&times;</span>
      </div>
      <div class="modal-body">
        <div class="modal-loading" v-if="loading">Laden...</div>
        <div class="modal-error" style="display: none;" v-else-if="error">Fout bij laden</div>

        <div v-else>
          <div class="info-section">
            <h3>Info</h3>
            <p>{{ info.locationName }}</p>
            <p>{{ info.address }}</p>
            <p>{{ info.softwareVersion }}</p>
          </div>

          <div v-if="activeSession">
            <div class="info-section active-session">
              <h3>Actieve sessie</h3>
              <p>{{ activeSession.userName }}</p>
            </div>
          </div>

          <div v-else>
            <em>Geen actieve sessie</em>
          </div>

          <div>
            <h3>Geschiedenis</h3>
            <div v-for="s in history" :key="s.id" @click="selectSession(s)">
              {{ s.userName }} - {{ s.totalCost }}
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const visible = ref(false);
const loading = ref(false);
const error = ref(false);

const info = ref({});
const activeSession = ref(null);
const history = ref([]);
const title = ref('');

const API = 'http://127.0.0.1:8001';

async function open(evboxId) {
  visible.value = true;
  loading.value = true;
  error.value = false;

  try {
    const [infoRes, activeRes, historyRes] = await Promise.all([
      fetch(`${API}/laadpaal/${evboxId}/info`),
      fetch(`${API}/laadpaal/${evboxId}/active-session`),
      fetch(`${API}/laadpaal/${evboxId}/history`)
    ]);

    info.value = await infoRes.json();
    activeSession.value = await activeRes.json();
    history.value = await historyRes.json();

    title.value = `Laadpaal ${info.value.EVBOXID}`;
  } catch (e) {
    error.value = true;
  } finally {
    loading.value = false;
  }
}

function close() {
  visible.value = false;
}

function selectSession(session) {
  console.log('detail', session);
}

defineExpose({ open });
</script>