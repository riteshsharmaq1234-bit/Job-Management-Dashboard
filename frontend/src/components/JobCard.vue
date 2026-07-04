<template>
  <article class="job-card">
    <img
      class="job-card-image"
      :src="job.profile_picture_url"
      :alt="`${job.title} profile`"
    />
    <div class="job-card-body">
      <h3 class="job-card-title">{{ job.title }}</h3>
      <div class="job-meta">
        <span class="badge badge-status">{{ job.status }}</span>
        <span class="badge badge-category">{{ job.category }}</span>
      </div>
      <p class="job-detail">{{ job.city }}, {{ job.state }}</p>
      <p class="job-detail">
        {{ formatDate(job.start_date) }} – {{ formatDate(job.end_date) }}
      </p>
      <p class="job-description">{{ job.description }}</p>
    </div>
    <div class="job-card-actions">
      <button class="btn btn-outline" type="button" @click="$emit('edit', job)">Edit Job</button>
      <button class="btn btn-secondary" type="button" @click="$emit('duplicate', job)">
        Duplicate Job
      </button>
      <button class="btn btn-danger" type="button" @click="$emit('delete', job)">Delete Job</button>
    </div>
  </article>
</template>

<script>
export default {
  name: 'JobCard',
  props: {
    job: {
      type: Object,
      required: true,
    },
  },
  emits: ['edit', 'delete', 'duplicate'],
  methods: {
    formatDate(value) {
      return new Date(value).toLocaleDateString()
    },
  },
}
</script>
