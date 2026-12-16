# 🗄️₊˚⊹ Aula 02 - Criação de bancos, tabelas e manipulação de dados

> 🌷 Aprendendo a criar bancos de dados e tabelas, definir estruturas e realizar operações de inserção, consulta, atualização e exclusão de registros utilizando MySQL.

---

## 1. Criando um banco de dados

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

### 1.1. Verificando os bancos existentes

Para visualizar os bancos de dados disponíveis no servidor MySQL, utilizamos:

```sql
SHOW DATABASES;
```

O comando apresenta uma lista dos bancos existentes, incluindo aqueles que já foram criados anteriormente.

Também podemos utilizar `IF NOT EXISTS` para evitar um erro caso o banco já exista:

```sql
CREATE DATABASE IF NOT EXISTS estudos_mysql;
```

Nesse caso, o MySQL cria o banco somente se ainda não existir um banco com aquele nome.

### 1.2. Selecionando um banco de dados

Depois de criar o banco, precisamos selecioná-lo para executar operações dentro dele.

Utilizamos o comando `USE`:

```sql
USE estudos_mysql;
```

A partir desse momento, os comandos executados sem especificar outro banco serão direcionados ao banco selecionado.

Isso significa que, ao criar uma tabela, por exemplo, ela será criada dentro de `estudos_mysql`.

## 2. Criando tabelas

As tabelas são estruturas utilizadas para organizar os dados em linhas e colunas.

Cada tabela normalmente representa um conjunto específico de informações, como funcionários, usuários, municípios ou produtos.

Para criar uma tabela, utilizamos o comando `CREATE TABLE`.

### 2.1. Sintaxe básica

```sql
CREATE TABLE nome_da_tabela (
    coluna1 TIPO,
    coluna2 TIPO,
    coluna3 TIPO
);
```

Cada coluna precisa ter um nome e um tipo de dado, que determina quais informações poderão ser armazenadas nela.

### 2.2. Criando uma tabela de funcionários

Vamos utilizar um exemplo de sistema administrativo.

```sql
CREATE TABLE funcionarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cargo VARCHAR(100) NOT NULL,
    setor VARCHAR(100),
    salario DECIMAL(10,2)
);
```

Nesse exemplo, criamos uma tabela chamada `funcionarios`, com cinco colunas:

| Coluna | Tipo | Finalidade |
|---|---|---|
| `id` | INT | Identificador do funcionário. |
| `nome` | VARCHAR(100) | Nome do funcionário. |
| `cargo` | VARCHAR(100) | Cargo ocupado. |
| `setor` | VARCHAR(100) | Setor de atuação. |
| `salario` | DECIMAL(10,2) | Salário do funcionário. |

A coluna `id` utiliza `AUTO_INCREMENT`, permitindo que o MySQL gere identificadores numéricos automaticamente.

Já `PRIMARY KEY` determina que essa coluna será a chave primária da tabela.

### 2.3. Tipos de dados

Ao criar uma tabela, precisamos definir o tipo de dado que cada coluna poderá armazenar.

Alguns tipos comuns no MySQL são:

| Tipo | Descrição | Exemplo |
|---|---|---|
| `INT` | Números inteiros. | `10` |
| `VARCHAR(n)` | Textos com tamanho variável. | `'Ana Souza'` |
| `DECIMAL(p,s)` | Números decimais com precisão definida. | `4500.00` |
| `DATE` | Datas. | `'2026-12-07'` |
| `DATETIME` | Data e horário. | `'2026-12-07 08:30:00'` |
| `TEXT` | Textos maiores. | Descrições extensas. |
| `BOOLEAN` | Valores lógicos, representados no MySQL por `0` e `1`. | `TRUE` |

No caso de `VARCHAR(100)`, o número 100 representa o limite de caracteres que poderão ser armazenados naquela coluna.

Já em `DECIMAL(10,2)`:

- O número 10 representa a quantidade máxima de dígitos.
- O número 2 representa quantas casas decimais serão utilizadas.

Portanto, podemos armazenar valores como `4500.00` e `1250.50`.

Esse tipo é especialmente útil para valores monetários, pois permite trabalhar com precisão decimal definida.

### 2.4. Restrições (Constraints)

As restrições definem regras que os dados precisam respeitar ao serem inseridos ou modificados.

