<template>
  <div class="leads">
    <div class="container">
      <div class="page-header">
        <h1>Leads</h1>
        <div class="filters">
          <select v-model="filters.form_id" @change="loadLeads" class="input" style="width: auto;">
            <option value="">All Forms</option>
            <option v-for="form in allForms" :key="form.id" :value="form.id">{{ form.form_name }}</option>
          </select>
          <input type="date" v-model="filters.start_date" @change="loadLeads" class="input" style="width: auto;" />
          <input type="date" v-model="filters.end_date" @change="loadLeads" class="input" style="width: auto;" />
        </div>
      </div>

      <div v-if="error" class="error">{{ error }}</div>

      <div v-if="loading" class="loading">Loading...</div>
      <div v-else-if="leads.length === 0" class="loading">No leads found</div>
      
      <div v-else class="card">
        <table class="table">
          <thead>
            <tr>
              <th>Form</th>
              <th>Data</th>
              <th>Source IP</th>
              <th>Date</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="lead in leads" :key="lead.id">
              <td>{{ lead.form?.form_name || 'N/A' }}</td>
              <td>
                <div v-for="(value, key) in lead.data" :key="key" class="lead-field">
                  <strong>{{ key }}:</strong> {{ value }}
                </div>
              </td>
              <td>{{ lead.source_ip || 'N/A' }}</td>
              <td>{{ formatDate(lead.created_at) }}</td>
            </tr>
          </tbody>
        </table>

        <div class="pagination">
          <button @click="loadPage(currentPage - 1)" :disabled="currentPage === 1" class="btn btn-secondary">Previous</button>
          <span>Page {{ currentPage }} of {{ totalPages }}</span>
          <button @click="loadPage(currentPage + 1)" :disabled="currentPage >= totalPages" class="btn btn-secondary">Next</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const leads = ref([])
const allForms = ref([])
const loading = ref(true)
const error = ref('')
const filters = ref({
  form_id: '',
  start_date: '',
  end_date: ''
})
const currentPage = ref(1)
const totalPages = ref(1)

async function loadForms() {
  try {
    const response = await api.get('/websites/forms/')
    allForms.value = response.data.results || []
  } catch (err) {
    console.error('Failed to load forms:', err)
  }
}

async function loadLeads() {
  loading.value = true
  error.value = ''
  
  try {
    const params = new URLSearchParams({
      page: currentPage.value,
      ...filters.value
    })
    
    // Remove empty filters
    Object.keys(filters.value).forEach(key => {
      if (!filters.value[key]) {
        params.delete(key)
      }
    })
    
    const response = await api.get(`/leads/?${params}`)
    leads.value = response.data.results || []
    
    if (response.data.count) {
      totalPages.value = Math.ceil(response.data.count / 20)
    }
  } catch (err) {
    error.value = 'Failed to load leads'
  } finally {
    loading.value = false
  }
}

function loadPage(page) {
  currentPage.value = page
  loadLeads()
}

function formatDate(dateString) {
  return new Date(dateString).toLocaleString()
}

onMounted(async () => {
  await loadForms()
  await loadLeads()
})
</script>

<style scoped>
.leads {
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

.filters {
  display: flex;
  gap: 10px;
  align-items: center;
}

.lead-field {
  margin-bottom: 4px;
  font-size: 14px;
}

.lead-field strong {
  color: #374151;
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 15px;
  margin-top: 20px;
}
</style>

