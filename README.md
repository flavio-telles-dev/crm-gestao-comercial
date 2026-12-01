# CRM Gestão Comercial

Sistema web de gestão comercial desenvolvido para organizar clientes, oportunidades de negócio e responsabilidades da equipa de vendas.

O projeto foi desenvolvido com foco em boas práticas de desenvolvimento Full Stack, autenticação, controle de acesso por perfil e integração entre frontend e backend.

**Status:** Em desenvolvimento

## Objetivo do projeto

Desenvolver uma aplicação de CRM (Customer Relationship Management) que permita centralizar informações comerciais, organizar clientes e acompanhar oportunidades de negócio, oferecendo diferentes níveis de acesso conforme o perfil do utilizador.

## Funcionalidades

### Gestão de utilizadores e autenticação
- Autenticação de utilizadores.
- Autenticação baseada em JWT.
- Controle de acesso por perfil.
- Verificação de utilizadores ativos.
- Perfis de administrador, gerente e vendedor.

### Gestão de clientes
- Cadastro de clientes.
- Consulta e listagem de clientes.
- Pesquisa de clientes.
- Edição de informações permitidas.
- Exclusão lógica de clientes.
- Reativação de clientes.
- Associação de clientes a vendedores responsáveis.

### Gestão de oportunidades
- Cadastro e gestão de oportunidades comerciais.
- Associação de oportunidades a clientes.
- Controle de permissões conforme o perfil do utilizador.
- Restrição de acesso às oportunidades conforme as responsabilidades comerciais.

### Segurança e permissões
- Proteção de rotas da API.
- Tokens JWT.
- Verificação de permissões no backend.
- Controle de acesso aos dados conforme o perfil do utilizador.

## Tecnologias utilizadas

| Área | Tecnologia |
|---|---|
| Backend | Python |
| Framework Backend | FastAPI |
| Banco de dados | MongoDB |
| Autenticação | JWT |
| Frontend | React |
| Ferramenta Frontend | Vite |
| Requisições HTTP | Axios |
| Ícones | Lucide React |
| Controle de versão | Git e GitHub |

## Arquitetura do projeto

O sistema está organizado em duas aplicações principais:

- **Backend:** responsável pelas regras de negócio, autenticação, permissões e comunicação com o banco de dados.
- **Frontend:** responsável pela interface, navegação e interação com os utilizadores.

## Estrutura do projeto

```text
crm-gestao-comercial/
│
├── backend/
│   └── app/
│       ├── core/
│       ├── database/
│       ├── routers/
│       ├── schemas/
│       ├── services/
│       └── main.py
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── components/
│       ├── contexts/
│       ├── pages/
│       ├── services/
│       └── styles/
│
├── database/
├── docs/
├── .gitignore
└── README.md
```

## Como executar o projeto

### Pré-requisitos

- Python instalado.
- Node.js e npm instalados.
- MongoDB disponível.
- Git instalado.

### 1. Clonar o repositório

```bash
git clone https://github.com/flavio-telles-dev/crm-gestao-comercial.git

cd crm-gestao-comercial
```

### 2. Configurar o backend

Aceda à pasta:

```bash
cd backend
```

Crie e ative o ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Configure as variáveis de ambiente conforme o ficheiro `.env.example`, incluindo as configurações de conexão com o MongoDB e a chave JWT.

Inicie a API:

```bash
uvicorn app.main:app
```

A API ficará disponível em:

```text
http://127.0.0.1:8000
```

Documentação interativa:

```text
http://127.0.0.1:8000/docs
```

### 3. Configurar o frontend

Abra outro terminal e aceda à pasta:

```bash
cd frontend
```

Instale as dependências:

```bash
npm install
```

Inicie a aplicação:

```bash
npm run dev
```

O frontend ficará disponível em:

```text
http://localhost:5173
```

## API

A API foi desenvolvida com FastAPI e disponibiliza documentação interativa através do Swagger.

Principais recursos:

- `/auth/login` — autenticação.
- `/users/me` — consulta do utilizador autenticado.
- `/users/salespeople` — consulta de vendedores disponíveis, conforme permissões.
- Rotas de clientes.
- Rotas de oportunidades.

Consulte `/docs` para visualizar os métodos, parâmetros e respostas disponíveis.

## Segurança

O projeto utiliza autenticação JWT e controle de acesso baseado em perfis.

As permissões são verificadas no backend, evitando que a interface seja a única responsável por controlar o acesso às informações.

As credenciais e variáveis sensíveis são mantidas em ficheiros de ambiente, não devendo ser publicadas no repositório.

## Aprendizados e competências desenvolvidas

Durante o desenvolvimento deste projeto foram trabalhados conceitos de:

- Desenvolvimento Full Stack.
- Construção de APIs REST.
- Integração entre React e FastAPI.
- Modelagem e persistência de dados com MongoDB.
- Autenticação e autorização com JWT.
- Controle de acesso baseado em funções.
- Organização de código em camadas.
- Operações CRUD.
- Controle de versão com Git e GitHub.
- Estruturação de aplicações web.

## Próximas melhorias

- Implementação de testes automatizados.
- Ampliação dos relatórios e indicadores comerciais.
- Melhorias na experiência do utilizador.
- Documentação técnica detalhada.
- Evolução do acompanhamento de oportunidades.

## Autor

**Flávio Telles**

GitHub: https://github.com/flavio-telles-dev

Projeto desenvolvido como parte do portfólio profissional de desenvolvimento Full Stack.