# 🚀 API de Clientes: FastAPI + PostgreSQL

Este projeto é uma API RESTful desenvolvida em Python para a gestão e consulta de clientes. O sistema foi construído com foco em alta performance, validação rigorosa de dados e integração robusta com base de dados relacional, simulando um ambiente real de produção.

## 🎯 Objetivo do Projeto
Demonstrar a construção de um sistema Back-end moderno e seguro. A API permite o registo de novos clientes e a listagem dos mesmos, validando as informações de entrada (como a exclusividade do e-mail) antes de as persistir de forma permanente no PostgreSQL.

## 🛠️ Tecnologias Utilizadas
* **Python 3:** Linguagem base do projeto.
* **FastAPI:** Framework web moderno e ultrarrápido para a construção das rotas da API.
* **Uvicorn:** Servidor web ASGI de alta performance.
* **SQLAlchemy & psycopg2:** Para comunicação (ORM) e gestão segura de sessões com o banco de dados.
* **Pydantic:** Para a criação de moldes rigorosos e validação dos dados de entrada.
* **PostgreSQL:** Base de dados relacional para o armazenamento permanente.
* **python-dotenv:** Para a gestão segura de credenciais locais.

## ⚙️ Arquitetura e Funcionalidades
* **Separação de Responsabilidades:** O código está dividido em rotas (`main.py`), modelos de dados (`models.py`) e configuração do motor do banco (`database.py`).
* **Gestão de Sessões:** Implementação do padrão de injeção de dependências (`get_db`) para abrir e fechar as conexões com o banco de forma eficiente, evitando sobrecargas.
* **Validação de Regras de Negócio:** Bloqueio automático de e-mails duplicados com retorno de erro HTTP 400 (Bad Request).
* **Documentação Automática:** Geração interativa do Swagger UI integrada de fábrica.

## 🚀 Como executar este projeto na sua máquina

### 1. Pré-requisitos
Certifique-se de ter o Python e o servidor PostgreSQL instalados.

### 2. Configuração do Ambiente e Instalação
Clone o repositório e instale as ferramentas necessárias:
```bash
git clone [https://github.com/SeuUsuario/sua-api-clientes.git](https://github.com/SeuUsuario/sua-api-clientes.git)
cd sua-api-clientes
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv

3. Configuração da Base de Dados
Crie um banco de dados no PostgreSQL (ex: banco_etl). De seguida, crie um ficheiro .env na raiz do projeto com as suas credenciais seguras:

DB_USER=seu_usuario_postgres
DB_PASSWORD=sua_senha_segura
DB_HOST=localhost
DB_PORT=5432
DB_NAME=banco_etl

4. Ligar o Servidor
Execute o seguinte comando no terminal para colocar a API no ar:

uvicorn main:app --reload

5. Testar e Interagir
Com o servidor a correr, abra o seu navegador de internet e aceda à documentação interativa gerada automaticamente (Swagger UI) para testar os envios e leituras de dados:
👉 http://127.0.0.1:8000/docs