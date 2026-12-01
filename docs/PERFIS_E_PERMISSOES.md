# Perfis e Permissões

## 1. Visão geral

O CRM Gestão Comercial implementa controle de acesso baseado em perfis de utilizador.

As permissões são verificadas no backend, garantindo que cada utilizador tenha acesso apenas às operações autorizadas.

## 2. Perfis disponíveis

### Administrador (admin)

Perfil com permissões administrativas.

Pode realizar operações de gestão de utilizadores e aceder aos recursos comerciais permitidos pela aplicação.

### Gerente (manager)

Perfil destinado à gestão comercial.

Possui acesso aos recursos de clientes e oportunidades conforme as regras de autorização implementadas no backend.

### Vendedor (salesperson)

Perfil destinado à operação comercial.

O acesso aos clientes e oportunidades é limitado conforme a responsabilidade comercial atribuída.

## 3. Controle de acesso a clientes

O sistema considera o perfil do utilizador e a responsabilidade atribuída ao cliente.

- Administradores e gerentes podem consultar os clientes conforme as permissões administrativas.
- Vendedores possuem acesso limitado aos clientes sob sua responsabilidade.
- A alteração do vendedor responsável é controlada por perfil.
- Clientes podem ser desativados sem necessidade de eliminação definitiva.
- A reativação de clientes é controlada por permissões.

## 4. Controle de acesso a oportunidades

As oportunidades possuem regras de acesso associadas ao utilizador e ao cliente correspondente.

Os vendedores têm acesso limitado às oportunidades relacionadas com os clientes que lhes foram atribuídos.

Administradores e gerentes possuem acesso mais abrangente, conforme as regras do backend.

## 5. Autenticação

A aplicação utiliza JWT (JSON Web Token) para autenticação.

O token é enviado pelo frontend nas requisições protegidas.

O backend valida o token e identifica o utilizador antes de autorizar o acesso.

## 6. Segurança

As verificações de autorização são realizadas no backend.

A interface não é considerada a única camada de proteção dos recursos.

As operações são autorizadas conforme o perfil e as regras de negócio.

## 7. Objetivo do controle de acesso

O controle de acesso tem como objetivo:

- Proteger informações comerciais.
- Separar responsabilidades entre utilizadores.
- Evitar acessos não autorizados.
- Organizar a gestão da equipa comercial.
- Garantir maior segurança na utilização do CRM.