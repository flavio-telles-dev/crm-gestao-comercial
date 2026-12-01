
import { useEffect, useState } from 'react'
import { Search, Plus, Users, RefreshCw, Pencil } from 'lucide-react'
import Header from '../components/Header'
import ClientForm from '../components/ClientForm'
import {
  getClients,
  createClient,
  getSalespeople,
  updateClient,
} from '../services/clientService'
import { useAuth } from '../contexts/AuthContext'
import '../styles/Clients.css'

export default function Clients() {
  const { user } = useAuth()

  const [clients, setClients] = useState([])
  const [salespeople, setSalespeople] = useState([])
  const [loading, setLoading] = useState(true)
  const [loadingSalespeople, setLoadingSalespeople] = useState(false)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState('')
  const [salespeopleError, setSalespeopleError] = useState('')
  const [search, setSearch] = useState('')
  const [showForm, setShowForm] = useState(false)
  const [clientToEdit, setClientToEdit] = useState(null)

  const canAssignSalesperson =
    user?.role === 'admin' || user?.role === 'manager'

  useEffect(() => {
    loadClients()

    if (canAssignSalesperson) {
      loadSalespeople()
    }
  }, [user?.role])

  async function loadClients() {
    try {
      setLoading(true)
      setError('')
      const data = await getClients()
      setClients(data)
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        'Não foi possível carregar os clientes.'
      )
    } finally {
      setLoading(false)
    }
  }

  async function loadSalespeople() {
    try {
      setLoadingSalespeople(true)
      setSalespeopleError('')
      const data = await getSalespeople()
      setSalespeople(data)
    } catch (err) {
      setSalespeopleError(
        err.response?.data?.detail ||
        'Não foi possível carregar os vendedores.'
      )
    } finally {
      setLoadingSalespeople(false)
    }
  }

  async function handleCreateClient(clientData) {
    try {
      setSaving(true)
      const newClient = await createClient(clientData)
      setClients((current) => [newClient, ...current])
      setShowForm(false)
    } finally {
      setSaving(false)
    }
  }

  async function handleUpdateClient(clientData) {
    if (!clientToEdit) return

    try {
      setSaving(true)

      const updatedClient = await updateClient(
        clientToEdit.id,
        clientData
      )

      setClients((current) =>
        current.map((client) =>
          client.id === updatedClient.id ? updatedClient : client
        )
      )

      setClientToEdit(null)
    } finally {
      setSaving(false)
    }
  }

  function getResponsibleName(client) {
    if (!client.responsible_user_id) {
      return 'Não atribuído'
    }

    if (client.responsible_user_id === user?.id) {
      return user.name
    }

    const salesperson = salespeople.find(
      (item) => item.id === client.responsible_user_id
    )

    return salesperson?.name || 'Vendedor não localizado'
  }

  const filteredClients = clients.filter((client) => {
    const term = search.toLowerCase()

    return (
      client.name?.toLowerCase().includes(term) ||
      client.company?.toLowerCase().includes(term) ||
      client.email?.toLowerCase().includes(term) ||
      client.phone?.toLowerCase().includes(term)
    )
  })

  return (
    <>
      <Header
        title="Clientes"
        description="Gerencie seus clientes e contatos comerciais."
      />

      <main className="page-content clients-page">
        <section className="clients-toolbar">
          <div className="clients-summary">
            <div className="clients-summary-icon">
              <Users size={22} />
            </div>

            <div>
              <strong>{clients.length}</strong>
              <span>Clientes ativos</span>
            </div>
          </div>

          <button
            className="primary-button"
            type="button"
            onClick={() => setShowForm(true)}
          >
            <Plus size={18} />
            Novo cliente
          </button>
        </section>

        <section className="content-card clients-card">
          <div className="clients-card-heading">
            <div>
              <h3>Todos os clientes</h3>
              <p>Consulte os clientes cadastrados no sistema.</p>
            </div>

            <button
              className="refresh-button"
              type="button"
              onClick={loadClients}
              disabled={loading}
              title="Atualizar lista"
            >
              <RefreshCw size={18} />
            </button>
          </div>

          <div className="clients-search">
            <Search size={19} />

            <input
              type="text"
              placeholder="Buscar por nome, empresa, e-mail ou telefone..."
              value={search}
              onChange={(event) => setSearch(event.target.value)}
            />
          </div>

          {loading ? (
            <div className="clients-message">
              Carregando clientes...
            </div>
          ) : error ? (
            <div className="clients-message clients-error">
              {error}
              <button type="button" onClick={loadClients}>
                Tentar novamente
              </button>
            </div>
          ) : filteredClients.length === 0 ? (
            <div className="clients-message">
              {search
                ? 'Nenhum cliente encontrado para essa pesquisa.'
                : 'Nenhum cliente cadastrado.'}
            </div>
          ) : (
            <div className="clients-table-wrapper">
              <table className="clients-table">
                <thead>
                  <tr>
                    <th>Nome</th>
                    <th>Empresa</th>
                    <th>E-mail</th>
                    <th>Telefone</th>
                    <th>Vendedor responsável</th>
                    <th>Cadastro</th>
                    <th>Ações</th>
                  </tr>
                </thead>

                <tbody>
                  {filteredClients.map((client) => (
                    <tr key={client.id}>
                      <td>
                        <strong>{client.name}</strong>
                      </td>
                      <td>{client.company || '—'}</td>
                      <td>{client.email || '—'}</td>
                      <td>{client.phone || '—'}</td>
                      <td>{getResponsibleName(client)}</td>
                      <td>
                        {new Date(client.created_at).toLocaleDateString(
                          'pt-BR'
                        )}
                      </td>
                      <td>
                        <button
                          type="button"
                          className="client-edit-button"
                          title="Editar cliente"
                          aria-label={`Editar ${client.name}`}
                          onClick={() => {
                            console.log('CLIENTE PARA EDIÇÃO:', client)
                            setClientToEdit(client)
                          }}
                        >
                          <Pencil size={16} />
                          <span>Editar</span>
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </section>
      </main>

      {showForm && (
        <ClientForm
          onSubmit={handleCreateClient}
          onCancel={() => setShowForm(false)}
          saving={saving}
          user={user}
          salespeople={salespeople}
          loadingSalespeople={loadingSalespeople}
          salespeopleError={salespeopleError}
        />
      )}

      {clientToEdit && (
        <ClientForm
          key={clientToEdit.id}
          initialClient={clientToEdit}
          isEditing
          onSubmit={handleUpdateClient}
          onCancel={() => setClientToEdit(null)}
          saving={saving}
          user={user}
          salespeople={salespeople}
          loadingSalespeople={loadingSalespeople}
          salespeopleError={salespeopleError}
        />
      )}
    </>
  )
}
