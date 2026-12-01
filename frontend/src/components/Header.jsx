
import { Bell, Search, Menu } from 'lucide-react'
import { useAuth } from '../contexts/AuthContext'

export default function Header({ title, description }) {
  const { user } = useAuth()

  const initials = user?.name
    ? user.name
        .split(' ')
        .map((part) => part[0])
        .slice(0, 2)
        .join('')
        .toUpperCase()
    : 'US'

  return (
    <header className="topbar">
      <div className="header-title">
        <button className="mobile-menu" aria-label="Abrir menu">
          <Menu size={22} />
        </button>

        <div>
          <h1>{title}</h1>
          <p>{description}</p>
        </div>
      </div>

      <div className="header-actions">
        <button className="header-search" aria-label="Pesquisar">
          <Search size={19} />
        </button>

        <button className="notification-button" aria-label="Notificações">
          <Bell size={19} />
          <span></span>
        </button>

        <div className="header-avatar">{initials}</div>
      </div>
    </header>
  )
}
