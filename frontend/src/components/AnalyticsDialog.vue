<template>
  <div class="dialog-backdrop" @click.self="$emit('close')">
    <div class="dialog dialog-wide" role="dialog" aria-modal="true">
      <div class="dialog-header">
        <h2>Analytics Dashboard</h2>
        <button class="dialog-close" type="button" aria-label="Close" @click="$emit('close')">
          &times;
        </button>
      </div>

      <div class="dialog-body">
        <div v-if="loading" class="loading-overlay">Loading analytics...</div>
        <div v-else-if="error" class="alert alert-error">{{ error }}</div>
        <div v-else class="analytics-grid">
          <div class="chart-card">
            <h3>Job Status Distribution</h3>
            <div class="pie-chart">
              <PieChart
                title="Job status distribution"
                :data="analytics.status_distribution"
                label-key="status"
              />
            </div>
          </div>

          <div class="chart-card">
            <h3>Jobs by City</h3>
            <div class="pie-chart">
              <PieChart
                title="Jobs by city"
                :data="analytics.city_distribution"
                label-key="city"
              />
            </div>
          </div>

          <div class="chart-card">
            <h3>Jobs by State</h3>
            <div class="pie-chart">
              <PieChart
                title="Jobs by state"
                :data="analytics.state_distribution"
                label-key="state"
              />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import PieChart from './PieChart.vue'
import { fetchAnalytics } from '../api/jobs'

export default {
  name: 'AnalyticsDialog',
  components: { PieChart },
  emits: ['close'],
  data() {
    return {
      analytics: {
        status_distribution: [],
        city_distribution: [],
        state_distribution: [],
      },
      loading: true,
      error: '',
    }
  },
  mounted() {
    this.loadAnalytics()
  },
  methods: {
    async loadAnalytics() {
      this.loading = true
      this.error = ''
      try {
        this.analytics = await fetchAnalytics()
      } catch (error) {
        this.error = 'Unable to load analytics. Please try again.'
      } finally {
        this.loading = false
      }
    },
  },
}
</script>
