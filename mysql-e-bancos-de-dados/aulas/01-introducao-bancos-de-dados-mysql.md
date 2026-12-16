# 🗄️₊˚⊹ Aula 01 - Introdução a bancos de dados e MySQL

> 🌷 Conhecendo os fundamentos dos bancos de dados relacionais e entendendo como o MySQL organiza informações.

---

## 1. O que é um banco de dados?

Um **banco de dados** (*Database*) é um conjunto organizado de informações armazenadas de maneira estruturada, permitindo que os dados sejam consultados, inseridos, atualizados e removidos.

Em uma aplicação, por exemplo, podemos armazenar informações como:

- Nomes de usuários;
- Municípios;
- Datas de cadastro;
- Situações de registros;
- Informações de pagamentos;
- Dados de funcionários.

O banco de dados permite que essas informações sejam organizadas e acessadas de maneira eficiente, evitando que precisemos armazenar e controlar tudo manualmente.

### 1.1. Exemplo de utilização

Imagine um sistema de gerenciamento de beneficiários de um programa social.

Esse sistema precisa armazenar informações sobre as pessoas cadastradas, como nome, município e situação do cadastro.

Sem um banco de dados, seria muito mais difícil organizar essas informações, localizar registros específicos e manter os dados atualizados.

Com um banco de dados, podemos armazenar os registros de maneira estruturada e utilizar consultas para encontrar exatamente as informações necessárias.

## 2. O que é um SGBD?

SGBD significa **Sistema Gerenciador de Banco de Dados**.

É um software responsável por criar, organizar, armazenar, consultar e administrar bancos de dados.

O banco de dados representa as informações armazenadas, enquanto o SGBD é o sistema responsável por gerenciar essas informações.

Entre suas principais responsabilidades estão:

- **Armazenamento:** organizar e armazenar os dados.
- **Consultas:** permitir a recuperação de informações.
- **Alterações:** controlar inserções, atualizações e exclusões.
- **Segurança:** controlar o acesso aos dados por meio de usuários e permissões.
- **Integridade:** aplicar regras para manter os dados consistentes.
- **Transações:** controlar operações que precisam ser executadas de maneira confiável.
- **Concorrência:** gerenciar o acesso simultâneo de diferentes usuários e aplicações.

### 2.1. Exemplos de SGBDs

Existem diferentes SGBDs, cada um com características e recursos próprios.

| SGBD | Característica |
|---|---|
| MySQL | Banco de dados relacional bastante utilizado em aplicações web. |
| PostgreSQL | SGBD relacional com recursos avançados e grande extensibilidade. |
| SQL Server | SGBD desenvolvido pela Microsoft. |
| Oracle Database | SGBD utilizado em diversos ambientes corporativos. |
| SQLite | Banco de dados leve, armazenado em arquivo, sem necessidade de um servidor separado. |

Apesar de apresentarem diferenças, todos esses sistemas permitem gerenciar informações armazenadas em bancos de dados.

## 3. Conhecendo o MySQL

O **MySQL** é um Sistema Gerenciador de Banco de Dados Relacional (SGBDR), que utiliza SQL (*Structured Query Language*) para criar estruturas, manipular dados e consultar informações.

Ele organiza os dados em tabelas, compostas por linhas e colunas, permitindo estabelecer relacionamentos entre diferentes conjuntos de informações.

É bastante utilizado em:

- Aplicações web;
- Sistemas administrativos;
- Plataformas de comércio eletrônico;
- Sistemas de gerenciamento;
- Aplicações que precisam armazenar informações de maneira persistente.

### 3.1. MySQL e SQL são a mesma coisa?

Não. Embora estejam relacionados, possuem funções diferentes.

- **SQL:** é a linguagem utilizada para interagir com bancos de dados relacionais.
- **MySQL:** é o SGBD que interpreta e executa comandos SQL para gerenciar os dados.

Por exemplo, quando executamos um comando `SELECT` no MySQL, estamos utilizando SQL para solicitar informações armazenadas no banco.

### 3.2. Como uma aplicação utiliza o MySQL?

Uma aplicação pode se comunicar com o MySQL para armazenar e recuperar informações.

