<template>
  <div class="dialog-backdrop" @click.self="$emit('close')">
    <div class="dialog" role="dialog" aria-modal="true">
      <div class="dialog-header">
        <h2>{{ isEditing ? 'Edit Job' : 'Create Job' }}</h2>
        <button class="dialog-close" type="button" aria-label="Close" @click="$emit('close')">
          &times;
        </button>
      </div>

      <form class="dialog-body" @submit.prevent="handleSubmit">
        <div class="form-grid">
          <div class="form-field" :class="{ 'has-error': errors.status }">
            <label for="status">Status</label>
            <select
              id="status"
              v-model="form.status"
              class="multi-select"
              multiple
              required
              @change="onMultiSelectChange('status', $event)"
            >
              <option v-for="option in choices.statuses" :key="option.value" :value="option.value">
                {{ option.label }}
              </option>
            </select>
            <span v-if="errors.status" class="field-error">{{ errors.status }}</span>
          </div>

          <div class="form-field" :class="{ 'has-error': errors.category }">
            <label for="category">Job Category</label>
            <select
              id="category"
              v-model="form.category"
              class="multi-select"
              multiple
              required
              @change="onMultiSelectChange('category', $event)"
            >
              <option
                v-for="option in choices.categories"
                :key="option.value"
                :value="option.value"
              >
                {{ option.label }}
              </option>
            </select>
            <span v-if="errors.category" class="field-error">{{ errors.category }}</span>
          </div>

          <div class="form-field form-field-full" :class="{ 'has-error': errors.title }">
            <label for="title">Job Title</label>
            <input id="title" v-model.trim="form.title" type="text" required />
            <span v-if="errors.title" class="field-error">{{ errors.title }}</span>
          </div>

          <div class="form-field form-field-full" :class="{ 'has-error': errors.address }">
            <label for="address">Address</label>
            <input id="address" v-model.trim="form.address" type="text" required />
            <span v-if="errors.address" class="field-error">{{ errors.address }}</span>
          </div>

          <div class="form-field" :class="{ 'has-error': errors.city }">
            <label for="city">City</label>
            <input id="city" v-model.trim="form.city" type="text" required />
            <span v-if="errors.city" class="field-error">{{ errors.city }}</span>
          </div>

          <div class="form-field" :class="{ 'has-error': errors.state }">
            <label for="state">State</label>
            <input id="state" v-model.trim="form.state" type="text" required />
            <span v-if="errors.state" class="field-error">{{ errors.state }}</span>
          </div>

          <div class="form-field" :class="{ 'has-error': errors.start_date }">
            <label for="start_date">Start Date</label>
            <input id="start_date" v-model="form.start_date" type="date" required />
            <span v-if="errors.start_date" class="field-error">{{ errors.start_date }}</span>
          </div>

          <div class="form-field" :class="{ 'has-error': errors.end_date }">
            <label for="end_date">End Date</label>
            <input id="end_date" v-model="form.end_date" type="date" required />
            <span v-if="errors.end_date" class="field-error">{{ errors.end_date }}</span>
          </div>

          <div class="form-field form-field-full" :class="{ 'has-error': errors.description }">
            <label for="description">Description</label>
            <textarea id="description" v-model.trim="form.description" required></textarea>
            <span v-if="errors.description" class="field-error">{{ errors.description }}</span>
          </div>

          <div class="form-field form-field-full" :class="{ 'has-error': errors.profile_picture }">
            <label for="profile_picture">Job Profile Picture</label>
            <input
              id="profile_picture"
              type="file"
              accept="image/jpeg,image/png,image/gif,image/webp"
              :required="!isEditing"
              @change="onFileChange"
            />
            <img
              v-if="imagePreview"
              class="image-preview"
              :src="imagePreview"
              alt="Selected profile preview"
            />
            <span v-if="errors.profile_picture" class="field-error">{{ errors.profile_picture }}</span>
          </div>
        </div>

        <div class="dialog-footer">
          <button class="btn btn-outline" type="button" @click="$emit('close')">Cancel</button>
          <button class="btn btn-primary" type="submit" :disabled="submitting">
            {{ submitting ? 'Saving...' : isEditing ? 'Update Job' : 'Create Job' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
const EMPTY_FORM = () => ({
  title: '',
  status: '',
  category: '',
  address: '',
  city: '',
  state: '',
  start_date: '',
  end_date: '',
  description: '',
  profile_picture: null,
})

export default {
  name: 'JobFormDialog',
  props: {
    job: {
      type: Object,
      default: null,
    },
    choices: {
      type: Object,
      required: true,
    },
    submitting: {
      type: Boolean,
      default: false,
    },
    serverErrors: {
      type: Object,
      default: () => ({}),
    },
  },
  emits: ['close', 'submit'],
  data() {
    return {
      form: EMPTY_FORM(),
      localErrors: {},
      imagePreview: '',
    }
  },
  computed: {
    isEditing() {
      return Boolean(this.job)
    },
    errors() {
      return { ...this.localErrors, ...this.serverErrors }
    },
  },
  watch: {
    job: {
      immediate: true,
      handler(value) {
        this.resetForm(value)
      },
    },
    serverErrors() {
      this.localErrors = {}
    },
  },
  methods: {
    resetForm(job) {
      this.localErrors = {}
      if (!job) {
        this.form = EMPTY_FORM()
        this.imagePreview = ''
        return
      }

      this.form = {
        title: job.title,
        status: job.status,
        category: job.category,
        address: job.address,
        city: job.city,
        state: job.state,
        start_date: job.start_date,
        end_date: job.end_date,
        description: job.description,
        profile_picture: null,
      }
      this.imagePreview = job.profile_picture_url || ''
    },
    onMultiSelectChange(field, event) {
      const selected = Array.from(event.target.selectedOptions).map((option) => option.value)
      this.form[field] = selected[selected.length - 1] || ''
    },
    onFileChange(event) {
      const file = event.target.files[0]
      this.form.profile_picture = file || null
      this.localErrors.profile_picture = ''

      if (!file) {
        this.imagePreview = this.job?.profile_picture_url || ''
        return
      }

      const allowedTypes = ['image/jpeg', 'image/png', 'image/gif', 'image/webp']
      if (!allowedTypes.includes(file.type)) {
        this.localErrors.profile_picture = 'Please upload a valid image (JPG, PNG, GIF, WEBP).'
        this.imagePreview = ''
        return
      }

      if (file.size > 5 * 1024 * 1024) {
        this.localErrors.profile_picture = 'Image size must not exceed 5 MB.'
        this.imagePreview = ''
        return
      }

      this.imagePreview = URL.createObjectURL(file)
    },
    validateForm() {
      const errors = {}

      if (!this.form.title) errors.title = 'Job title is required.'
      if (!this.form.status) errors.status = 'Status is required.'
      if (!this.form.category) errors.category = 'Job category is required.'
      if (!this.form.address) errors.address = 'Address is required.'
      if (!this.form.city) errors.city = 'City is required.'
      if (!this.form.state) errors.state = 'State is required.'
      if (!this.form.start_date) errors.start_date = 'Start date is required.'
      if (!this.form.end_date) errors.end_date = 'End date is required.'
      if (!this.form.description) errors.description = 'Description is required.'

      if (this.form.start_date && this.form.end_date && this.form.end_date < this.form.start_date) {
        errors.end_date = 'End date cannot be earlier than start date.'
      }

      if (!this.isEditing && !this.form.profile_picture) {
        errors.profile_picture = 'Profile picture is required.'
      }

      this.localErrors = errors
      return Object.keys(errors).length === 0
    },
    handleSubmit() {
      if (!this.validateForm()) {
        return
      }

      const formData = new FormData()
      formData.append('title', this.form.title)
      formData.append('status', this.form.status)
      formData.append('category', this.form.category)
      formData.append('address', this.form.address)
      formData.append('city', this.form.city)
      formData.append('state', this.form.state)
      formData.append('start_date', this.form.start_date)
      formData.append('end_date', this.form.end_date)
      formData.append('description', this.form.description)

      if (this.form.profile_picture) {
        formData.append('profile_picture', this.form.profile_picture)
      }

      this.$emit('submit', formData)
    },
  },
}
</script>
