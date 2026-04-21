<!-- src/pages/NotFound.vue -->
<template>
  <div class="wrapper">
    <div class="error-code">404</div>
    <div class="error-text">Page Not Found</div>
    <div class="error-desc">
      The page you’re looking for might have been removed, had its name changed, or is temporarily unavailable.
    </div>

    <router-link to="/" class="btn-home">Return Home</router-link>

    <svg class="illustration" viewBox="0 0 512 512">
      <path fill="currentColor"
        d="M256 32C132.3 32 32 132.3 32 256s100.3 224 224 224 224-100.3 224-224S379.7 32 256 32zm-25 135h50v130h-50V167zm25 230a30 30 0 1 1 0-60 30 30 0 0 1 0 60z"/>
    </svg>
  </div>
</template>

<style scoped>
/* same styling as 403 */
.wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
}
</style>