Elas ajudam a manter a integridade e a consistência das informações.

| Restrição | Significado |
|---|---|
| `PRIMARY KEY` | Identifica exclusivamente cada registro. |
| `AUTO_INCREMENT` | Gera automaticamente valores numéricos sequenciais. |
| `NOT NULL` | Impede que a coluna receba valores `NULL`. |
| `UNIQUE` | Impede valores duplicados na coluna ou combinação definida. |
| `DEFAULT` | Define um valor padrão quando nenhum outro é informado. |
| `FOREIGN KEY` | Estabelece um relacionamento com outra tabela. |

Exemplo:

```sql
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(150) UNIQUE NOT NULL,
    nome VARCHAR(100) NOT NULL,
    ativo BOOLEAN DEFAULT TRUE
);
```

Nesse exemplo:

- `id` identifica cada usuário.
- `email` é obrigatório e não pode se repetir.
- `nome` também é obrigatório.
- `ativo` recebe `TRUE` automaticamente quando nenhum valor é informado.

As restrições são importantes porque permitem que o próprio banco de dados aplique regras, reduzindo a possibilidade de armazenar informações inválidas.

### 2.5. Entendendo NULL

O valor `NULL` representa a ausência de um valor ou de uma informação conhecida.

Ele não é a mesma coisa que:

- Zero (`0`);
- Texto vazio (`''`);
- Um espaço em branco.

Por exemplo, se um funcionário ainda não possui um setor definido, a coluna `setor` pode receber `NULL`, desde que permita esse valor.

Para consultar registros com valores nulos, utilizamos:

```sql
SELECT *
FROM funcionarios
WHERE setor IS NULL;
```

E para consultar registros que possuem um valor preenchido:

```sql
SELECT *
FROM funcionarios
WHERE setor IS NOT NULL;
```

Não devemos utilizar `= NULL` ou `!= NULL` para essas verificações. O correto é utilizar `IS NULL` e `IS NOT NULL`.

## 3. Consultando a estrutura do banco

O MySQL possui comandos que permitem visualizar a estrutura dos bancos e das tabelas.

Esses comandos são úteis para conferir se as tabelas foram criadas corretamente e entender como os dados estão organizados.

### 3.1. Listando as tabelas

```sql
SHOW TABLES;
```

Exibe as tabelas existentes no banco de dados selecionado.

### 3.2. Visualizando a estrutura de uma tabela

```sql
DESCRIBE funcionarios;
```

O comando `DESCRIBE` apresenta informações como:

- Nome das colunas;
- Tipo de dado;
- Possibilidade de valores `NULL`;
- Chaves e restrições;
- Valores padrão;
- Informações adicionais.

Também podemos utilizar:

```sql
SHOW CREATE TABLE funcionarios;
```

Esse comando exibe a definição SQL utilizada para criar a tabela, incluindo suas colunas, tipos de dados e restrições.

### 3.3. Diferença entre os comandos

| Comando | O que apresenta |
|---|---|
| `SHOW TABLES` | Lista as tabelas do banco selecionado. |
| `DESCRIBE` | Mostra a estrutura de uma tabela. |
| `SHOW CREATE TABLE` | Mostra a definição completa de criação da tabela. |

## 4. Inserindo dados (INSERT)

Para adicionar registros em uma tabela, utilizamos o comando `INSERT INTO`.

Essa operação permite armazenar novas informações no banco de dados.

### 4.1. Sintaxe básica

```sql
INSERT INTO nome_da_tabela (coluna1, coluna2)
VALUES (valor1, valor2);
```

Primeiro, informamos a tabela e as colunas que receberão os dados. Depois, utilizamos `VALUES` para indicar os valores correspondentes.

### 4.2. Inserindo um registro

Exemplo:

```sql
INSERT INTO funcionarios (nome, cargo, setor, salario)
VALUES ('Ana Souza', 'Analista de Dados', 'Inteligencia de Dados', 4500.00);
```

Esse comando adiciona um funcionário à tabela.

Como a coluna `id` utiliza `AUTO_INCREMENT`, não precisamos informar seu valor durante a inserção.

O MySQL gera o identificador automaticamente.

### 4.3. Inserindo vários registros

Também podemos inserir vários registros em um único comando:

