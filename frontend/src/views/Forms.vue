<template>
  <div class="forms">
    <div class="container">
      <div class="page-header">
        <h1>Forms - {{ websiteName }}</h1>
        <div class="header-actions">
          <button @click="showDetectModal = true" class="btn btn-primary">Auto Detect Forms</button>
          <button @click="showManualModal = true" class="btn btn-secondary">Add Form Manually</button>
        </div>
      </div>

      <div v-if="error" class="error">{{ error }}</div>
      <div v-if="success" class="success">{{ success }}</div>

      <div v-if="loading" class="loading">Loading...</div>
      <div v-else-if="forms.length === 0" class="loading">No forms detected. Try auto-detection or add manually.</div>
      
      <div v-else class="forms-list">
        <div v-for="form in forms" :key="form.id" class="form-card">
          <div class="form-header">
            <h3>{{ form.form_name }}</h3>
            <span :class="['badge', form.is_active ? 'badge-success' : 'badge-danger']">
              {{ form.is_active ? 'Active' : 'Inactive' }}
            </span>
          </div>
          <p class="form-url">{{ form.form_url }}</p>
          <div class="form-info">
            <span>Method: {{ form.detection_method }}</span>
            <span>Fields: {{ Object.keys(form.fields_config?.fields || {}).length }}</span>
          </div>
          <div class="form-fields">
            <h4>Detected Fields:</h4>
            <div v-for="field in form.fields_config?.fields || []" :key="field.name" class="field-item">
              <strong>{{ field.name }}</strong> ({{ field.type }}) 
              <span v-if="field.required" class="badge badge-info">Required</span>
            </div>
          </div>
          <div class="form-actions">
            <button @click="toggleActive(form)" class="btn btn-secondary">
              {{ form.is_active ? 'Deactivate' : 'Activate' }}
            </button>
            <button @click="showEmbedScript(form)" class="btn btn-primary">Get Embed Code</button>
            <button @click="deleteForm(form.id)" class="btn btn-danger">Delete</button>
          </div>
        </div>
      </div>

      <!-- Auto Detect Modal -->
      <div v-if="showDetectModal" class="modal-overlay" @click.self="showDetectModal = false">
        <div class="modal">
          <div class="modal-header">
            <h2>Auto Detect Forms</h2>
            <button @click="showDetectModal = false" class="close-btn">&times;</button>
          </div>
          <p>This will scan the website and automatically detect all forms.</p>
          <div class="form-actions">
            <button type="button" @click="showDetectModal = false" class="btn btn-secondary">Cancel</button>
            <button @click="handleAutoDetect" class="btn btn-primary" :disabled="detecting">
              {{ detecting ? 'Detecting...' : 'Detect Forms' }}
            </button>
          </div>
        </div>
      </div>

      <!-- Manual Add Modal -->
      <div v-if="showManualModal" class="modal-overlay" @click.self="showManualModal = false">
        <div class="modal">
          <div class="modal-header">
            <h2>Add Form Manually</h2>
            <button @click="showManualModal = false" class="close-btn">&times;</button>
          </div>
          <form @submit.prevent="handleManualAdd">
            <div class="form-group">
              <label>Form URL</label>
              <input type="url" v-model="newForm.form_url" required class="input" placeholder="https://example.com/contact" />
            </div>
            <div class="form-group">
              <label>Form Name (Optional)</label>
              <input type="text" v-model="newForm.form_name" class="input" placeholder="Contact Form" />
            </div>
            <div class="form-actions">
              <button type="button" @click="showManualModal = false" class="btn btn-secondary">Cancel</button>
              <button type="submit" class="btn btn-primary" :disabled="adding">Add Form</button>
            </div>
          </form>
        </div>
      </div>

      <!-- Embed Script Modal -->
      <div v-if="showEmbedModal" class="modal-overlay" @click.self="showEmbedModal = false">
        <div class="modal">
          <div class="modal-header">
            <h2>Embed Script</h2>
            <button @click="showEmbedModal = false" class="close-btn">&times;</button>
          </div>
          <p>Add this script to the <strong>&lt;head&gt;</strong> section of your website pages:</p>
          <div class="form-group">
            <textarea v-model="embedScript" readonly class="input" rows="10" style="font-family: monospace; font-size: 12px;"></textarea>
          </div>
          <div class="form-actions">
            <button @click="copyScript" class="btn btn-primary">Copy to Clipboard</button>
            <button @click="showEmbedModal = false" class="btn btn-secondary">Close</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../services/api'

