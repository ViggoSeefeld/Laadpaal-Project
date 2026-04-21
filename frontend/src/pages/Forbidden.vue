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

/* COLOR VARIABLES */
    :root {
      --primary-color: #008062;
      --secondary-color: #164DC8;
      --background-color: #F5F9FF;
      --shadow-color: rgba(0, 166, 126, 0.1);
      --white-color: #FFF;
      --black-color: #1A1A1A;
      --gradient: linear-gradient(135deg, #00A67E 0%, #164DC8 100%);
      --transition-2s: 0.2s;
    }

    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      font-family: 'Poppins', sans-serif;
    }

    body {
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      background-color: var(--background-color);
    }

    .wrapper {
      position: relative;
      width: 50vw;
      min-height: 60vh;
      background-color: var(--white-color);
      border-radius: 25px;
      padding: 64px 32px;
      box-shadow: 0 15px 35px var(--shadow-color);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      transition: var(--transition-2s);
    }

    .wrapper:hover {
      transform: translateY(-3px);
      box-shadow: 0 20px 40px var(--shadow-color);
    }

    .error-code {
      font-size: 120px;
      font-weight: 700;
      background: var(--gradient);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 10px;
    }

    .error-text {
      font-size: 20px;
      color: var(--secondary-color);
      margin-bottom: 25px;
    }

    .error-desc {
      font-size: 15px;
      color: #555;
      max-width: 380px;
      margin-bottom: 40px;
      line-height: 1.6;
    }

    .btn-home {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      width: 180px;
      height: 50px;
      background: var(--gradient);
      color: var(--white-color);
      font-size: 16px;
      font-weight: 600;
      border: none;
      border-radius: 12px;
      cursor: pointer;
      transition: var(--transition-2s);
      text-decoration: none;
    }

    .btn-home:hover {
      transform: translateY(-2px);
      box-shadow: 0 5px 15px var(--shadow-color);
    }

    .illustration {
      position: absolute;
      bottom: -25px;
      right: -25px;
      width: 180px;
      opacity: 0.08;
      transform: rotate(-10deg);
      pointer-events: none;
    }

    @media only screen and (max-width: 564px) {
      .wrapper {
        width: 90vw;
        padding: 48px 24px;
      }
      .error-code {
        font-size: 80px;
      }
    }
</style>