
import {
  createContext,
  useContext,
  useEffect,
  useState,
} from 'react'

import api from '../services/api'

import {
  login as authenticate,
  logout as clearAuthentication,
  getToken,
} from '../services/authService'

const AuthContext = createContext(null)

const IDLE_LIMIT = 30 * 60 * 1000
const ACTIVITY_KEY = 'crm_last_activity'

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  function signOut() {
    clearAuthentication()
    localStorage.removeItem(ACTIVITY_KEY)
    setUser(null)
  }

  // Recupera a sessão existente ao abrir a aplicação.
  useEffect(() => {
    async function loadUser() {
      const token = getToken()

      if (!token) {
        setLoading(false)
        return
      }

      const lastActivity = Number(
        localStorage.getItem(ACTIVITY_KEY)
      )

      if (
        lastActivity &&
        Date.now() - lastActivity >= IDLE_LIMIT
      ) {
        signOut()
        setLoading(false)
        return
      }

      if (!lastActivity) {
        localStorage.setItem(ACTIVITY_KEY, String(Date.now()))
      }

      try {
        const response = await api.get('/users/me')
        setUser(response.data)
      } catch {
        signOut()
      } finally {
        setLoading(false)
      }
    }

    loadUser()
  }, [])

  // Controla inatividade e renova o token enquanto houver atividade.
  useEffect(() => {
    if (!user) return

    let lastHeartbeat = Date.now()

    function registerActivity() {
      const lastActivity = Number(
        localStorage.getItem(ACTIVITY_KEY)
      )

      if (
        lastActivity &&
        Date.now() - lastActivity >= IDLE_LIMIT
      ) {
        signOut()
        return
      }

      localStorage.setItem(
        ACTIVITY_KEY,
        String(Date.now())
      )
    }

    const activityEvents = [
      'pointerdown',
      'keydown',
      'scroll',
      'touchstart',
    ]

    activityEvents.forEach((event) => {
      window.addEventListener(event, registerActivity)
    })

    const interval = setInterval(async () => {
      const lastActivity = Number(
        localStorage.getItem(ACTIVITY_KEY)
      )

      if (
        !lastActivity ||
        Date.now() - lastActivity >= IDLE_LIMIT
      ) {
        signOut()
        return
      }

      // Renova a sessão a cada 5 minutos, se houver atividade.
      if (Date.now() - lastHeartbeat >= 5 * 60 * 1000) {
        try {
          await api.get('/users/me')
          lastHeartbeat = Date.now()
        } catch (error) {
          if (error.response?.status === 401) {
            signOut()
          }
        }
      }
    }, 15 * 1000)

    return () => {
      activityEvents.forEach((event) => {
        window.removeEventListener(event, registerActivity)
      })

      clearInterval(interval)
    }
  }, [user])

  async function signIn(email, password) {
    await authenticate(email, password)

    localStorage.setItem(
      ACTIVITY_KEY,
      String(Date.now())
    )

    const response = await api.get('/users/me')
    setUser(response.data)

    return response.data
  }

  return (
    <AuthContext.Provider
      value={{
        user,
        loading,
        signIn,
        signOut,
        isAuthenticated: Boolean(user),
      }}
    >
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const context = useContext(AuthContext)

  if (!context) {
    throw new Error(
      'useAuth deve ser utilizado dentro de AuthProvider.'
    )
  }

  return context
}
