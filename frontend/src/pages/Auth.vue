<!-- src/pages/Auth.vue -->
<template>
  <div class="wrapper">
    <div class="form-header">
      <div class="logo-container">
        ⚡
        <div class="form-title">{{ isLogin ? 'Login' : 'Register' }}</div>
      </div>
    </div>

    <!-- LOGIN -->
    <form class="form login-form active" v-if="isLogin" @submit.prevent="login">
      <div class="input-box">
        <input class="input-field" v-model="loginForm.email" placeholder="Email" required />
      </div>
      <div class="input-box">
        <input class="input-field" v-model="loginForm.password" type="password" placeholder="Wachtwoord" required />
      </div>
      <div class="input-box">
        <button class="btn-submit">Log in</button>
      </div>

      <div class="switch-form">
        <p>Geen account? <a href="#" @click.prevent="isLogin=false">Sign up</a></p>
      </div>
    </form>

    <!-- REGISTER -->
    <form class="form register-form active" v-else @submit.prevent="register">
      <div class="input-box">
        <input class="input-field" v-model="registerForm.firstName" placeholder="Naam" required />
      </div>
      <div class="input-box">
        <input class="input-field" v-model="registerForm.lastName" placeholder="Achternaam" required />
      </div>
      <div class="input-box">
        <input class="input-field" v-model="registerForm.email" placeholder="Email" required />
      </div>
      <div class="input-box">
        <input class="input-field" v-model="registerForm.password" type="password" placeholder="Wachtwoord" required />
      </div>
      <div class="input-box">
        <input class="input-field" v-model="registerForm.confirmPassword" type="password" placeholder="Herhaal wachtwoord" required />
      </div>

      <div class="input-box">
        <button class="btn-submit">Sign Up</button>
      </div>

      <div class="switch-form">
        <p>Al een account? <a href="#" @click.prevent="isLogin=true">Log in</a></p>
      </div>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const isLogin = ref(true)

const loginForm = ref({
  email: '',
  password: ''
})

const registerForm = ref({
  firstName: '',
  lastName: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const login = async () => {
  const res = await fetch('http://localhost:8001/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(loginForm.value)
  })

  const data = await res.json()
  if (data.token) {
    localStorage.setItem('user_token', data.token)
    router.push('/')
  }
}

const register = async () => {
  await fetch('http://localhost:8001/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(registerForm.value)
  })

  isLogin.value = true
}
</script>