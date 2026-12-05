import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'

export const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 90000,
  headers: {
    'Content-Type': 'application/json',
  },
})

export async function checkHealth() {
  const { data } = await api.get('/health')
  return data
}

export async function startAnalysisJob(payload) {
  const { data } = await api.post('/analyze/start', payload)
  return data
}

export async function getAnalysisJobStatus(jobId) {
  const { data } = await api.get(`/analyze/status/${jobId}`)
  return data
}

export async function analyzeIdeaSync(payload) {
  const { data } = await api.post('/analyze', payload)
  return data
}

export async function getReportById(id) {
  const { data } = await api.get(`/history/${id}`)
  return data
}

export async function listHistory(q = '') {
  const { data } = await api.get('/history', { params: q ? { q } : {} })
  return data
}

export async function evolveIdea(payload) {
  const { data } = await api.post('/evolve', payload)
  return data
}

export async function estimateCost(payload) {
  const { data } = await api.post('/estimate-cost', payload)
  return data
}
