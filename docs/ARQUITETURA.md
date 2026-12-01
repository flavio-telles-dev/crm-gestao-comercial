
# Arquitetura do CRM Gestão Comercial

## 1. Visão geral

O CRM Gestão Comercial é uma aplicação web Full Stack
desenvolvida para gestão de clientes e oportunidades comerciais.

A solução utiliza uma arquitetura dividida em frontend e backend,
com comunicação através de uma API REST.

## 2. Arquitetura da aplicação

```mermaid
flowchart TD
    A[Utilizador] --> B[Frontend - React e Vite]
    B -->|Requisições HTTP / Axios| C[Backend - FastAPI]
    C --> D[Autenticação e permissões JWT]
    C --> E[Rotas e validações]
    E --> F[Serviços e regras de negócio]
    F --> G[(MongoDB)]
```

## 3. Backend

Tecnologias principais: Python e FastAPI.

O backend concentra a lógica de negócio, autenticação,
validação de dados e comunicação com o banco de dados.

### Organização dos módulos

| Pasta | Responsabilidade |
|---|---|
| `core/` | Segurança e perfis de acesso |
| `database/` | Conexão com MongoDB |
| `models/` | Modelos da aplicação |
| `routers/` | Endpoints da API |
| `schemas/` | Validação e estrutura dos dados |
| `services/` | Regras de negócio |

### Principais routers

- `auth.py`: autenticação.
- `clients.py`: gestão de clientes.
- `opportunities.py`: gestão de oportunidades.
- `users.py`: gestão de utilizadores.

### Serviços

- `auth_service.py`
- `client_service.py`
- `opportunity_service.py`
- `user_service.py`

## 4. Frontend

Tecnologias principais: React, Vite e Axios.

O frontend é responsável pela interface gráfica,
navegação e interação com os utilizadores.

### Organização

| Pasta | Responsabilidade |
|---|---|
| `components/` | Componentes reutilizáveis |
| `contexts/` | Estado global de autenticação |
| `pages/` | Páginas da aplicação |
| `services/` | Comunicação com a API |
| `styles/` | Estilos visuais |

### Principais componentes

- `ClientForm.jsx`: formulário de clientes.
- `Header.jsx`: cabeçalho da aplicação.
- `AuthContext.jsx`: contexto de autenticação.
- `Clients.jsx`: página de gestão de clientes.
- `Login.jsx`: página de autenticação.

### Serviços de comunicação

- `api.js`: configuração do Axios e envio do token.
- `authService.js`: operações de autenticação.
- `clientService.js`: operações de clientes.

## 5. Banco de dados

O MongoDB é utilizado para armazenar os dados da aplicação.

A conexão com o banco de dados é centralizada em:

`backend/app/database/connection.py`

## 6. Segurança e autenticação

A aplicação utiliza autenticação baseada em JWT.

O backend é responsável por:

- Validar os tokens recebidos.
- Identificar o utilizador autenticado.
- Verificar se o utilizador está ativo.
- Aplicar permissões conforme o perfil.
- Proteger os endpoints da API.

Os perfis existentes são administrador, gerente e vendedor.

## 7. Comunicação entre frontend e backend

O frontend realiza requisições HTTP para a API FastAPI.

O Axios centraliza a comunicação e permite enviar o token
de autenticação nas requisições protegidas.

O backend processa as requisições, aplica as regras de negócio
e comunica com o MongoDB quando necessário.

## 8. Considerações sobre a arquitetura

A separação entre frontend, backend, serviços, schemas e routers
facilita a manutenção e evolução do sistema.

Essa organização também permite desenvolver e testar
as diferentes partes da aplicação de forma independente.
