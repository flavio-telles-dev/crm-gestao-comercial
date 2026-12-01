
import { useEffect, useState } from 'react'
import { X, Save } from 'lucide-react'

export default function ClientForm({
  onSubmit,
  onCancel,
  saving,
  user,
  salespeople = [],
  loadingSalespeople = false,
  salespeopleError = '',
  initialClient = null,
  isEditing = false,
}) {
  const [formData, setFormData] = useState(() => ({
    name: initialClient?.name || '',
    email: initialClient?.email || '',
    phone: initialClient?.phone || '',
    company: initialClient?.company || '',
    document: initialClient?.document || '',
    notes: initialClient?.notes || '',
    responsible_user_id:
      initialClient?.responsible_user_id || '',
  }))

  const [error, setError] = useState('')

  const canAssignSalesperson =
    user?.role === 'admin' || user?.role === 'manager'

  // Identifica o responsável atual do cliente.
  const originalResponsibleId =
    initialClient?.responsible_user_id ||
    (initialClient?.owner_id === user?.id
      ? user.id
      : salespeople.some(
          (person) => person.id === initialClient?.owner_id
        )
        ? initialClient.owner_id
        : '')

  // Seleciona automaticamente o responsável atual.
  useEffect(() => {
    if (!isEditing || !initialClient) return

    if (originalResponsibleId) {
      setFormData((current) => ({
        ...current,
        responsible_user_id: originalResponsibleId,
      }))
    }
  }, [initialClient, isEditing, originalResponsibleId])

  function handleChange(event) {
    const { name, value } = event.target

    setFormData((current) => ({
      ...current,
      [name]: value,
    }))
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')

    if (formData.name.trim().length < 2) {
      setError('Informe um nome com pelo menos 2 caracteres.')
      return
    }

    if (canAssignSalesperson && !formData.responsible_user_id) {
      setError('Selecione o vendedor responsável pelo cliente.')
      return
    }

    const clientData = {
      name: formData.name.trim(),
      email: formData.email.trim() || null,
      phone: formData.phone.trim() || null,
      notes: formData.notes.trim() || null,
    }

    // Empresa e documento só são enviados no cadastro.
    if (!isEditing) {
      clientData.company = formData.company.trim() || null
      clientData.document = formData.document.trim() || null
    }

    // Só envia o responsável se for um cadastro novo
    // ou se o responsável tiver sido alterado.
    if (canAssignSalesperson) {
      if (
        !isEditing ||
        formData.responsible_user_id !== originalResponsibleId
      ) {
        clientData.responsible_user_id =
          formData.responsible_user_id
      }
    }

    try {
      await onSubmit(clientData)
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        `Não foi possível ${
          isEditing ? 'atualizar' : 'cadastrar'
        } o cliente.`
      )
    }
  }

  return (
    <div className="client-modal-overlay">
      <div className="client-modal">
        <div className="client-modal-header">
          <div>
            <h2>{isEditing ? 'Editar cliente' : 'Novo cliente'}</h2>
            <p>
              {isEditing
                ? 'Altere os dados permitidos do cliente.'
                : 'Preencha os dados para cadastrar um cliente.'}
            </p>
          </div>

          <button
            type="button"
            className="client-modal-close"
            onClick={onCancel}
            disabled={saving}
            aria-label="Fechar formulário"
          >
            <X size={21} />
          </button>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="client-form-body">
            <div className="client-form-field">
              <label htmlFor="client-name">
                Nome completo *
              </label>

              <input
                id="client-name"
                name="name"
                type="text"
                value={formData.name}
                onChange={handleChange}
                placeholder="Nome do cliente"
                minLength={2}
                maxLength={150}
                required
              />
            </div>

            {canAssignSalesperson && (
              <div className="client-form-field">
                <label htmlFor="client-responsible">
                  Vendedor responsável *
                </label>

                <select
                  id="client-responsible"
                  name="responsible_user_id"
                  value={formData.responsible_user_id}
                  onChange={handleChange}
                  required
                  disabled={
                    loadingSalespeople ||
                    salespeople.length === 0
                  }
                >
                  <option value="">
                    {loadingSalespeople
                      ? 'Carregando vendedores...'
                      : 'Selecione um vendedor'}
                  </option>

                  {/* Mostra o administrador atual quando
                      ele próprio é o responsável. */}
                  {isEditing &&
                    initialClient?.responsible_user_id === user?.id && (
                      <option value={user.id}>
                        {user.name} (Administrador atual)
                      </option>
                    )}

                  {isEditing &&
                    !initialClient?.responsible_user_id &&
                    initialClient?.owner_id === user?.id && (
                      <option value={user.id}>
                        {user.name} (Responsável atual)
                      </option>
                    )}

                  {salespeople.map((salesperson) => (
                    <option
                      key={salesperson.id}
                      value={salesperson.id}
                    >
                      {salesperson.name} ({salesperson.email})
                    </option>
                  ))}
                </select>

                {salespeopleError && (
                  <small className="client-form-error">
                    {salespeopleError}
                  </small>
                )}

                {!loadingSalespeople &&
                  !salespeopleError &&
                  salespeople.length === 0 && (
                    <small className="client-form-error">
                      Nenhum vendedor ativo disponível.
                    </small>
                  )}
              </div>
            )}

            <div className="client-form-row">
              <div className="client-form-field">
                <label htmlFor="client-email">
                  E-mail
                </label>

                <input
                  id="client-email"
                  name="email"
                  type="email"
                  value={formData.email}
                  onChange={handleChange}
                  placeholder="cliente@email.com"
                />
              </div>

              <div className="client-form-field">
                <label htmlFor="client-phone">
                  Telefone
                </label>

                <input
                  id="client-phone"
                  name="phone"
                  type="tel"
                  value={formData.phone}
                  onChange={handleChange}
                  placeholder="(00) 00000-0000"
                  maxLength={30}
                />
              </div>
            </div>

            <div className="client-form-field">
              <label htmlFor="client-company">
                Empresa
              </label>

              <input
                id="client-company"
                name="company"
                type="text"
                value={formData.company}
                onChange={handleChange}
                placeholder="Nome da empresa"
                maxLength={150}
                readOnly={isEditing}
                className={
                  isEditing ? 'client-field-locked' : ''
                }
              />

              {isEditing && (
                <small className="client-field-help">
                  A empresa não pode ser alterada após o cadastro.
                </small>
              )}
            </div>

            <div className="client-form-field">
              <label htmlFor="client-document">
                CPF / CNPJ
              </label>

              <input
                id="client-document"
                name="document"
                type="text"
                value={formData.document}
                onChange={handleChange}
                placeholder="Documento do cliente"
                maxLength={30}
                readOnly={isEditing}
                className={
                  isEditing ? 'client-field-locked' : ''
                }
              />

              {isEditing && (
                <small className="client-field-help">
                  O CPF/CNPJ não pode ser alterado após o cadastro.
                </small>
              )}
            </div>

            <div className="client-form-field">
              <label htmlFor="client-notes">
                Observações
              </label>

              <textarea
                id="client-notes"
                name="notes"
                value={formData.notes}
                onChange={handleChange}
                placeholder="Informações adicionais sobre o cliente..."
                rows={4}
                maxLength={2000}
              />
            </div>

            {error && (
              <div className="client-form-error">
                {error}
              </div>
            )}
          </div>

          <div className="client-modal-footer">
            <button
              type="button"
              className="client-cancel-button"
              onClick={onCancel}
              disabled={saving}
            >
              Cancelar
            </button>

            <button
              type="submit"
              className="primary-button"
              disabled={
                saving ||
                (canAssignSalesperson &&
                  (loadingSalespeople || salespeople.length === 0))
              }
            >
              <Save size={17} />

              {saving
                ? 'Salvando...'
                : isEditing
                  ? 'Salvar alterações'
                  : 'Salvar cliente'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
