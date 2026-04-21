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
    <form v-if="isLogin" @submit.prevent="login">
      <input v-model="loginForm.email" placeholder="Email" required />
      <input v-model="loginForm.password" type="password" placeholder="Wachtwoord" required />
      <button>Log in</button>

      <p>Geen account? <a href="#" @click.prevent="isLogin=false">Sign up</a></p>
    </form>

    <!-- REGISTER -->
    <form v-else @submit.prevent="register">
      <input v-model="registerForm.firstName" placeholder="Naam" required />
      <input v-model="registerForm.lastName" placeholder="Achternaam" required />
      <input v-model="registerForm.email" placeholder="Email" required />
      <input v-model="registerForm.password" type="password" placeholder="Wachtwoord" required />
      <input v-model="registerForm.confirmPassword" type="password" placeholder="Herhaal wachtwoord" required />

      <button>Sign Up</button>

      <p>Al een account? <a href="#" @click.prevent="isLogin=true">Log in</a></p>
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
  const res = await fetch('http://localhost:8080/login', {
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
  await fetch('http://localhost:8081/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(registerForm.value)
  })

  isLogin.value = true
}
</script>