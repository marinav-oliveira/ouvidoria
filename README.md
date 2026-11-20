# Sistema de Ouvidoria

Este projeto consiste em um sistema simples de ouvidoria desenvolvido em Python, com integração a um banco de dados MySQL.

O sistema permite registrar e gerenciar reclamações, oferecendo operações básicas de manipulação de dados (CRUD).

O objetivo é praticar a integração entre Python e MySQL, utilizando comandos SQL para realizar operações diretamente no banco de dados.

## Funcionalidades

- **Listar reclamações:** exibe todas as reclamações cadastradas.
- **Adicionar reclamação:** permite cadastrar uma nova reclamação e informar o nome do responsável.
- **Pesquisar reclamação:** busca uma reclamação pelo código.
- **Atualizar reclamação:** permite modificar o nome e o conteúdo de uma reclamação.
- **Remover reclamação:** exclui uma reclamação pelo código.
- **Contar reclamações:** informa a quantidade total de reclamações cadastradas.

## Tecnologias utilizadas

- 🐍 Python
- 🎲 MySQL
- 🔌 mysql-connector-python
- 🐙 Git e GitHub

## Estrutura do projeto

```text
Ouvidoria/
├── config.py
├── conexao.py
├── funcoes.py
└── main.py
```

### Descrição dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `config.py` | Armazena as configurações de conexão com o banco de dados. |
| `conexao.py` | Estabelece a conexão entre Python e MySQL. |
| `funcoes.py` | Contém as funções responsáveis pelas operações no banco de dados. |
| `main.py` | Executa o menu principal e controla a interação com o usuário. |

## Banco de Dados

Antes de executar o projeto, é necessário criar o banco de dados e a tabela no MySQL.

Para criar o banco de dados e a tabela, execute os seguintes comandos:

```sql
CREATE DATABASE IF NOT EXISTS Ouvidoria;

USE Ouvidoria;

CREATE TABLE IF NOT EXISTS Reclamacoes (
    codigo INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    reclamacao TEXT NOT NULL
);
```

### Estrutura da tabela

| Campo | Tipo | Descrição |
|---|---|---|
| codigo | INT | Identificador único gerado automaticamente |
| nome | VARCHAR(100) | Nome da pessoa que registrou a reclamação |
| reclamacao | TEXT | Descrição da reclamação |

## Configuração

Crie ou edite o arquivo `config.py` na raiz do projeto com as credenciais de acesso ao MySQL:

```python
DB_HOST = "localhost"
DB_USER = "seu_usuario"
DB_PASSWORD = "sua_senha"
DB_NAME = "Ouvidoria"
```

⚠️ **Importante:** o arquivo `config.py` contém informações de acesso ao banco de dados e não deve ser enviado ao GitHub com credenciais reais.

## Como executar

### Instalar a dependência

```bash
pip install mysql-connector-python
```

### Executar o sistema

```bash
python main.py
```

## Conceitos praticados

- Organização de código em módulos.
- Criação e utilização de funções.
- Conexão entre Python e MySQL.
- Execução de comandos SQL por meio do Python.
- Operações CRUD.
- Utilização de cursores.
- Manipulação de resultados com `fetchone()` e `fetchall()`.
- Utilização de parâmetros nas consultas SQL.