
import api from './api'

export async function login(email, password) {
  const formData = new URLSearchParams()

  formData.append('username', email)
  formData.append('password', password)

  const response = await api.post('/auth/login', formData, {
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
  })

  localStorage.setItem('crm_token', response.data.access_token)

  return response.data
}

export function logout() {
  localStorage.removeItem('crm_token')
}

export function getToken() {
  return localStorage.getItem('crm_token')
}
