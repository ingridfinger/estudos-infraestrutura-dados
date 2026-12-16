# 🗄️₊˚⊹ Aula 02 - Criação de bancos, tabelas e manipulação de dados

> 🌷 Aprendendo a criar bancos de dados e tabelas, definir estruturas e realizar operações de inserção, consulta, atualização e exclusão de registros utilizando MySQL.

---

## 🩷 1. Criando um banco de dados

Para armazenar informações, primeiro precisamos criar um banco de dados.

No MySQL, utilizamos o comando `CREATE DATABASE`:

```sql
CREATE DATABASE nome_do_banco;
```

Exemplo:

```sql
CREATE DATABASE estudos_mysql;
```

Esse comando cria um banco de dados chamado `estudos_mysql`.

Para visualizar os bancos existentes, utilizamos:

```sql
SHOW DATABASES;
```

### Selecionando um banco de dados

Depois de criar o banco, precisamos selecioná-lo para executar operações dentro dele.

Utilizamos o comando `USE`:

```sql
USE estudos_mysql;
```

A partir desse momento, os comandos executados serão direcionados ao banco selecionado, desde que não seja especificado outro banco.

## 🧩 2. Criando tabelas

As tabelas são estruturas utilizadas para organizar os dados em linhas e colunas.

Para criar uma tabela, utilizamos o comando `CREATE TABLE`.

Sintaxe:

```sql
CREATE TABLE nome_da_tabela (
    coluna1 TIPO,
    coluna2 TIPO,
    coluna3 TIPO
);
```

Exemplo:

```sql
CREATE TABLE funcionarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cargo VARCHAR(100) NOT NULL,
    setor VARCHAR(100),
    salario DECIMAL(10,2)
);
```

Nesse exemplo, criamos uma tabela chamada `funcionarios`, com cinco colunas.

### Tipos de dados

Ao criar uma tabela, precisamos definir o tipo de dado que cada coluna poderá armazenar.

| Tipo | Descrição | Exemplo |
| :--- | :--- | :--- |
| INT | Números inteiros | 10 |
| VARCHAR(n) | Textos com tamanho variável | 'Ana Souza' |
| DECIMAL(p,s) | Números decimais com precisão definida | 4500.00 |
| DATE | Datas | '2026-12-07' |
| DATETIME | Data e horário | '2026-12-07 08:30:00' |
| TEXT | Textos maiores | Descrições extensas |

No caso de `DECIMAL(10,2)`, o número 10 representa a quantidade total de dígitos e o número 2 representa quantas casas decimais serão utilizadas.

### Restrições (Constraints)

As restrições definem regras que os dados precisam respeitar.

| Restrição | Significado |
| :--- | :--- |
| PRIMARY KEY | Identifica exclusivamente cada registro. |
| AUTO_INCREMENT | Gera automaticamente valores numéricos sequenciais. |
| NOT NULL | Impede que a coluna receba valores NULL. |
| UNIQUE | Impede valores duplicados na coluna ou combinação definida. |
| DEFAULT | Define um valor padrão quando nenhum outro é informado. |

Exemplo:

```sql
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(150) UNIQUE NOT NULL,
    nome VARCHAR(100) NOT NULL,
    ativo BOOLEAN DEFAULT TRUE
);
```

## 🔎 3. Consultando a estrutura do banco

O MySQL possui comandos que permitem visualizar a estrutura dos bancos e das tabelas.

### Listando as tabelas

```sql
SHOW TABLES;
```

Exibe as tabelas existentes no banco de dados selecionado.

### Visualizando a estrutura de uma tabela

```sql
DESCRIBE funcionarios;
```

O comando `DESCRIBE` apresenta informações como:

- Nome das colunas;
- Tipo de dado;
- Possibilidade de valores NULL;
- Chaves e restrições;
- Valores padrão;
- Informações adicionais.

Também podemos utilizar:

```sql
SHOW CREATE TABLE funcionarios;
```

Esse comando exibe o comando SQL utilizado para criar a tabela, incluindo suas definições e restrições.

## 📝 4. Inserindo dados (INSERT)

Para adicionar registros em uma tabela, utilizamos o comando `INSERT INTO`.

Sintaxe:

```sql
INSERT INTO nome_da_tabela (coluna1, coluna2)
VALUES (valor1, valor2);
```

Exemplo:

```sql
INSERT INTO funcionarios (nome, cargo, setor, salario)
VALUES ('Ana Souza', 'Analista de Dados', 'Inteligencia de Dados', 4500.00);
```

