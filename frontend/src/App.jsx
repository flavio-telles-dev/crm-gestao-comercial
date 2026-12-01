
import { useEffect, useState } from 'react'

import {
  BrowserRouter,
  Routes,
  Route,
  NavLink,
  Navigate,
  Outlet,
  useNavigate,
} from 'react-router-dom'

import {
  LayoutDashboard,
  Users,
  Target,
  UserRound,
  TrendingUp,
  DollarSign,
  BriefcaseBusiness,
  LogOut,
  Settings,
} from 'lucide-react'

import { useAuth } from './contexts/AuthContext'
import { getClients } from './services/clientService'

import Login from './pages/Login'
import Clients from './pages/Clients'
import Header from './components/Header'

import './App.css'

function ProtectedRoute() {
  const { user, loading } = useAuth()

  if (loading) {
    return <div className="loading-screen">Carregando...</div>
  }

  return user ? <Outlet /> : <Navigate to="/login" replace />
}

function LoginRoute() {
  const { user, loading } = useAuth()

  if (loading) {
    return <div className="loading-screen">Carregando...</div>
  }

  return user ? <Navigate to="/" replace /> : <Login />
}

function Sidebar() {
  const { user, signOut } = useAuth()
  const navigate = useNavigate()

  function handleLogout() {
    signOut()
    navigate('/login', { replace: true })
  }

  const initials = user?.name
    ? user.name
        .split(' ')
        .map((part) => part[0])
        .slice(0, 2)
        .join('')
        .toUpperCase()
    : 'US'

  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <div className="brand-icon">
          <BriefcaseBusiness size={25} />
        </div>

        <div>
          <h2>CRM Comercial</h2>
          <span>Gestão de vendas</span>
        </div>
      </div>

      <div className="sidebar-section">
        <span className="sidebar-label">MENU PRINCIPAL</span>

        <nav className="sidebar-nav">
          <NavLink
            to="/"
            end
            className={({ isActive }) =>
              isActive ? 'nav-link active' : 'nav-link'
            }
          >
            <LayoutDashboard size={19} />
            <span>Dashboard</span>
          </NavLink>

          <NavLink
            to="/clientes"
            className={({ isActive }) =>
              isActive ? 'nav-link active' : 'nav-link'
            }
          >
            <Users size={19} />
            <span>Clientes</span>
          </NavLink>

          <NavLink
            to="/oportunidades"
            className={({ isActive }) =>
              isActive ? 'nav-link active' : 'nav-link'
            }
          >
            <Target size={19} />
            <span>Oportunidades</span>
          </NavLink>

          <NavLink
            to="/vendedores"
            className={({ isActive }) =>
              isActive ? 'nav-link active' : 'nav-link'
            }
          >
            <UserRound size={19} />
            <span>Vendedores</span>
          </NavLink>
        </nav>
      </div>

      <div className="sidebar-bottom">
        <NavLink
          to="/configuracoes"
          className={({ isActive }) =>
            isActive ? 'nav-link active' : 'nav-link'
          }
        >
          <Settings size={19} />
          <span>Configurações</span>
        </NavLink>

        <div className="sidebar-user">
          <div className="user-avatar">{initials}</div>

          <div className="user-info">
            <strong>{user?.name}</strong>
            <span>{user?.email}</span>
          </div>

          <button
            type="button"
            className="logout-button"
            onClick={handleLogout}
            title="Sair do sistema"
            aria-label="Sair do sistema"
          >
            <LogOut size={18} />
          </button>
        </div>
      </div>
    </aside>
  )
}

