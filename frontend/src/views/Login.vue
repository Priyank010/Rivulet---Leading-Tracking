<template>
  <div class="auth-container">
    <div class="auth-card">
      <h1>Login</h1>
      <div v-if="error" class="error">{{ error }}</div>
      <form @submit.prevent="handleLogin">
        <div class="form-group">
          <label>Email</label>
          <input type="email" v-model="email" required class="input" />
        </div>
        <div class="form-group">
          <label>Password</label>
          <input type="password" v-model="password" required class="input" />
        </div>
        <button type="submit" class="btn btn-primary" :disabled="loading">
          {{ loading ? 'Logging in...' : 'Login' }}
        </button>
      </form>
      <p class="auth-link">
        Don't have an account? <router-link to="/register">Register</router-link>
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
const password = ref('')
const error = ref('')
const loading = ref(false)

async function handleLogin() {
  error.value = ''
  loading.value = true

  try {
    const response = await api.post('http://127.0.0.1:8000/api/auth/login/', {
      email: email.value,
      password: password.value
    })

    authStore.setAuth(response.data.user, response.data.tokens.access)
    router.push('/dashboard')
  } catch (err) {
    console.error('Login error:', err)
    console.error('Error response:', err.response)
    console.error('Error response data:', err.response?.data)
    console.error('Error response status:', err.response?.status)
    console.error('Error response headers:', err.response?.headers)
    
    // Try to get error message from various sources
    let errorMsg = 'Login failed. Please try again.'
    
    if (err.response?.data) {
      if (typeof err.response.data === 'string') {
        // HTML error page - extract text or show generic message
        errorMsg = 'Server error. Check Django console for details.'
        console.error('Received HTML error page:', err.response.data.substring(0, 500))
      } else if (err.response.data.error) {
        errorMsg = err.response.data.error
      } else if (err.response.data.detail) {
        errorMsg = err.response.data.detail
      } else if (err.response.data.traceback) {
        errorMsg = 'Server error. Check console for details.'
        console.error('Traceback:', err.response.data.traceback)
      }
    } else if (err.message) {
      errorMsg = err.message
    }
    
    error.value = errorMsg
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