Também podemos inserir vários registros em um único comando:

```sql
INSERT INTO funcionarios (nome, cargo, setor, salario)
VALUES
('Ana Souza', 'Analista de Dados', 'Inteligencia de Dados', 4500.00),
('Lucas Mendes', 'Desenvolvedor', 'Tecnologia', 5200.00),
('Mariana Costa', 'Estagiaria', 'Inteligencia de Dados', 1800.00);
```

Como a coluna `id` utiliza `AUTO_INCREMENT`, não precisamos informar seu valor durante a inserção.

## 📊 5. Consultando dados (SELECT)

O comando `SELECT` permite recuperar informações armazenadas nas tabelas.

### Consultando todos os registros

```sql
SELECT * FROM funcionarios;
```

O asterisco (`*`) indica que queremos visualizar todas as colunas da tabela.

### Consultando colunas específicas

```sql
SELECT nome, cargo
FROM funcionarios;
```

Nesse caso, somente as colunas `nome` e `cargo` serão exibidas.

### Utilizando condições com WHERE

O comando `WHERE` permite filtrar os registros de acordo com uma condição.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE salario > 3000;
```

Essa consulta retorna somente os funcionários que possuem salário superior a 3000.

Podemos utilizar operadores de comparação como:

| Operador | Significado |
| :--- | :--- |
| = | Igual |
| != ou <> | Diferente |
| > | Maior que |
| < | Menor que |
| >= | Maior ou igual |
| <= | Menor ou igual |

## ✏️ 6. Atualizando dados (UPDATE)

O comando `UPDATE` permite modificar informações de registros existentes.

Sintaxe:

```sql
UPDATE nome_da_tabela
SET coluna = novo_valor
WHERE condicao;
```

Exemplo:

```sql
UPDATE funcionarios
SET salario = 4800.00
WHERE nome = 'Ana Souza';
```

Nesse exemplo, o salário de Ana Souza será atualizado para 4800.00.

**Atenção:** o uso do `WHERE` é muito importante. Sem ele, todos os registros da tabela poderão ser atualizados.

Exemplo sem `WHERE`:

```sql
UPDATE funcionarios
SET salario = 3000.00;
```

Esse comando altera o salário de todos os funcionários para 3000.00.

## 🗑️ 7. Excluindo dados (DELETE)

O comando `DELETE` permite remover registros de uma tabela.

Sintaxe:

```sql
DELETE FROM nome_da_tabela
WHERE condicao;
```

Exemplo:

```sql
DELETE FROM funcionarios
WHERE nome = 'Lucas Mendes';
```

Esse comando remove o registro de Lucas Mendes.

**Atenção:** assim como no `UPDATE`, é importante utilizar `WHERE` para evitar excluir registros indesejados.

Sem `WHERE`:

```sql
DELETE FROM funcionarios;
```

Esse comando remove todos os registros da tabela, mas mantém sua estrutura.

## 🔄 8. Entendendo o CRUD

CRUD é uma sigla que representa as quatro operações fundamentais de manipulação de dados em um banco de dados.

| Operação | Significado | Comando SQL |
| :--- | :--- | :--- |
| Create | Criar ou inserir registros | INSERT |
| Read | Consultar registros | SELECT |
| Update | Atualizar registros | UPDATE |
| Delete | Excluir registros | DELETE |

Essas operações estão presentes em praticamente todas as aplicações que trabalham com bancos de dados.

Por exemplo, em um sistema administrativo, podemos:

- Cadastrar um novo funcionário;
- Consultar os funcionários cadastrados;
- Atualizar informações de um funcionário;
- Excluir um registro.

## 🧠 9. Resumo da aula

| Comando | Finalidade |
| :--- | :--- |
| CREATE DATABASE | Criar um banco de dados. |
| SHOW DATABASES | Listar os bancos existentes. |
| USE | Selecionar um banco de dados. |
| CREATE TABLE | Criar uma tabela. |
| SHOW TABLES | Listar as tabelas do banco selecionado. |
| DESCRIBE | Consultar a estrutura de uma tabela. |
| SHOW CREATE TABLE | Visualizar a definição completa de uma tabela. |
| INSERT INTO | Inserir registros. |
| SELECT | Consultar dados. |
| UPDATE | Atualizar registros. |
| DELETE | Excluir registros. |

---

**Conceito principal:** o MySQL permite criar estruturas para organizar informações e utilizar comandos SQL para inserir, consultar, atualizar e excluir os dados armazenados.