```sql
INSERT INTO funcionarios (nome, cargo, setor, salario)
VALUES
('Ana Souza', 'Analista de Dados', 'Inteligencia de Dados', 4500.00),
('Lucas Mendes', 'Desenvolvedor', 'Tecnologia', 5200.00),
('Mariana Costa', 'Estagiaria', 'Inteligencia de Dados', 1800.00);
```

Nesse caso, três funcionários são adicionados à tabela em uma única instrução.

Essa abordagem facilita a inserção de vários registros sem precisar executar um comando separado para cada um.

### 4.4. Utilizando valores padrão

Quando uma coluna possui uma restrição `DEFAULT`, podemos deixar de informar seu valor para que o MySQL utilize o padrão definido.

Por exemplo, na tabela `usuarios`:

```sql
INSERT INTO usuarios (email, nome)
VALUES ('ana@email.com', 'Ana Souza');
```

Como a coluna `ativo` possui `DEFAULT TRUE`, o usuário será cadastrado com esse valor automaticamente.

## 5. Consultando dados (SELECT)

O comando `SELECT` permite recuperar informações armazenadas nas tabelas.

É uma das instruções mais utilizadas em bancos de dados, pois permite consultar registros sem modificar os dados armazenados.

### 5.1. Consultando todos os registros

```sql
SELECT * FROM funcionarios;
```

O asterisco (`*`) indica que queremos visualizar todas as colunas da tabela.

### 5.2. Consultando colunas específicas

```sql
SELECT nome, cargo
FROM funcionarios;
```

Nesse caso, somente as colunas `nome` e `cargo` serão exibidas.

Selecionar apenas as colunas necessárias pode deixar as consultas mais eficientes e os resultados mais fáceis de analisar.

### 5.3. Utilizando condições com WHERE

O comando `WHERE` permite filtrar os registros de acordo com uma condição.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE salario > 3000;
```

Essa consulta retorna somente os funcionários que possuem salário superior a 3000.

Podemos utilizar diferentes operadores de comparação:

| Operador | Significado |
|---|---|
| `=` | Igual. |
| `!=` ou `<>` | Diferente. |
| `>` | Maior que. |
| `<` | Menor que. |
| `>=` | Maior ou igual. |
| `<=` | Menor ou igual. |

### 5.4. Combinando condições

Também podemos combinar diferentes condições utilizando operadores lógicos.

**AND:** todas as condições precisam ser verdadeiras.

```sql
SELECT *
FROM funcionarios
WHERE setor = 'Tecnologia'
AND salario > 3000;
```

Essa consulta retorna funcionários do setor de Tecnologia que recebem mais de 3000.

**OR:** pelo menos uma das condições precisa ser verdadeira.

```sql
SELECT *
FROM funcionarios
WHERE setor = 'Tecnologia'
OR setor = 'Inteligencia de Dados';
```

Essa consulta retorna funcionários de qualquer um dos dois setores.

Esses operadores permitem criar filtros mais específicos e controlar melhor os resultados das consultas.

## 6. Atualizando dados (UPDATE)

O comando `UPDATE` permite modificar informações de registros existentes.

É utilizado quando precisamos corrigir ou atualizar algum dado armazenado.

### 6.1. Sintaxe básica

```sql
UPDATE nome_da_tabela
SET coluna = novo_valor
WHERE condicao;
```

O `SET` indica qual coluna será modificada e qual será o novo valor.

O `WHERE` determina quais registros receberão a alteração.

### 6.2. Atualizando um registro

Exemplo:

```sql
UPDATE funcionarios
SET salario = 4800.00
WHERE nome = 'Ana Souza';
```

Nesse exemplo, o salário de Ana Souza será atualizado para `4800.00`.

### 6.3. Atualizando várias colunas

Também podemos modificar mais de uma coluna no mesmo comando:

```sql
UPDATE funcionarios
SET cargo = 'Analista de Sistemas',
    salario = 5000.00
