# Documentação do Banco de Dados

## 1. Visão geral

O CRM Gestão Comercial utiliza MongoDB como banco de dados para persistência das informações da aplicação.

O MongoDB é um banco de dados NoSQL orientado a documentos.

## 2. Conexão

A conexão com o banco de dados é centralizada no backend, através do ficheiro:

`backend/app/database/connection.py`

A configuração de conexão deve ser realizada através das variáveis de ambiente.

## 3. Organização dos dados

O sistema trabalha com informações relacionadas às seguintes áreas:

- Utilizadores.
- Clientes.
- Oportunidades comerciais.

Os dados são armazenados em documentos MongoDB.

## 4. Utilizadores

A aplicação possui utilizadores com diferentes perfis de acesso:

- Administrador.
- Gerente.
- Vendedor.

Os utilizadores possuem informações de identificação e estado de atividade.

## 5. Clientes

A gestão de clientes contempla informações como:

- Nome.
- E-mail.
- Telefone.
- Empresa.
- Documento.
- Observações.
- Responsável comercial.

O sistema permite associar clientes aos vendedores responsáveis.

## 6. Oportunidades comerciais

As oportunidades são utilizadas para organizar os processos comerciais e manter a associação com os respetivos clientes.

As operações são controladas pelas regras de acesso implementadas no backend.

## 7. Persistência e acesso

O backend utiliza a conexão centralizada com o MongoDB para executar as operações necessárias.

A camada de serviços concentra as regras de negócio relacionadas com os dados.

## 8. Configuração

As informações de conexão devem ser configuradas em ficheiros de ambiente.

As credenciais, senhas e chaves privadas não devem ser publicadas no GitHub.

## 9. Considerações técnicas

A utilização do MongoDB permite trabalhar com documentos flexíveis e organizar os dados de acordo com as necessidades da aplicação.

A estrutura de acesso aos dados é mantida no backend, evitando que o frontend aceda diretamente ao banco de dados.