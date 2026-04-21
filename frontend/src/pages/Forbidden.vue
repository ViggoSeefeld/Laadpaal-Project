<!-- src/pages/Forbidden.vue -->
<template>
  <div class="wrapper">
    <div class="error-code">403</div>
    <div class="error-text">Forbidden page</div>
    <div class="error-desc">
      The page you’re looking for has restricted access and cannot be visited by an unauthorized user.
    </div>
    <router-link to="/" class="btn-home">Return Home</router-link>

    <svg class="illustration" viewBox="0 0 512 512">
      <path fill="currentColor"
        d="M256 32C132.3 32 32 132.3 32 256s100.3 224 224 224 224-100.3 224-224S379.7 32 256 32zm-25 135h50v130h-50V167zm25 230a30 30 0 1 1 0-60 30 30 0 0 1 0 60z"/>
    </svg>
  </div>
</template>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

/* reuse your styles */
.wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
  font-family: 'Poppins', sans-serif;
}
.error-code {
  font-size: 120px;
  font-weight: 700;
  background: linear-gradient(135deg, #00A67E, #164DC8);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
</style>