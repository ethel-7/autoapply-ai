import axios from 'axios'

const BACKEND = (process.env.REACT_APP_BACKEND_URL || 'http://localhost:8000')

export async function applyTask(payload){
  const res = await axios.post(`${BACKEND}/api/apply`, payload)
  return res.data
}

export async function getTaskStatus(taskId){
  const res = await axios.get(`${BACKEND}/api/apply/${taskId}`)
  return res.data
}

export async function scoreMatch(payload){
  const res = await axios.post(`${BACKEND}/api/score`, payload)
  return res.data
}
