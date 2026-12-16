# 🗄️₊˚⊹ Aula 06 - Prática: Consultas e filtros

## 1. Objetivo da prática

Nesta prática, foram realizadas consultas na tabela `funcionarios`, utilizando diferentes condições e operadores para localizar informações específicas.

O objetivo foi compreender como filtrar, ordenar e limitar os resultados de consultas SQL.

## 2. Acessando o banco de dados

Primeiramente, foi selecionado o banco utilizado nos estudos:

```sql
USE estudos_mysql;
```

As consultas foram realizadas na tabela `funcionarios`.

Para visualizar os registros:

```sql
SELECT *
FROM funcionarios;
```

## 3. Utilizando WHERE e operadores de comparação

A cláusula `WHERE` foi utilizada para selecionar registros que atendem a determinadas condições.

Exemplo: consultar funcionários com salário superior a 3000.

```sql
SELECT *
FROM funcionarios
WHERE salario > 3000;
```

Também foram utilizados outros operadores de comparação:

```sql
-- Salário igual a 2200
SELECT *
FROM funcionarios
WHERE salario = 2200;

-- Salário diferente de 2200
SELECT *
FROM funcionarios
WHERE salario != 2200;

-- Salário maior ou igual a 3000
SELECT *
FROM funcionarios
WHERE salario >= 3000;

-- Salário menor ou igual a 3000
SELECT *
FROM funcionarios
WHERE salario <= 3000;
```

Esses operadores permitem comparar valores e selecionar somente os registros que atendem à condição informada.

## 4. Utilizando AND e OR

Os operadores lógicos permitem combinar duas ou mais condições em uma consulta.

### 4.1 AND

O operador `AND` exige que todas as condições sejam verdadeiras.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE cargo = 'Estagiaria'
AND salario > 2000;
```

A consulta retorna funcionários que possuem o cargo de estagiário e recebem mais de 2000.

### 4.2 OR

O operador `OR` permite que pelo menos uma das condições seja verdadeira.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE cargo = 'Estagiaria'
OR salario > 4000;
```

A consulta retorna funcionários que são estagiários ou possuem salário superior a 4000.

## 5. Utilizando ORDER BY

A cláusula `ORDER BY` foi utilizada para ordenar os registros de acordo com os valores de uma coluna.

Exemplo: ordenar os funcionários pelo salário em ordem crescente.

```sql
SELECT *
FROM funcionarios
ORDER BY salario ASC;
```

Para ordenar do maior salário para o menor:

```sql
SELECT *
FROM funcionarios
ORDER BY salario DESC;
```

Também foi possível ordenar por mais de uma coluna:

```sql
SELECT *
FROM funcionarios
ORDER BY setor ASC, salario DESC;
```

Nesse caso, os registros são organizados primeiro pelo setor e, depois, pelo salário em ordem decrescente dentro de cada setor.

## 6. Utilizando LIMIT

A cláusula `LIMIT` permite limitar a quantidade de registros retornados por uma consulta.

Exemplo:

```sql
SELECT *
FROM funcionarios
LIMIT 2;
```

Também foi combinada com `ORDER BY` para consultar o funcionário com maior salário:

```sql
SELECT *
FROM funcionarios
ORDER BY salario DESC
LIMIT 1;
```

Assim, a consulta retorna somente o primeiro registro após a ordenação.

## 7. Utilizando LIKE

O operador `LIKE` foi utilizado para pesquisar padrões em valores de texto.

Foram testados os caracteres especiais `%` e `_`.

### 7.1 Utilizando %

O caractere `%` representa qualquer quantidade de caracteres, inclusive nenhum.

```sql
-- Nomes que começam com A
SELECT *
FROM funcionarios
WHERE nome LIKE 'A%';

-- Nomes que terminam com a
SELECT *
FROM funcionarios
WHERE nome LIKE '%a';

-- Nomes que contêm Ana
SELECT *
FROM funcionarios
WHERE nome LIKE '%Ana%';
```

### 7.2 Utilizando _

O caractere `_` representa exatamente um caractere.

```sql
SELECT *
FROM funcionarios
WHERE nome LIKE '____';
```

Nesse exemplo, são pesquisados nomes com exatamente quatro caracteres.

## 8. Utilizando IN

O operador `IN` permite verificar se um valor corresponde a algum dos valores de uma lista.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE cargo IN ('Estagiaria', 'Analista de Dados');
```

Essa consulta retorna funcionários que possuem qualquer um dos cargos informados.

O `IN` também pode substituir várias condições conectadas por `OR`, deixando a consulta mais organizada.

## 9. Utilizando BETWEEN

O operador `BETWEEN` permite filtrar valores dentro de um intervalo.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE salario BETWEEN 2000 AND 5000;
```

A consulta retorna funcionários com salários entre 2000 e 5000.

**Importante:** os dois limites são inclusivos. Portanto, valores iguais a 2000 ou 5000 também são considerados.

## 10. Verificando valores NULL

Durante a prática, também foi trabalhada a identificação de valores nulos.

Para isso, foi utilizado `IS NULL`:

```sql
SELECT *
FROM funcionarios
WHERE setor IS NULL;
```

A consulta retorna os funcionários que não possuem valor informado na coluna `setor`.

Também foi utilizado `IS NOT NULL`:

```sql
SELECT *
FROM funcionarios
WHERE setor IS NOT NULL;
```

Nesse caso, são retornados somente os registros que possuem algum valor na coluna.

Para compreender esse comportamento, o setor de Mariana foi temporariamente definido como `NULL`:

```sql
UPDATE funcionarios
SET setor = NULL
WHERE id = 3;
```

Depois, foi possível localizar o registro utilizando `IS NULL`.

Ao finalizar o teste, o valor original foi restaurado:

```sql
UPDATE funcionarios
SET setor = 'Inteligencia de Dados'
WHERE id = 3;
```

**Importante:** valores `NULL` representam ausência de informação. Por isso, não devem ser comparados utilizando `= NULL` ou `!= NULL`.

## 11. Combinando diferentes filtros

Por fim, foram estudadas consultas que combinam diferentes cláusulas para obter resultados mais específicos.

Exemplo:

```sql
SELECT nome, cargo, salario
FROM funcionarios
WHERE salario >= 2000
AND cargo = 'Estagiaria'
ORDER BY salario DESC
LIMIT 5;
```

Nessa consulta:

1. São selecionadas as colunas `nome`, `cargo` e `salario`.
2. São filtrados os funcionários com salário maior ou igual a 2000.
3. São considerados somente aqueles com cargo de estagiário.
4. Os resultados são ordenados pelo salário em ordem decrescente.
5. A quantidade de registros é limitada a cinco.

## 12. Conclusão

Com esta prática, foi possível compreender como realizar consultas mais específicas no MySQL, utilizando condições, operadores lógicos e filtros.

Também foram exploradas funcionalidades de ordenação, limitação de resultados, pesquisa por padrões de texto e identificação de valores nulos.

Esses recursos permitem localizar e organizar informações de maneira mais eficiente, sendo fundamentais para consultas e análises em bancos de dados.