const route = useRoute()
const router = useRouter()
const websiteId = computed(() => route.params.id)

const forms = ref([])
const websiteName = ref('')
const loading = ref(true)
const error = ref('')
const success = ref('')
const showDetectModal = ref(false)
const showManualModal = ref(false)
const showEmbedModal = ref(false)
const detecting = ref(false)
const adding = ref(false)
const embedScript = ref('')
const newForm = ref({ form_url: '', form_name: '' })

async function loadWebsite() {
  try {
    const response = await api.get(`/websites/${websiteId.value}/`)
    websiteName.value = response.data.name || response.data.url
  } catch (err) {
    error.value = 'Failed to load website'
  }
}

async function loadForms() {
  loading.value = true
  error.value = ''
  try {
    const response = await api.get(`/websites/forms/?website_id=${websiteId.value}`)
    forms.value = response.data.results || []
  } catch (err) {
    error.value = 'Failed to load forms'
  } finally {
    loading.value = false
  }
}

async function handleAutoDetect() {
  detecting.value = true
  error.value = ''
  success.value = ''
  
  try {
    const response = await api.post(`/websites/${websiteId.value}/detect_forms/`)
    success.value = response.data.message
    showDetectModal.value = false
    await loadForms()
  } catch (err) {
    error.value = err.response?.data?.error || 'Failed to detect forms'
  } finally {
    detecting.value = false
  }
}

async function handleManualAdd() {
  adding.value = true
  error.value = ''
  success.value = ''
  
  try {
    await api.post(`/websites/${websiteId.value}/add_form_manual/`, newForm.value)
    success.value = 'Form added successfully!'
    showManualModal.value = false
    newForm.value = { form_url: '', form_name: '' }
    await loadForms()
  } catch (err) {
    error.value = err.response?.data?.error || 'Failed to add form'
  } finally {
    adding.value = false
  }
}

async function toggleActive(form) {
  try {
    await api.post(`/websites/forms/${form.id}/toggle_active/`)
    await loadForms()
  } catch (err) {
    error.value = 'Failed to toggle form status'
  }
}

async function showEmbedScript(form) {
  try {
    const response = await api.get(`/leads/embed/${form.id}/`)
    embedScript.value = response.data.snippet
    showEmbedModal.value = true
  } catch (err) {
    error.value = 'Failed to load embed script'
  }
}

async function copyScript() {
  await navigator.clipboard.writeText(embedScript.value)
  success.value = 'Script copied to clipboard!'
}

async function deleteForm(id) {
  if (!confirm('Are you sure you want to delete this form?')) return
  
  try {
    await api.delete(`/websites/forms/${id}/`)
    success.value = 'Form deleted successfully!'
    await loadForms()
  } catch (err) {
    error.value = 'Failed to delete form'
  }
}

onMounted(async () => {
  await loadWebsite()
  await loadForms()
})
</script>

<style scoped>
.forms {
  padding: 20px 0;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  flex-wrap: wrap;
  gap: 15px;
}

.page-header h1 {
  color: #1f2937;
}

.header-actions {
  display: flex;
  gap: 10px;
}

.forms-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-card {
  background: white;
  border-radius: 8px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.form-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.form-header h3 {
  margin: 0;
  color: #1f2937;
}

.form-url {
  color: #6b7280;
  font-size: 14px;
  margin-bottom: 12px;
  word-break: break-all;
}

.form-info {
  display: flex;
  gap: 20px;
  margin-bottom: 16px;
  color: #6b7280;
  font-size: 14px;
}

.form-fields {
  margin-bottom: 20px;
  padding: 16px;
  background-color: #f9fafb;
  border-radius: 6px;
}

.form-fields h4 {
  margin-bottom: 12px;
  color: #374151;
  font-size: 14px;
}

.field-item {
  margin-bottom: 8px;
  font-size: 14px;
  color: #6b7280;
}

.form-actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}
</style>

