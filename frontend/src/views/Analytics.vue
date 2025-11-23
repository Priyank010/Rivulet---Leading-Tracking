<template>
  <div class="analytics">
    <div class="container">
      <h1>Analytics</h1>

      <div v-if="loading" class="loading">Loading analytics...</div>
      
      <div v-else>
        <div class="stats-grid">
          <div class="stat-card">
            <h3>Total Leads</h3>
            <p class="stat-value">{{ analytics.total_leads || 0 }}</p>
          </div>
          <div class="stat-card">
            <h3>Today's Leads</h3>
            <p class="stat-value">{{ analytics.today_leads || 0 }}</p>
          </div>
        </div>

        <div class="card">
          <h2>Leads per Form</h2>
          <div v-if="analytics.leads_per_form?.length === 0" class="loading">No data available</div>
          <table v-else class="table">
            <thead>
              <tr>
                <th>Form Name</th>
                <th>Lead Count</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in analytics.leads_per_form" :key="item.id">
                <td>{{ item.form_name || 'Unnamed Form' }}</td>
                <td>{{ item.lead_count }}</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="card">
          <h2>Leads per Day (Last 30 Days)</h2>
          <div v-if="analytics.leads_per_day?.length === 0" class="loading">No data available</div>
          <table v-else class="table">
            <thead>
              <tr>
                <th>Date</th>
                <th>Leads</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in analytics.leads_per_day" :key="item.day">
                <td>{{ formatDate(item.day) }}</td>
                <td>{{ item.count }}</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="card">
          <h2>Leads per Week (Last 12 Weeks)</h2>
          <div v-if="analytics.leads_per_week?.length === 0" class="loading">No data available</div>
          <table v-else class="table">
            <thead>
              <tr>
                <th>Week</th>
                <th>Leads</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in analytics.leads_per_week" :key="item.week">
                <td>{{ item.week }}</td>
                <td>{{ item.count }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const analytics = ref({})
const loading = ref(true)

async function loadAnalytics() {
  loading.value = true
  try {
    const response = await api.get('/leads/analytics/')
    analytics.value = response.data
  } catch (err) {
    console.error('Failed to load analytics:', err)
  } finally {
    loading.value = false
  }
}

function formatDate(dateString) {
  if (!dateString) return 'N/A'
  return new Date(dateString).toLocaleDateString()
}

onMounted(loadAnalytics)
</script>

<style scoped>
.analytics {
  padding: 20px 0;
}

.analytics h1 {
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

.card h2 {
  margin-bottom: 20px;
  color: #1f2937;
}
</style>

