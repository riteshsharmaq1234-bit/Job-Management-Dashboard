<template>
  <div class="app-shell">
    <header class="app-header">
      <h1>Job Management Dashboard</h1>
      <div class="header-actions">
        <button class="btn btn-secondary" type="button" @click="showAnalytics = true">
          Analytics
        </button>
        <button class="btn btn-primary" type="button" @click="openCreateDialog">
          Create Job
        </button>
      </div>
    </header>

    <div v-if="successMessage" class="alert alert-success">{{ successMessage }}</div>
    <div v-if="loadError" class="alert alert-error">{{ loadError }}</div>

    <div v-if="loading" class="loading-overlay">Loading jobs...</div>

    <div v-else-if="!jobs.length" class="empty-state">
      <p>No jobs yet. Click <strong>Create Job</strong> to add your first posting.</p>
    </div>

    <section v-else class="job-grid">
      <JobCard
        v-for="job in jobs"
        :key="job.id"
        :job="job"
        @edit="openEditDialog"
        @delete="confirmDelete"
        @duplicate="handleDuplicate"
      />
    </section>

    <JobFormDialog
      v-if="showFormDialog"
      :job="selectedJob"
      :choices="choices"
      :submitting="submitting"
      :server-errors="formErrors"
      @close="closeFormDialog"
      @submit="handleSubmit"
    />

    <AnalyticsDialog v-if="showAnalytics" @close="showAnalytics = false" />
  </div>
</template>

<script>
import JobCard from './components/JobCard.vue'
import JobFormDialog from './components/JobFormDialog.vue'
import AnalyticsDialog from './components/AnalyticsDialog.vue'
import {
  createJob,
  deleteJob,
  duplicateJob,
  fetchChoices,
  fetchJobs,
  flattenErrors,
  updateJob,
} from './api/jobs'

export default {
  name: 'App',
  components: {
    JobCard,
    JobFormDialog,
    AnalyticsDialog,
  },
  data() {
    return {
      jobs: [],
      choices: { statuses: [], categories: [] },
      loading: true,
      submitting: false,
      loadError: '',
      successMessage: '',
      showFormDialog: false,
      showAnalytics: false,
      selectedJob: null,
      formErrors: {},
    }
  },
  mounted() {
    this.initialize()
  },
  methods: {
    async initialize() {
      this.loading = true
      this.loadError = ''
      try {
        const [jobs, choices] = await Promise.all([fetchJobs(), fetchChoices()])
        this.jobs = jobs
        this.choices = choices
      } catch (error) {
        this.loadError = 'Failed to load jobs. Ensure the backend and MySQL are running.'
      } finally {
        this.loading = false
      }
    },
    async refreshJobs(message = '') {
      this.jobs = await fetchJobs()
      if (message) {
        this.successMessage = message
        setTimeout(() => {
          this.successMessage = ''
        }, 3000)
      }
    },
    openCreateDialog() {
      this.selectedJob = null
      this.formErrors = {}
      this.showFormDialog = true
    },
    openEditDialog(job) {
      this.selectedJob = job
      this.formErrors = {}
      this.showFormDialog = true
    },
    closeFormDialog() {
      this.showFormDialog = false
      this.selectedJob = null
      this.formErrors = {}
    },
    async handleSubmit(formData) {
      this.submitting = true
      this.formErrors = {}
      try {
        if (this.selectedJob) {
          await updateJob(this.selectedJob.id, formData)
          await this.refreshJobs('Job updated successfully.')
        } else {
          await createJob(formData)
          await this.refreshJobs('Job created successfully.')
        }
        this.closeFormDialog()
      } catch (error) {
        this.formErrors = flattenErrors(error.data)
        if (!Object.keys(this.formErrors).length) {
          this.formErrors = { title: 'Unable to save job. Please review the form and try again.' }
        }
      } finally {
        this.submitting = false
      }
    },
    async confirmDelete(job) {
      const confirmed = window.confirm(`Delete "${job.title}"? This action cannot be undone.`)
      if (!confirmed) {
        return
      }

      try {
        await deleteJob(job.id)
        await this.refreshJobs('Job deleted successfully.')
      } catch (error) {
        this.loadError = 'Failed to delete job.'
      }
    },
    async handleDuplicate(job) {
      try {
        await duplicateJob(job.id)
        await this.refreshJobs('Job duplicated successfully.')
      } catch (error) {
        this.loadError = 'Failed to duplicate job.'
      }
    },
  },
}
</script>