function Dashboard() {
  const [totalClients, setTotalClients] = useState('--')
  const [loadingClients, setLoadingClients] = useState(true)

  useEffect(() => {
    async function loadDashboardClients() {
      try {
        setLoadingClients(true)

        const clients = await getClients()

        setTotalClients(clients.length)
      } catch (error) {
        console.error('Erro ao carregar total de clientes:', error)
        setTotalClients('--')
      } finally {
        setLoadingClients(false)
      }
    }

    loadDashboardClients()
  }, [])

  return (
    <>
      <Header
        title="Dashboard"
        description="Acompanhe os principais indicadores comerciais."
      />

      <main className="page-content">
        <div className="welcome-section">
          <div>
            <h2>Bem-vindo ao CRM!</h2>
            <p>Aqui está um resumo da sua operação comercial.</p>
          </div>

          <span className="date-label">Visão geral</span>
        </div>

        <section className="stats-grid">
          <StatCard
            title="Total de clientes"
            value={loadingClients ? '...' : totalClients}
            description="Clientes ativos"
            icon={Users}
            color="blue"
          />

          <StatCard
            title="Oportunidades"
            value="--"
            description="Negociações em andamento"
            icon={Target}
            color="purple"
          />

          <StatCard
            title="Valor em negociação"
            value="R$ --"
            description="Valor total das oportunidades"
            icon={DollarSign}
            color="green"
          />

          <StatCard
            title="Vendedores ativos"
            value="--"
            description="Equipe comercial"
            icon={UserRound}
            color="orange"
          />
        </section>

        <section className="dashboard-grid">
          <div className="content-card">
            <div className="card-heading">
              <div>
                <h3>Oportunidades recentes</h3>
                <p>Acompanhe as negociações comerciais.</p>
              </div>

              <TrendingUp size={21} />
            </div>

            <div className="empty-state">
              <Target size={36} />
              <strong>Nenhuma informação carregada</strong>
              <p>
                Os dados serão exibidos aqui após a integração com a API.
              </p>
            </div>
          </div>

          <div className="content-card">
            <div className="card-heading">
              <div>
                <h3>Atividade comercial</h3>
                <p>Resumo da operação.</p>
              </div>

              <BriefcaseBusiness size={21} />
            </div>

            <div className="empty-state">
              <TrendingUp size={36} />
              <strong>Painel em preparação</strong>
              <p>
                Em breve, você poderá acompanhar os indicadores comerciais.
              </p>
            </div>
          </div>
        </section>
      </main>
    </>
  )
}

function StatCard({ title, value, description, icon: Icon, color }) {
  return (
    <div className="stat-card">
      <div className="stat-card-top">
        <span>{title}</span>

        <div className={`stat-icon ${color}`}>
          <Icon size={21} />
        </div>
      </div>

      <strong className="stat-value">{value}</strong>
      <span className="stat-description">{description}</span>
    </div>
  )
}

function PlaceholderPage({ title, description, icon: Icon }) {
  return (
    <>
      <Header title={title} description={description} />

      <main className="page-content">
        <div className="content-card placeholder-card">
          <Icon size={42} />
          <h2>{title}</h2>
          <p>
            Esta área será implementada nas próximas etapas do projeto.
          </p>
        </div>
      </main>
    </>
  )
}

function AppLayout() {
  return (
    <div className="app-layout">
      <Sidebar />

      <div className="main-area">
        <Routes>
          <Route path="/" element={<Dashboard />} />

          <Route path="/clientes" element={<Clients />} />

          <Route
            path="/oportunidades"
            element={
              <PlaceholderPage
                title="Oportunidades"
                description="Acompanhe suas negociações comerciais."
                icon={Target}
              />
            }
          />

          <Route
            path="/vendedores"
            element={
              <PlaceholderPage
                title="Vendedores"
                description="Consulte a equipe comercial."
                icon={UserRound}
              />
            }
          />

          <Route
            path="/configuracoes"
            element={
              <PlaceholderPage
                title="Configurações"
                description="Configurações do sistema."
                icon={Settings}
              />
            }
          />

          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </div>
    </div>
  )
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<LoginRoute />} />

        <Route element={<ProtectedRoute />}>
          <Route path="/*" element={<AppLayout />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
