<template>
  <div class="websites">
    <div class="container">
      <div class="page-header">
        <h1>Websites</h1>
        <button @click="showAddModal = true" class="btn btn-primary">Add Website</button>
      </div>

      <div v-if="error" class="error">{{ error }}</div>
      <div v-if="success" class="success">{{ success }}</div>

      <div v-if="loading" class="loading">Loading...</div>
      <div v-else-if="websites.length === 0" class="loading">No websites yet. Add your first website!</div>
      
      <div v-else class="websites-grid">
        <div v-for="website in websites" :key="website.id" class="website-card">
          <h3>{{ website.name || website.url }}</h3>
          <p class="website-url">{{ website.url }}</p>
          <div class="website-token" v-if="website.token">
            <strong>Token:</strong> <code>{{ website.token }}</code>
          </div>
          <div class="website-stats">
            <span>{{ website.form_count || 0 }} Forms</span>
          </div>
          <div class="website-actions">
            <router-link :to="`/websites/${website.id}/forms`" class="btn btn-primary">Manage Forms</router-link>
            <button @click="deleteWebsite(website.id)" class="btn btn-danger">Delete</button>
          </div>
        </div>
      </div>

      <!-- Add Website Modal -->
      <div v-if="showAddModal" class="modal-overlay" @click.self="showAddModal = false">
        <div class="modal">
          <div class="modal-header">
            <h2>Add Website</h2>
            <button @click="showAddModal = false" class="close-btn">&times;</button>
          </div>
          <form @submit.prevent="handleAddWebsite">
            <div class="form-group">
              <label>Website URL</label>
              <input type="url" v-model="newWebsite.url" required class="input" placeholder="https://example.com" />
            </div>
            <div class="form-group">
              <label>Website Name (Optional)</label>
              <input type="text" v-model="newWebsite.name" class="input" placeholder="My Website" />
            </div>
            <div class="form-actions">
              <button type="button" @click="showAddModal = false" class="btn btn-secondary">Cancel</button>
              <button type="submit" class="btn btn-primary" :disabled="adding">Add Website</button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const websites = ref([])
const loading = ref(true)
const error = ref('')
const success = ref('')
const showAddModal = ref(false)
const adding = ref(false)
const newWebsite = ref({ url: '', name: '' })

async function loadWebsites() {
  loading.value = true
  error.value = ''
  try {
    const response = await api.get('/websites/')
    websites.value = response.data.results || []
  } catch (err) {
    error.value = 'Failed to load websites'
  } finally {
    loading.value = false
  }
}

async function handleAddWebsite() {
  adding.value = true
  error.value = ''
  success.value = ''
  
  try {
    await api.post('/websites/', newWebsite.value)
    success.value = 'Website added successfully!'
    showAddModal.value = false
    newWebsite.value = { url: '', name: '' }
    await loadWebsites()
  } catch (err) {
    error.value = err.response?.data?.error || 'Failed to add website'
  } finally {
    adding.value = false
  }
}

async function deleteWebsite(id) {
  if (!confirm('Are you sure you want to delete this website?')) return
  
  try {
    await api.delete(`/websites/${id}/`)
    success.value = 'Website deleted successfully!'
    await loadWebsites()
  } catch (err) {
    error.value = 'Failed to delete website'
  }
}

onMounted(loadWebsites)
</script>

<style scoped>
.websites {
  padding: 20px 0;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.page-header h1 {
  color: #1f2937;
}

.websites-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.website-card {
  background: white;
  border-radius: 8px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.website-card h3 {
  margin-bottom: 8px;
  color: #1f2937;
}

.website-url {
  color: #6b7280;
  font-size: 14px;
  margin-bottom: 16px;
  word-break: break-all;
}

.website-token {
  margin-bottom: 12px;
  padding: 8px;
  background-color: #f9fafb;
  border-radius: 4px;
  font-size: 13px;
}

.website-token code {
  background-color: #e5e7eb;
  padding: 2px 6px;
  border-radius: 3px;
  font-family: monospace;
  color: #1f2937;
}

.website-stats {
  margin-bottom: 16px;
  color: #3b82f6;
  font-weight: 500;
}

.website-actions {
  display: flex;
  gap: 10px;
}

.website-actions .btn {
  flex: 1;
}
</style>

