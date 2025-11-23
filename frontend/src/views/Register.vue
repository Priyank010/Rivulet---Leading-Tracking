<template>
  <div class="auth-container">
    <div class="auth-card">
      <h1>Register</h1>
      <div v-if="error" class="error">{{ error }}</div>
      <form @submit.prevent="handleRegister">
        <div class="form-group">
          <label>Email</label>
          <input type="email" v-model="email" required class="input" />
        </div>
        <div class="form-group">
          <label>Username</label>
          <input type="text" v-model="username" required class="input" />
        </div>
        <div class="form-group">
          <label>First Name</label>
          <input type="text" v-model="firstName" class="input" />
        </div>
        <div class="form-group">
          <label>Last Name</label>
          <input type="text" v-model="lastName" class="input" />
        </div>
        <div class="form-group">
          <label>Password</label>
          <input type="password" v-model="password" required class="input" />
        </div>
        <div class="form-group">
          <label>Confirm Password</label>
          <input type="password" v-model="password2" required class="input" />
        </div>
        <button type="submit" class="btn btn-primary" :disabled="loading">
          {{ loading ? 'Registering...' : 'Register' }}
        </button>
      </form>
      <p class="auth-link">
        Already have an account? <router-link to="/login">Login</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'

const router = useRouter()
const authStore = useAuthStore()

const email = ref('')
const username = ref('')
const firstName = ref('')
const lastName = ref('')
const password = ref('')
const password2 = ref('')
const error = ref('')
const loading = ref(false)

async function handleRegister() {
  error.value = ''
  
  if (password.value !== password2.value) {
    error.value = 'Passwords do not match'
    return
  }

  loading.value = true

  try {
    const response = await api.post('/auth/register/', {
      email: email.value,
      username: username.value,
      password: password.value,
      password2: password2.value,
      first_name: firstName.value,
      last_name: lastName.value
    })

    authStore.setAuth(response.data.user, response.data.tokens.access)
    router.push('/dashboard')
  } catch (err) {
    console.error('Registration error:', err)
    console.error('Error response:', err.response?.data)
    
    // Show detailed error
    if (err.response?.data) {
      const errors = err.response.data
      // Handle different error formats
      if (errors.error) {
        error.value = errors.error
      } else if (errors.detail) {
        error.value = errors.detail
      } else if (typeof errors === 'object') {
        error.value = Object.values(errors).flat().join(', ') || 'Registration failed'
      } else {
        error.value = 'Registration failed. Please try again.'
      }
      
      // Log traceback if available
      if (errors.traceback) {
        console.error('Traceback:', errors.traceback)
      }
    } else {
      error.value = err.message || 'Registration failed. Please try again.'
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 20px;
}

.auth-card {
  background: white;
  border-radius: 8px;
  padding: 40px;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.auth-card h1 {
  margin-bottom: 24px;
  text-align: center;
  color: #1f2937;
}

.auth-link {
  text-align: center;
  margin-top: 20px;
  color: #6b7280;
}

.auth-link a {
  color: #3b82f6;
  text-decoration: none;
}

.auth-link a:hover {
  text-decoration: underline;
}
</style>

