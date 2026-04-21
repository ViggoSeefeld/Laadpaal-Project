<template>
  <div v-if="visible" class="popup-model-overlay" @click.self="close">
    <div class="popup-model-box">
      <div class="popup-model-message">{{ message }}</div>
      <button class="popup-model-close" @click="close">OK</button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const visible = ref(false);
const message = ref('');

function show(msg) {
  message.value = msg;
  visible.value = true;
}

function close() {
  visible.value = false;
}

defineExpose({ show });
</script>