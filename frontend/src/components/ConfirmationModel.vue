<template>
  <div v-if="visible" class="confirmation-model-overlay" @click.self="resolve(false)">
    <div class="confirmation-model-box">
      <div class="confirmation-model-message">{{ message }}</div>
      <div class="confirmation-actions">
        <button class="cancel-btn" @click="resolve(false)">Nee</button>
        <button class="confirm-btn" @click="resolve(true)">Ja</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const visible = ref(false);
const message = ref('');
let resolver = null;

function confirm(msg) {
  message.value = msg;
  visible.value = true;

  return new Promise((resolve) => {
    resolver = resolve;
  });
}

function resolve(result) {
  visible.value = false;
  resolver?.(result);
}

defineExpose({ confirm });
</script>