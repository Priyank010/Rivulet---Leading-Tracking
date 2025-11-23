<template>
  <div class="dashboard">
    <div class="container">
      <h1>Dashboard</h1>
      
      <div class="stats-grid">
        <div class="stat-card">
          <h3>Total Websites</h3>
          <p class="stat-value">{{ stats.total_websites || 0 }}</p>
        </div>
        <div class="stat-card">
          <h3>Total Forms</h3>
          <p class="stat-value">{{ stats.total_forms || 0 }}</p>
        </div>
        <div class="stat-card">
          <h3>Total Leads</h3>
          <p class="stat-value">{{ stats.total_leads || 0 }}</p>
        </div>
        <div class="stat-card">
          <h3>Today's Leads</h3>
          <p class="stat-value">{{ stats.today_leads || 0 }}</p>
        </div>
      </div>

      <div class="card">
        <h2>Recent Leads</h2>
        <div v-if="loading" class="loading">Loading...</div>
        <div v-else-if="recentLeads.length === 0" class="loading">No leads yet</div>
        <table v-else class="table">
          <thead>
            <tr>
              <th>Form</th>
              <th>Data</th>
              <th>Date</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="lead in recentLeads" :key="lead.id">
              <td>{{ lead.form?.form_name || 'N/A' }}</td>
              <td>
                <div v-for="(value, key) in lead.data" :key="key" class="lead-field">
                  <strong>{{ key }}:</strong> {{ value }}
                </div>
              </td>
              <td>{{ formatDate(lead.created_at) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const stats = ref({})
const recentLeads = ref([])
const loading = ref(true)

async function loadDashboard() {
  try {
    // Load stats
    const [websitesRes, leadsRes] = await Promise.all([
      api.get('/websites/'),
      api.get('/leads/?page_size=5')
    ])

    const totalForms = websitesRes.data.results.reduce((sum, site) => sum + (site.form_count || 0), 0)
    
    stats.value = {
      total_websites: websitesRes.data.count || 0,
      total_forms: totalForms,
      total_leads: leadsRes.data.count || 0,
      today_leads: 0 // Will be updated from analytics
    }

    recentLeads.value = leadsRes.data.results || []

    // Load analytics for today's leads
    try {
      const analyticsRes = await api.get('/leads/analytics/')
      stats.value.today_leads = analyticsRes.data.today_leads || 0
      stats.value.total_leads = analyticsRes.data.total_leads || 0
    } catch (e) {
      console.error('Failed to load analytics:', e)
    }
  } catch (error) {
    console.error('Failed to load dashboard:', error)
  } finally {
    loading.value = false
  }
}

function formatDate(dateString) {
  return new Date(dateString).toLocaleString()
}

onMounted(loadDashboard)
</script>

<style scoped>
.dashboard {
  padding: 20px 0;
}

.dashboard h1 {
  margin-bottom: 30px;
  color: #1f2937;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background: white;
  border-radius: 8px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.stat-card h3 {
  font-size: 14px;
  color: #6b7280;
  margin-bottom: 8px;
  font-weight: 500;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #3b82f6;
}

.lead-field {
  margin-bottom: 4px;
  font-size: 14px;
}

.lead-field strong {
  color: #374151;
}
</style>

