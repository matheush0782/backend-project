# Projeto Flask MVC

Projeto acadêmico desenvolvido para a disciplina de **Back-end Framework**, com base no guia *Criando um Projeto Flask MVC do Zero*, fornecido pelo professor.

O objetivo é reproduzir uma aplicação web utilizando Python e Flask, seguindo a arquitetura MVC (Model-View-Controller), com integração a um banco de dados relacional MySQL e persistência de dados.

## Objetivo do projeto

O sistema apresenta uma estrutura de gerenciamento de usuários, permitindo o cadastro de contas, autenticação, acesso ao perfil e gerenciamento administrativo dos usuários cadastrados.

A aplicação possui dois tipos de acesso:

- **Usuário comum:** pode criar uma conta, realizar login e visualizar seus próprios dados.
- **Administrador:** possui acesso ao painel administrativo, onde pode visualizar os usuários cadastrados no sistema.

## Funcionalidades

- Cadastro de novos usuários.
- Verificação de e-mails já cadastrados.
- Login e autenticação de usuários.
- Gerenciamento de sessões.
- Encerramento de sessão (logout).
- Visualização do perfil do usuário autenticado.
- Controle de acesso baseado no tipo de usuário.
- Painel administrativo com listagem dos usuários cadastrados.
- Persistência de dados em banco de dados MySQL.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação principal. |
| Flask | Framework para desenvolvimento da aplicação web. |
| Flask-SQLAlchemy | Integração do Flask com o ORM SQLAlchemy. |
| SQLAlchemy | Mapeamento entre classes Python e tabelas do banco de dados. |
| MySQL | Sistema gerenciador do banco de dados relacional. |
| PyMySQL | Driver de conexão com o MySQL. |
| python-dotenv | Carregamento de variáveis de ambiente. |
| Jinja2 | Renderização e organização dos templates HTML. |
| HTML5 | Estrutura das interfaces. |
| CSS3 | Estilização das páginas. |

## Arquitetura MVC

O projeto utiliza a arquitetura MVC, dividindo a aplicação em três camadas principais:

- **Model:** responsável pela representação dos dados e pelo mapeamento das tabelas do banco de dados.
- **View:** responsável pelas interfaces apresentadas ao usuário, utilizando HTML e templates Jinja2.
- **Controller:** responsável pelo gerenciamento das rotas, recebimento das requisições e execução das regras de negócio.

Essa separação organiza o código e permite identificar as responsabilidades de cada componente.

## Estrutura do projeto

```text
backend-project/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   │
│   ├── models/
│   │   └── user.py
│   │
│   ├── controllers/
│   │   ├── auth_controller.py
│   │   ├── user_controller.py
│   │   └── admin_controller.py
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── cadastro.html
│   │   ├── perfil.html
│   │   └── admin_lista.html
│   │
│   └── static/
│       └── style.css
│
├── .env
├── .gitignore
├── database.sql
├── requirements.txt
├── run.py
└── README.md
```

### Principais arquivos e diretórios

| Arquivo ou diretório | Responsabilidade |
|---|---|
| `app/__init__.py` | Inicialização da aplicação Flask e registro dos Blueprints. |
| `app/config.py` | Configurações da aplicação e variáveis de ambiente. |
| `app/models/` | Definição dos modelos e estruturas de dados. |
| `app/controllers/` | Controladores responsáveis pelas rotas e regras de negócio. |
| `app/templates/` | Interfaces HTML renderizadas pelo Jinja2. |
| `app/static/` | Arquivos estáticos, incluindo a estilização CSS. |
| `.env` | Armazenamento local das variáveis de ambiente. |
| `database.sql` | Script SQL para criação e população inicial do banco de dados. |
| `requirements.txt` | Lista de dependências Python utilizadas no projeto. |
| `run.py` | Ponto de entrada para execução da aplicação. |

## Instalação e configuração

### Pré-requisitos

- Python instalado.
- MySQL Server instalado e configurado.
- Git instalado.
- MySQL Workbench (recomendado para execução do script SQL).

### 1. Clonar o repositório

```bash
git clone https://github.com/matheush0782/backend-project.git
```

Entre na pasta do projeto:

```bash
cd backend-project
```

### 2. Criar o ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Configurar o banco de dados

Abra o MySQL Workbench e execute o conteúdo do arquivo `database.sql`.

O script é responsável por criar o banco de dados `meu_banco_flask`, criar a tabela `usuarios` e inserir registros iniciais de exemplo.

### 6. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto e configure as variáveis de acordo com sua instalação local do MySQL:

```env
SECRET_KEY=sua_chave_secreta
DATABASE_URL=mysql+pymysql://root:SUA_SENHA@localhost:3306/meu_banco_flask
```

Substitua `SUA_SENHA` pela senha configurada no MySQL.

**Importante:** o arquivo `.env` contém informações locais e não deve ser enviado ao GitHub.

### 7. Executar a aplicação

Com o ambiente virtual ativado e o banco de dados configurado:

```bash
python run.py
```

O servidor de desenvolvimento Flask utiliza, por padrão, o endereço:

```text
http://127.0.0.1:5000
```

## Banco de dados

O projeto utiliza o MySQL como sistema gerenciador de banco de dados.

A tabela principal é `usuarios`, composta pelos seguintes campos:

| Campo | Descrição |
|---|---|
| `id` | Identificador único do usuário. |
| `nome` | Nome completo do usuário. |
| `email` | Endereço de e-mail, com valor único. |
| `senha` | Senha utilizada para autenticação. |
| `tipo_usuario` | Define o tipo de conta: comum ou administrador. |

O acesso aos dados é realizado por meio do SQLAlchemy, utilizando o mapeamento objeto-relacional (ORM).

## Observações acadêmicas

Este repositório tem finalidade exclusivamente acadêmica e foi organizado com base no código e nas instruções fornecidas pelo professor.

O objetivo da atividade é compreender a estrutura MVC, a integração entre Flask e MySQL, o funcionamento das rotas, a autenticação e a persistência de dados.

O código foi mantido conforme o material de referência, inclusive com limitações e inconsistências identificadas durante sua reprodução. Por isso, não deve ser considerado uma implementação pronta para utilização em produção.

## Autoria

**Trabalho acadêmico em grupo — Disciplina de Back-end Framework.**

**Repositório:** [backend-project](https://github.com/matheush0782/backend-project)
