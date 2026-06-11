<!-- src/pages/Auth.vue -->

<template>
  <div class="wrapper">

    <div class="form-header">
      <div class="logo-container">
        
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
      <p v-if="registerError" class="error-message">
  {{ registerError }}
</p>

<p v-if="registerSuccess" class="success-message">
  {{ registerSuccess }}
</p>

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

const registerError = ref('')
const registerSuccess = ref('')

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


//LOGIN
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
      localStorage.setItem(
  'user_name',
  `${data.firstName} ${data.lastName}`
)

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


// REGISTER
const register = async () => {

  registerError.value = ''
  registerSuccess.value = ''

const allowedDomains = [
  "gmail.com",
  "outlook.com",
  "hotmail.com",
  "yahoo.com",
  "student.han.nl"
]

const domain =
  registerForm.value.email.split("@")[1]

if (!allowedDomains.includes(domain)) {

  registerError.value =
    'Gebruik een geldig e-mailadres'

  return
}

  //wachtwoord lengte
  if (registerForm.value.password.length < 12) {

    registerError.value =
      'Wachtwoord moet minimaal 12 tekens bevatten'

    return
  }

  //wachtwoorden vergelijken
  if (
    registerForm.value.password !==
    registerForm.value.confirmPassword
  ) {

    registerError.value =
      'Wachtwoorden komen niet overeen'

    return
  }

  try {

    const res = await fetch(
      'http://127.0.0.1:8000/register',
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(registerForm.value)
      }
    )

    const data = await res.json()

    if (data.success) {

      registerSuccess.value =
        'Account succesvol aangemaakt!'

      // terug naar login
      isLogin.value = true

    } else {

      registerError.value =
        data.message

    }

  } catch (error) {

    registerError.value =
      'Backend niet bereikbaar'

  }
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
.success-message {
  color: green;
  font-size: 14px;
  margin-top: 5px;
}
</style>