# 🗄️₊˚⊹ Aula 05 - Prática: Criação de bancos, tabelas e manipulação de dados

## 1. Objetivo da prática

Nesta prática, foram utilizados comandos SQL para criar uma tabela, inserir registros, consultar informações, atualizar dados e excluir registros.

O objetivo foi compreender, na prática, as operações fundamentais de manipulação de dados, conhecidas como CRUD.

## 2. Acessando o MySQL

Primeiramente, foi iniciado o container do MySQL utilizando Docker.

No PowerShell:

```powershell
docker exec -it mysql-aula04 mysql -u root -p
```

Após acessar o MySQL, foi selecionado o banco de dados utilizado nos estudos:

```sql
USE estudos_mysql;
```

Para verificar qual banco estava selecionado:

```sql
SELECT DATABASE();
```

## 3. Criando a tabela

Foi criada a tabela `funcionarios` para armazenar informações dos funcionários.

```sql
CREATE TABLE funcionarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cargo VARCHAR(100) NOT NULL,
    setor VARCHAR(100),
    salario DECIMAL(10,2)
);
```

A tabela possui as seguintes colunas:

| Coluna | Tipo | Descrição |
|---|---|---|
| id | INT | Identificador do funcionário |
| nome | VARCHAR(100) | Nome do funcionário |
| cargo | VARCHAR(100) | Cargo ocupado |
| setor | VARCHAR(100) | Setor de atuação |
| salario | DECIMAL(10,2) | Salário do funcionário |

O campo `id` foi definido como chave primária e utiliza `AUTO_INCREMENT` para gerar identificadores automaticamente.

Para verificar se a tabela foi criada:

```sql
SHOW TABLES;
```

Para visualizar sua estrutura:

```sql
DESCRIBE funcionarios;
```

## 4. Inserindo registros — INSERT

Depois de criar a tabela, foram inseridos três funcionários utilizando o comando `INSERT INTO`.

```sql
INSERT INTO funcionarios (nome, cargo, setor, salario)
VALUES
('Ana Souza', 'Analista de Dados', 'Inteligencia de Dados', 4500.00),
('Lucas Mendes', 'Desenvolvedor', 'Tecnologia', 5200.00),
('Mariana Costa', 'Estagiaria', 'Inteligencia de Dados', 1800.00);
```

Para conferir os registros inseridos:

```sql
SELECT * FROM funcionarios;
```

Resultado inicial:

| id | nome | cargo | setor | salario |
|---:|---|---|---|---:|
| 1 | Ana Souza | Analista de Dados | Inteligencia de Dados | 4500.00 |
| 2 | Lucas Mendes | Desenvolvedor | Tecnologia | 5200.00 |
| 3 | Mariana Costa | Estagiaria | Inteligencia de Dados | 1800.00 |

## 5. Consultando dados — SELECT

O comando `SELECT` foi utilizado para consultar os registros da tabela.

Para visualizar todas as colunas:

```sql
SELECT *
FROM funcionarios;
```

Também foi realizada a consulta de colunas específicas:

```sql
SELECT nome, cargo
FROM funcionarios;
```

Dessa forma, foram retornadas somente as informações de nome e cargo.

## 6. Atualizando registros — UPDATE

O comando `UPDATE` permite modificar informações de registros existentes.

Primeiramente, o salário de Ana Souza foi atualizado:

```sql
UPDATE funcionarios
SET salario = 4800.00
WHERE id = 1;
```

Depois, o cargo de Lucas Mendes foi alterado:

```sql
UPDATE funcionarios
SET cargo = 'Desenvolvedor Backend'
WHERE id = 2;
```

Também foi atualizado o salário de Mariana Costa:

```sql
UPDATE funcionarios
SET salario = 2200.00
WHERE id = 3;
```

Para conferir as alterações:

```sql
SELECT *
FROM funcionarios;
```

**Importante:** a cláusula `WHERE` foi utilizada para identificar exatamente qual registro deveria ser alterado. Sem ela, todos os registros da tabela poderiam ser modificados.

## 7. Excluindo registros — DELETE

O comando `DELETE` permite excluir registros de uma tabela.

Durante a prática, foi removido o registro de Lucas Mendes:

```sql
DELETE FROM funcionarios
WHERE id = 2;
```

Para verificar o resultado:

```sql
SELECT *
FROM funcionarios;
```

Após a exclusão, permaneceram os seguintes registros:

| id | nome | cargo | setor | salario |
|---:|---|---|---|---:|
| 1 | Ana Souza | Analista de Dados | Inteligencia de Dados | 4800.00 |
| 3 | Mariana Costa | Estagiaria | Inteligencia de Dados | 2200.00 |

**Atenção:** assim como no `UPDATE`, é fundamental utilizar `WHERE` no `DELETE` quando a intenção é excluir apenas registros específicos. Sem essa condição, todos os registros da tabela podem ser excluídos.

## 8. CRUD — Resumo das operações

CRUD é a sigla utilizada para representar as quatro operações fundamentais de manipulação de dados:

| Operação | Comando SQL | Função |
|---|---|---|
| Create | `INSERT INTO` | Inserir registros |
| Read | `SELECT` | Consultar registros |
| Update | `UPDATE` | Atualizar registros |
| Delete | `DELETE` | Excluir registros |

Durante a prática, foram executadas as quatro operações utilizando a tabela `funcionarios`.

## 9. Conclusão

Com esta prática, foi possível compreender como criar uma tabela e manipular seus registros utilizando comandos SQL.

Foram realizadas operações de inserção, consulta, atualização e exclusão de dados, além da verificação da estrutura da tabela.

Esses conhecimentos são fundamentais para trabalhar com bancos de dados relacionais e realizar operações de manutenção e manipulação de informações utilizando MySQL.