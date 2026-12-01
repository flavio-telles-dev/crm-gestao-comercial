
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { BriefcaseBusiness, LockKeyhole, Mail } from 'lucide-react'
import { useAuth } from '../contexts/AuthContext'
import '../styles/Login.css'

function Login() {
  const navigate = useNavigate()
  const { signIn } = useAuth()

  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')

    if (!email.trim() || !password) {
      setError('Informe seu e-mail e sua senha.')
      return
    }

    try {
      setLoading(true)

      await signIn(email.trim(), password)

      navigate('/', { replace: true })
    } catch (err) {
      const message = err.response?.data?.detail

      setError(
        message || 'Não foi possível realizar o login. Tente novamente.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="login-page">
      <section className="login-card">
        <div className="login-brand-icon">
          <BriefcaseBusiness size={30} />
        </div>

        <h1>CRM Comercial</h1>
        <p className="login-subtitle">
          Gestão de vendas e relacionamento com clientes
        </p>

        <form onSubmit={handleSubmit} className="login-form">
          <div className="login-field">
            <label htmlFor="email">E-mail</label>
            <div className="login-input-wrapper">
              <Mail size={19} />
              <input
                id="email"
                type="email"
                placeholder="seu@email.com"
                value={email}
                onChange={(event) => setEmail(event.target.value)}
                autoComplete="username"
                required
              />
            </div>
          </div>

          <div className="login-field">
            <label htmlFor="password">Senha</label>
            <div className="login-input-wrapper">
              <LockKeyhole size={19} />
              <input
                id="password"
                type="password"
                placeholder="Digite sua senha"
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                autoComplete="current-password"
                required
              />
            </div>
          </div>

          {error && (
            <div className="login-error" role="alert">
              {error}
            </div>
          )}

          <button
            type="submit"
            className="login-button"
            disabled={loading}
          >
            {loading ? 'Entrando...' : 'Entrar no sistema'}
          </button>
        </form>

        <p className="login-footer">
          CRM Gestão Comercial
        </p>
      </section>
    </main>
  )
}

export default Login
