# Documentação do Frontend

## 1. Visão geral

O frontend do CRM Gestão Comercial foi desenvolvido com React e Vite.

É responsável pela interface gráfica, navegação, apresentação dos dados e interação dos utilizadores com as funcionalidades do sistema.

## 2. Tecnologias utilizadas

- React
- JavaScript
- Vite
- Axios
- React Router DOM
- Lucide React
- CSS

## 3. Estrutura do projeto

```text
frontend/
├── public/
├── src/
│   ├── assets/
│   ├── components/
│   ├── contexts/
│   ├── pages/
│   ├── services/
│   ├── styles/
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
├── package.json
└── vite.config.js
```

## 4. Componentes

A pasta `components/` contém componentes reutilizáveis.

- `ClientForm.jsx`: formulário de cadastro e edição de clientes.
- `Header.jsx`: cabeçalho da aplicação.

## 5. Páginas

A pasta `pages/` contém as páginas principais:

- `Login.jsx`: autenticação dos utilizadores.
- `Clients.jsx`: listagem e gestão de clientes.

## 6. Contexto de autenticação

O ficheiro `AuthContext.jsx` centraliza o estado de autenticação.

É responsável por disponibilizar informações do utilizador autenticado e operações de entrada e saída da aplicação.

## 7. Serviços

A pasta `services/` concentra a comunicação com o backend.

- `api.js`: configuração do Axios, envio do token e tratamento do token renovado.
- `authService.js`: operações de autenticação.
- `clientService.js`: operações relacionadas com clientes.

## 8. Gestão de requisições

O Axios é utilizado para comunicar com a API FastAPI.

A configuração centralizada permite enviar o token JWT nas requisições protegidas.

## 9. Estilos

A aplicação utiliza CSS para organizar a apresentação visual.

Os principais ficheiros são:

- `App.css`
- `index.css`
- `styles/Clients.css`
- `styles/Login.css`

## 10. Execução

Para iniciar o frontend:

```bash
cd frontend
npm install
npm run dev
```

A aplicação fica disponível em:

http://localhost:5173/

## 11. Considerações técnicas

A separação entre componentes, páginas, contextos, serviços e estilos facilita a manutenção e a evolução da interface.