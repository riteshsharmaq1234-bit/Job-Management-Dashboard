const API_BASE = '/api'

async function parseResponse(response) {
  const data = await response.json().catch(() => ({}))
  if (!response.ok) {
    const error = new Error('Request failed')
    error.status = response.status
    error.data = data
    throw error
  }
  return data
}

export async function fetchJobs() {
  const response = await fetch(`${API_BASE}/jobs/`)
  return parseResponse(response)
}

export async function fetchJob(id) {
  const response = await fetch(`${API_BASE}/jobs/${id}/`)
  return parseResponse(response)
}

export async function createJob(formData) {
  const response = await fetch(`${API_BASE}/jobs/`, {
    method: 'POST',
    body: formData,
  })
  return parseResponse(response)
}

export async function updateJob(id, formData) {
  const response = await fetch(`${API_BASE}/jobs/${id}/`, {
    method: 'PUT',
    body: formData,
  })
  return parseResponse(response)
}

export async function deleteJob(id) {
  const response = await fetch(`${API_BASE}/jobs/${id}/`, {
    method: 'DELETE',
  })
  if (!response.ok) {
    const data = await response.json().catch(() => ({}))
    const error = new Error('Delete failed')
    error.status = response.status
    error.data = data
    throw error
  }
}

export async function duplicateJob(id) {
  const response = await fetch(`${API_BASE}/jobs/${id}/duplicate/`, {
    method: 'POST',
  })
  return parseResponse(response)
}

export async function fetchAnalytics() {
  const response = await fetch(`${API_BASE}/analytics/`)
  return parseResponse(response)
}

export async function fetchChoices() {
  const response = await fetch(`${API_BASE}/choices/`)
  return parseResponse(response)
}

export function flattenErrors(errorData) {
  if (!errorData || typeof errorData !== 'object') {
    return {}
  }

  const flattened = {}
  for (const [field, messages] of Object.entries(errorData)) {
    if (Array.isArray(messages)) {
      flattened[field] = messages[0]
    } else if (typeof messages === 'string') {
      flattened[field] = messages
    } else if (typeof messages === 'object') {
      const nested = flattenErrors(messages)
      Object.assign(flattened, nested)
    }
  }
  return flattened
}
