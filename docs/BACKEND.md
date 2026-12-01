# Documentação do Backend

## 1. Visão geral

O backend do CRM Gestão Comercial foi desenvolvido utilizando Python e FastAPI.

É responsável pelo processamento das requisições, aplicação das regras de negócio, validação dos dados, autenticação e comunicação com o MongoDB.

## 2. Tecnologias utilizadas

- Python
- FastAPI
- MongoDB
- PyJWT
- Pydantic
- Uvicorn

## 3. Organização do código

O backend está organizado em módulos para separar responsabilidades e facilitar a manutenção.

| Diretório | Responsabilidade |
|---|---|
| `core/` | Segurança e perfis de acesso |
| `database/` | Conexão com MongoDB |
| `models/` | Modelos de dados |
| `routers/` | Endpoints da API |
| `schemas/` | Validação dos dados |
| `services/` | Regras de negócio |

## 4. Autenticação

A autenticação utiliza JSON Web Token (JWT).

O processo envolve:

1. Recebimento das credenciais.
2. Verificação dos dados de autenticação.
3. Geração do token de acesso.
4. Envio do token ao frontend.
5. Validação do token nas rotas protegidas.

O módulo principal de segurança está localizado em:

`backend/app/core/security.py`

## 5. Controle de acesso

O sistema possui três perfis:

- Administrador
- Gerente
- Vendedor

As permissões são verificadas no backend, garantindo que cada perfil aceda apenas aos recursos autorizados.

## 6. Routers da API

Os routers organizam os endpoints por responsabilidade.

| Ficheiro | Função |
|---|---|
| `auth.py` | Autenticação |
| `users.py` | Operações de utilizadores |
| `clients.py` | Gestão de clientes |
| `opportunities.py` | Gestão de oportunidades |

## 7. Camada de serviços

A camada de serviços concentra as regras de negócio da aplicação.

- `auth_service.py`: operações de autenticação.
- `user_service.py`: operações de utilizadores.
- `client_service.py`: regras de gestão de clientes.
- `opportunity_service.py`: regras de gestão de oportunidades.

## 8. Validação de dados

Os schemas definem a estrutura dos dados utilizados pela API.

Estão organizados em:

`backend/app/schemas/`

Incluem estruturas relacionadas com utilizadores, clientes e oportunidades.

## 9. Banco de dados

A aplicação utiliza MongoDB para persistência dos dados.

A conexão é centralizada em:

`backend/app/database/connection.py`

## 10. Documentação da API

A documentação interativa é disponibilizada pelo Swagger UI através do FastAPI:

`http://127.0.0.1:8000/docs`

## 11. Considerações técnicas

A separação entre routers, schemas, services e core permite organizar o código por responsabilidade, facilitando a manutenção e a evolução do sistema.