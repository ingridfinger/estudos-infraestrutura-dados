# 🗄️₊˚⊹ Aula 01 - Introdução a bancos de dados e MySQL

> 🌷 Conhecendo os fundamentos dos bancos de dados relacionais e entendendo como o MySQL organiza informações.

---

## 🩷 1. O que é um banco de dados?

Um **banco de dados** é um conjunto organizado de informações armazenadas de maneira estruturada, permitindo que os dados sejam consultados, inseridos, atualizados e removidos.

Em uma aplicação, por exemplo, podemos armazenar informações como nomes, municípios, datas de cadastro e situações de registros.

O banco de dados permite que essas informações sejam organizadas e acessadas de maneira eficiente.

## 🧩 2. O que é um SGBD?

SGBD significa **Sistema Gerenciador de Banco de Dados**.

É um software responsável por criar, organizar, armazenar, consultar e administrar bancos de dados.

Entre suas principais responsabilidades estão:

- Armazenar e organizar informações;
- Controlar o acesso aos dados;
- Executar consultas;
- Gerenciar alterações;
- Controlar transações;
- Manter a integridade dos dados.

Alguns exemplos de SGBDs são:

| SGBD | Característica |
| :--- | :--- |
| MySQL | Banco de dados relacional utilizado em aplicações web. |
| PostgreSQL | SGBD relacional com recursos avançados. |
| SQL Server | SGBD desenvolvido pela Microsoft. |
| Oracle Database | SGBD utilizado em ambientes corporativos. |
| SQLite | Banco de dados leve, armazenado em arquivo. |

## 🐬 3. Conhecendo o MySQL

O **MySQL** é um Sistema Gerenciador de Banco de Dados Relacional (SGBDR), que utiliza SQL (*Structured Query Language*) para manipular e consultar informações.

Ele organiza os dados em tabelas, compostas por linhas e colunas.

É bastante utilizado em aplicações web, sistemas administrativos e plataformas que precisam armazenar informações.

Uma aplicação desenvolvida em PHP, por exemplo, pode utilizar o MySQL para armazenar e consultar os dados necessários ao seu funcionamento.

## 📋 4. Como os dados são organizados?

Para compreender a estrutura de um banco relacional, precisamos conhecer alguns conceitos fundamentais.

### Banco de dados (Database)

É o conjunto que reúne tabelas e outros objetos relacionados.

Exemplo: `estudos_dados`.

### Tabela (Table)

É onde os dados são organizados em linhas e colunas.

Exemplo: `beneficiarios`.

### Coluna (Column)

Representa uma característica ou informação armazenada.

Exemplos: `id`, `nome` e `municipio`.

### Linha ou registro (Row)

Representa um conjunto de informações referente a um registro específico.

Exemplo:

| id | nome | municipio |
| :--- | :--- | :--- |
| 1 | Ana Silva | Campo Grande |
| 2 | Maria Souza | Dourados |
| 3 | João Lima | Três Lagoas |

Nesse exemplo, temos três registros e três colunas.

Cada linha representa um beneficiário, enquanto cada coluna representa uma informação sobre ele.

*Os dados apresentados são fictícios e utilizados apenas para fins de estudo.*

## 🔑 5. Chaves primárias (Primary Keys)

A **Primary Key**, ou chave primária, é uma coluna ou combinação de colunas utilizada para identificar exclusivamente cada registro de uma tabela.

No exemplo anterior, a coluna `id` funciona como chave primária.

Uma chave primária precisa:

- Identificar cada registro de maneira única;
- Não permitir valores duplicados;
- Não aceitar valores `NULL`.

É comum utilizar um campo numérico com `AUTO_INCREMENT` para gerar identificadores automaticamente no MySQL.

## 🔗 6. Chaves estrangeiras (Foreign Keys)

A **Foreign Key**, ou chave estrangeira, é utilizada para estabelecer relacionamentos entre tabelas.

Imagine que temos duas tabelas:

**Tabela: municipios**

| id | nome |
| :--- | :--- |
| 1 | Campo Grande |
| 2 | Dourados |
| 3 | Três Lagoas |

**Tabela: beneficiarios**

| id | nome | municipio_id |
| :--- | :--- | :--- |
| 1 | Ana Silva | 1 |
| 2 | Maria Souza | 2 |
| 3 | João Lima | 3 |

Nesse cenário:

- `municipios.id` é a chave primária da tabela de municípios.
- `beneficiarios.municipio_id` é uma chave estrangeira.
- A chave estrangeira referencia a chave primária da outra tabela.

Essa relação permite organizar melhor os dados e evitar a repetição desnecessária de informações.

## 📝 7. Resumo da aula

| Conceito | Significado |
| :--- | :--- |
| Banco de dados | Conjunto organizado de informações. |
| SGBD | Software que gerencia bancos de dados. |
| MySQL | Sistema gerenciador de banco relacional. |
| Database | Banco de dados. |
| Table | Tabela que armazena registros. |
| Column | Coluna que representa uma informação. |
| Row | Linha ou registro. |
| Primary Key | Identificador único de um registro. |
| Foreign Key | Chave que estabelece relacionamento entre tabelas. |

---