Imagine um sistema desenvolvido em PHP que permite cadastrar beneficiários.

O funcionamento básico seria:

1. O usuário preenche um formulário no sistema.
2. A aplicação PHP recebe os dados.
3. O PHP envia uma instrução SQL ao MySQL.
4. O MySQL executa a operação solicitada.
5. A aplicação recebe o resultado e apresenta uma resposta ao usuário.

Dessa maneira, a aplicação fica responsável pela lógica do sistema, enquanto o MySQL gerencia os dados armazenados.

## 4. Como os dados são organizados?

Para compreender a estrutura de um banco de dados relacional, precisamos conhecer alguns conceitos fundamentais.

### 4.1. Banco de dados (Database)

É o conjunto que reúne tabelas e outros objetos relacionados, como índices, visões (*views*) e procedimentos armazenados.

Exemplo:

```sql
CREATE DATABASE estudos_dados;
```

Esse comando cria um banco de dados chamado `estudos_dados`.

### 4.2. Tabela (Table)

É uma estrutura utilizada para organizar os dados em linhas e colunas.

Cada tabela normalmente representa um conjunto específico de informações.

Exemplo: `beneficiarios`.

### 4.3. Coluna (Column)

Representa uma característica ou informação armazenada na tabela.

Exemplos:

- `id`;
- `nome`;
- `municipio`;
- `data_cadastro`.

Cada coluna possui um nome e um tipo de dado, que determina quais valores podem ser armazenados nela.

### 4.4. Linha ou registro (Row)

Representa um conjunto de informações referente a um registro específico.

Exemplo:

| id | nome | municipio |
|---|---|---|
| 1 | Ana Silva | Campo Grande |
| 2 | Maria Souza | Dourados |
| 3 | João Lima | Três Lagoas |

Nesse exemplo:

- Temos três registros.
- Temos três colunas.
- Cada linha representa um beneficiário.
- Cada coluna representa uma informação sobre ele.

Os dados apresentados são fictícios e utilizados apenas para fins de estudo.

### 4.5. Tipo de dado (Data Type)

Cada coluna de uma tabela possui um tipo de dado que determina quais informações podem ser armazenadas.

Alguns tipos comuns no MySQL são:

| Tipo | Utilização | Exemplo |
|---|---|---|
| `INT` | Números inteiros. | `25` |
| `VARCHAR(n)` | Textos com tamanho variável. | `'Ana Silva'` |
| `TEXT` | Textos mais extensos. | `'Descrição do cadastro'` |
| `DATE` | Datas. | `'2026-12-16'` |
| `DECIMAL(p,s)` | Números decimais com precisão definida. | `1500.50` |
| `BOOLEAN` | Valores lógicos, representados no MySQL por `0` e `1`. | `TRUE` |

A escolha do tipo de dado adequado ajuda a organizar as informações e evita armazenamentos incompatíveis com a finalidade de cada coluna.

## 5. Chaves primárias (Primary Keys)

A **Primary Key**, ou chave primária, é uma coluna ou combinação de colunas utilizada para identificar exclusivamente cada registro de uma tabela.

No exemplo da tabela `beneficiarios`, a coluna `id` pode funcionar como chave primária.

```sql
CREATE TABLE beneficiarios (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100),
    municipio VARCHAR(100)
);
```

Nesse exemplo:

- `id` é a chave primária.
- `INT` define que o identificador será um número inteiro.
- `PRIMARY KEY` determina que a coluna será responsável pela identificação única dos registros.
- `AUTO_INCREMENT` permite gerar identificadores numéricos automaticamente.

### 5.1. Características de uma chave primária

Uma chave primária precisa:

- Identificar cada registro de maneira única.
- Não permitir valores duplicados.
- Não aceitar valores `NULL`.

Isso garante que cada registro possa ser identificado sem ambiguidades.

Por exemplo, duas pessoas podem ter o mesmo nome, mas cada uma terá um identificador próprio na tabela.

## 6. Chaves estrangeiras (Foreign Keys)

A **Foreign Key**, ou chave estrangeira, é utilizada para estabelecer relacionamentos entre tabelas.