WHERE nome = 'Ana Souza';
```

Nesse caso, o cargo e o salário da funcionária serão atualizados.

### 6.4. Cuidado com o WHERE

O uso do `WHERE` é muito importante.

Sem essa cláusula, todos os registros da tabela poderão ser atualizados.

Exemplo sem `WHERE`:

```sql
UPDATE funcionarios
SET salario = 3000.00;
```

Esse comando altera o salário de todos os funcionários para `3000.00`.

Antes de executar uma atualização, é uma boa prática realizar um `SELECT` com a mesma condição para conferir quais registros serão afetados.

## 7. Excluindo dados (DELETE)

O comando `DELETE` permite remover registros de uma tabela.

É utilizado quando precisamos excluir informações armazenadas.

### 7.1. Sintaxe básica

```sql
DELETE FROM nome_da_tabela
WHERE condicao;
```

### 7.2. Excluindo um registro

Exemplo:

```sql
DELETE FROM funcionarios
WHERE nome = 'Lucas Mendes';
```

Esse comando remove o registro de Lucas Mendes.

### 7.3. Cuidado com o WHERE

Assim como no `UPDATE`, é importante utilizar `WHERE` para evitar excluir registros indesejados.

Sem `WHERE`:

```sql
DELETE FROM funcionarios;
```

Esse comando remove todos os registros da tabela, mas mantém sua estrutura.

Ou seja, a tabela continua existindo, porém sem os registros que estavam armazenados.

### 7.4. DELETE x DROP TABLE

É importante diferenciar a exclusão de registros da exclusão de uma tabela.

| Comando | Finalidade |
|---|---|
| `DELETE` | Remove registros, mantendo a tabela. |
| `DROP TABLE` | Remove a tabela e sua estrutura. |

Por exemplo:

```sql
DROP TABLE funcionarios;
```

Esse comando remove a tabela `funcionarios` do banco de dados.

**Atenção:** comandos de exclusão devem ser utilizados com cuidado. Antes de executar um `DELETE` ou `DROP TABLE`, verifique se está trabalhando no banco correto e se realmente deseja remover os dados ou a estrutura.

## 8. Entendendo o CRUD

CRUD é uma sigla que representa as quatro operações fundamentais de manipulação de dados em um banco de dados.

| Operação | Significado | Comando SQL |
|---|---|---|
| Create | Criar ou inserir registros. | `INSERT` |
| Read | Consultar registros. | `SELECT` |
| Update | Atualizar registros. | `UPDATE` |
| Delete | Excluir registros. | `DELETE` |

Essas operações estão presentes em praticamente todas as aplicações que trabalham com bancos de dados.

### 8.1. Exemplo em um sistema administrativo

Imagine um sistema utilizado para gerenciar funcionários.

Podemos realizar as quatro operações:

- **Create:** cadastrar um novo funcionário.
- **Read:** consultar os funcionários cadastrados.
- **Update:** atualizar o salário ou o cargo de um funcionário.
- **Delete:** excluir um registro.

Na prática, quando uma pessoa utiliza um sistema para cadastrar ou atualizar informações, a aplicação executa operações equivalentes no banco de dados.

## 9. Resumo dos comandos

| Comando | Finalidade |
|---|---|
| `CREATE DATABASE` | Criar um banco de dados. |
| `SHOW DATABASES` | Listar os bancos existentes. |
| `USE` | Selecionar um banco de dados. |
| `CREATE TABLE` | Criar uma tabela. |
| `SHOW TABLES` | Listar as tabelas do banco selecionado. |
| `DESCRIBE` | Consultar a estrutura de uma tabela. |
| `SHOW CREATE TABLE` | Visualizar a definição completa de uma tabela. |
| `INSERT INTO` | Inserir registros. |
| `SELECT` | Consultar dados. |
| `WHERE` | Filtrar registros por condições. |
| `UPDATE` | Atualizar registros. |
| `DELETE` | Excluir registros. |
| `DROP TABLE` | Excluir uma tabela e sua estrutura. |

## 10. Conclusão

Nesta aula, aprendemos a criar bancos de dados e tabelas no MySQL, definir tipos de dados e estabelecer restrições para manter a integridade das informações.

Também conhecemos os principais comandos utilizados para manipular registros: `INSERT`, `SELECT`, `UPDATE` e `DELETE`.

Essas operações formam a base do CRUD e estão presentes em praticamente todos os sistemas que utilizam bancos de dados.

Com esses conhecimentos, já temos uma base para trabalhar com dados no MySQL e avançar para consultas mais elaboradas, filtros, ordenações, funções e relacionamentos entre tabelas.