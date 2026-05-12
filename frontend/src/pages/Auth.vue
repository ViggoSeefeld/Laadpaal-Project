<!-- src/pages/Auth.vue -->

<template>
  <div class="wrapper">

    <div class="form-header">
      <div class="logo-container">
        ⚡
        <div class="form-title">
          {{ isLogin ? 'Login' : 'Register' }}
        </div>
      </div>
    </div>

    <!-- LOGIN -->
    <form v-if="isLogin" @submit.prevent="login">

      <input
        v-model="loginForm.email"
        type="email"
        placeholder="Email"
        required
      />

      <input
        v-model="loginForm.password"
        type="password"
        placeholder="Wachtwoord"
        required
        :class="{ error: loginError }"
      />

      <!-- foutmelding -->
      <p v-if="loginError" class="error-message">
        {{ loginError }}
      </p>

      <button>
        Log in
      </button>

      <p>
        Geen account?
        <a href="#" @click.prevent="isLogin = false">
          Sign up
        </a>
      </p>

    </form>

    <!-- REGISTER -->
    <form v-else @submit.prevent="register">

      <input
        v-model="registerForm.firstName"
        placeholder="Naam"
        required
      />

      <input
        v-model="registerForm.lastName"
        placeholder="Achternaam"
        required
      />

      <input
        v-model="registerForm.email"
        type="email"
        placeholder="Email"
        required
      />

      <input
        v-model="registerForm.password"
        type="password"
        placeholder="Wachtwoord"
        required
      />

      <input
        v-model="registerForm.confirmPassword"
        type="password"
        placeholder="Herhaal wachtwoord"
        required
      />

      <button>
        Sign Up
      </button>

      <p>
        Al een account?
        <a href="#" @click.prevent="isLogin = true">
          Log in
        </a>
      </p>

    </form>

  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const isLogin = ref(true)

const loginError = ref('')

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


// 🔐 LOGIN
const login = async () => {

  try {

    const res = await fetch('http://127.0.0.1:8000/login', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(loginForm.value)
    })

    const data = await res.json()

    if (data.success) {

      // foutmelding leegmaken
      loginError.value = ''

      // JWT token opslaan
      localStorage.setItem('user_token', data.token)

      // redirect naar homepage
      router.push('/')

    } else {

      // foutmelding tonen
      loginError.value = 'Email of wachtwoord klopt niet'

    }

  } catch (error) {

    alert("Backend niet bereikbaar")

  }
}


// 📝 REGISTER
const register = async () => {

  await fetch('http://127.0.0.1:8000/register', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(registerForm.value)
  })

  // terug naar login scherm
  isLogin.value = true
}
</script>

<style scoped>

.error-message {
  color: red;
  font-size: 14px;
  margin-top: 5px;
}

.error {
  border: 1px solid red;
}

</style>