
import api from './api'

export async function getClients() {
  const response = await api.get('/clients/')
  return response.data
}

export async function createClient(clientData) {
  const response = await api.post('/clients/', clientData)
  return response.data
}

export async function getSalespeople() {
  const response = await api.get('/users/salespeople')
  return response.data
}

export async function updateClient(clientId, clientData) {
  const response = await api.patch(`/clients/${clientId}`, clientData)
  return response.data
}
