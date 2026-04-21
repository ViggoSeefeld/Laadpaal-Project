<template>
  <div class="date-filter-container">
    <label>Periode:</label>
    <input type="date" v-model="start" />
    <span class="date-filter-separator">t/m</span>
    <input type="date" v-model="end" />

    <button class="date-filter-button" @click="apply">Toepassen</button>
    <button class="date-filter-reset" @click="reset">Reset</button>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';

const emit = defineEmits(['change']);

const start = ref('');
const end = ref('');

function today() {
  return new Date().toISOString().split('T')[0];
}

function firstDay() {
  const d = new Date();
  return new Date(d.getFullYear(), d.getMonth(), 1)
    .toISOString()
    .split('T')[0];
}

function apply() {
  emit('change', { start: start.value, end: end.value });
}

function reset() {
  start.value = firstDay();
  end.value = today();
  apply();
}

onMounted(reset);
</script>