Ela referencia uma chave de outra tabela, permitindo associar registros e manter a integridade dos relacionamentos.

Imagine que temos duas tabelas:

**Tabela: municipios**

| id | nome |
|---|---|
| 1 | Campo Grande |
| 2 | Dourados |
| 3 | Três Lagoas |

**Tabela: beneficiarios**

| id | nome | municipio_id |
|---|---|---|
| 1 | Ana Silva | 1 |
| 2 | Maria Souza | 2 |
| 3 | João Lima | 3 |

Nesse cenário:

- `municipios.id` é a chave primária da tabela de municípios.
- `beneficiarios.municipio_id` é uma chave estrangeira.
- A chave estrangeira referencia a chave primária da outra tabela.

### 6.1. Como funciona o relacionamento?

A coluna `municipio_id` indica a qual município cada beneficiário pertence.

Por exemplo:

- Ana Silva possui `municipio_id = 1`, correspondente a Campo Grande.
- Maria Souza possui `municipio_id = 2`, correspondente a Dourados.
- João Lima possui `municipio_id = 3`, correspondente a Três Lagoas.

Dessa maneira, não precisamos repetir o nome completo do município em todos os registros da tabela de beneficiários.

### 6.2. Criando uma chave estrangeira no MySQL

Podemos representar esse relacionamento utilizando a seguinte estrutura:

```sql
CREATE TABLE municipios (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL
);

CREATE TABLE beneficiarios (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    municipio_id INT,
    FOREIGN KEY (municipio_id) REFERENCES municipios(id)
);
```

Nesse exemplo, a restrição `FOREIGN KEY` estabelece o relacionamento entre `beneficiarios.municipio_id` e `municipios.id`.

A chave estrangeira também ajuda a manter a integridade referencial, impedindo, por exemplo, que um beneficiário seja associado a um município inexistente, desde que a restrição esteja sendo aplicada.

## 7. Como as tabelas se relacionam?

Em bancos de dados relacionais, as tabelas podem se relacionar de diferentes maneiras.

Os relacionamentos mais comuns são:

| Relacionamento | Significado | Exemplo |
|---|---|---|
| Um para um (1:1) | Um registro está associado a, no máximo, um registro de outra tabela. | Pessoa e documento de identificação. |
| Um para muitos (1:N) | Um registro pode estar associado a vários registros de outra tabela. | Um município possui vários beneficiários. |
| Muitos para muitos (N:N) | Vários registros de uma tabela podem se relacionar com vários registros de outra. | Alunos e disciplinas. |

No relacionamento muitos para muitos, geralmente utilizamos uma terceira tabela, chamada tabela associativa, para representar as relações.

Esses relacionamentos permitem estruturar os dados de maneira organizada, reduzir repetições e facilitar consultas que envolvem diferentes tabelas.

## 8. Resumo da aula

| Conceito | Significado |
|---|---|
| Banco de dados | Conjunto organizado de informações. |
| SGBD | Software que gerencia bancos de dados. |
| SGBDR | Sistema gerenciador de banco de dados relacional. |
| MySQL | Sistema gerenciador de banco de dados relacional. |
| SQL | Linguagem utilizada para interagir com bancos relacionais. |
| Database | Banco de dados. |
| Table | Tabela que armazena registros. |
| Column | Coluna que representa uma informação. |
| Row | Linha ou registro. |
| Data Type | Tipo de dado permitido em uma coluna. |
| Primary Key | Identificador único de um registro. |
| Foreign Key | Chave que estabelece relacionamento entre tabelas. |

## 9. Conclusão

Nesta aula, conhecemos os fundamentos dos bancos de dados relacionais e entendemos o papel dos SGBDs no armazenamento e gerenciamento de informações.

Também aprendemos como o MySQL organiza os dados em bancos, tabelas, linhas e colunas, além de conhecer conceitos essenciais como tipos de dados, chaves primárias, chaves estrangeiras e relacionamentos.

Esses fundamentos são importantes para compreender como os sistemas armazenam informações e servem como base para os próximos estudos, nos quais trabalharemos com comandos SQL para criar estruturas, inserir dados, realizar consultas e manipular registros.