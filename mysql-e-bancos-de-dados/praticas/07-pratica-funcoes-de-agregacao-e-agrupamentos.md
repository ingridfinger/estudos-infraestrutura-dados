# 🗄️₊˚⊹ Aula 07 - Prática: Funções de agregação e agrupamentos

## 1. Objetivo da prática

Nesta prática, foram utilizadas funções de agregação para realizar cálculos sobre os dados armazenados na tabela `funcionarios`.

Também foram realizados agrupamentos e filtros para analisar informações, como quantidade de funcionários, soma dos salários e médias salariais por setor.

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

## 3. COUNT() — Contando registros

A função `COUNT()` foi utilizada para contar a quantidade de registros da tabela.

```sql
SELECT COUNT(*)
FROM funcionarios;
```

Essa consulta retorna a quantidade total de funcionários cadastrados.

Também foi testada a contagem de valores não nulos de uma coluna:

```sql
SELECT COUNT(setor)
FROM funcionarios;
```

Nesse caso, são contabilizados somente os funcionários que possuem um valor preenchido na coluna `setor`.

**Diferença:** `COUNT(*)` conta todas as linhas, enquanto `COUNT(coluna)` ignora os valores `NULL` daquela coluna.

## 4. SUM() — Somando salários

A função `SUM()` foi utilizada para calcular a soma dos salários dos funcionários.

```sql
SELECT SUM(salario)
FROM funcionarios;
```

Também foi realizada uma consulta considerando somente os funcionários de um setor específico:

```sql
SELECT SUM(salario)
FROM funcionarios
WHERE setor = 'Inteligencia de Dados';
```

Dessa forma, foi possível calcular o total dos salários de um grupo específico de funcionários.

## 5. AVG() — Calculando médias

A função `AVG()` foi utilizada para calcular a média salarial dos funcionários.

```sql
SELECT AVG(salario)
FROM funcionarios;
```

Para apresentar o resultado com duas casas decimais, foi utilizada a função `ROUND()`:

```sql
SELECT ROUND(AVG(salario), 2)
FROM funcionarios;
```

O `ROUND()` permite arredondar valores numéricos, facilitando a apresentação dos resultados.

## 6. MIN() e MAX() — Identificando valores extremos

As funções `MIN()` e `MAX()` foram utilizadas para identificar o menor e o maior salário registrado.

**Menor salário:**

```sql
SELECT MIN(salario)
FROM funcionarios;
```

**Maior salário:**

```sql
SELECT MAX(salario)
FROM funcionarios;
```

Essas funções permitem identificar rapidamente os valores extremos de uma coluna.

## 7. GROUP BY — Agrupando funcionários por setor

A cláusula `GROUP BY` foi utilizada para agrupar os funcionários de acordo com o setor.

Primeiramente, foi realizada uma consulta para contar a quantidade de funcionários em cada setor:

```sql
SELECT setor, COUNT(*)
FROM funcionarios
GROUP BY setor;
```

Depois, foi calculada a soma dos salários por setor:

```sql
SELECT setor, SUM(salario)
FROM funcionarios
GROUP BY setor;
```

Resultado obtido antes da inclusão da funcionária Beatriz:

| setor | SUM(salario) |
|---|---:|
| Inteligencia de Dados | 7000.00 |

Também foi calculada a média salarial de cada setor:

```sql
SELECT setor, ROUND(AVG(salario), 2)
FROM funcionarios
GROUP BY setor;
```

O agrupamento permite realizar cálculos separadamente para cada categoria, em vez de considerar todos os registros como um único conjunto.

## 8. HAVING — Filtrando grupos

A cláusula `HAVING` foi utilizada para filtrar os grupos formados pelo `GROUP BY`.

Exemplo:

```sql
SELECT setor, SUM(salario)
FROM funcionarios
GROUP BY setor
HAVING SUM(salario) > 3000;
```

Resultado obtido antes da inclusão da funcionária Beatriz:

| setor | SUM(salario) |
|---|---:|
| Inteligencia de Dados | 7000.00 |

Nesse caso, foram retornados somente os setores cuja soma dos salários era superior a 3000.

## 9. Diferença entre WHERE e HAVING

Durante a prática, também foi trabalhada a diferença entre as duas cláusulas.

**Utilizando WHERE:**

```sql
SELECT setor, SUM(salario)
FROM funcionarios
WHERE salario > 2000
GROUP BY setor;
```

Primeiro, são selecionados somente os funcionários com salário superior a 2000. Depois, os registros restantes são agrupados por setor.

**Utilizando HAVING:**

```sql
SELECT setor, SUM(salario)
FROM funcionarios
GROUP BY setor
HAVING SUM(salario) > 3000;
```

Nesse caso, todos os registros participam do agrupamento, mas somente os grupos cuja soma salarial supera 3000 são apresentados.

A diferença principal é que `WHERE` filtra registros individuais, enquanto `HAVING` filtra os grupos resultantes do agrupamento.

## 10. Combinando funções de agregação

Por fim, foram combinadas diferentes funções de agregação para obter informações resumidas sobre os funcionários.

Exemplo:

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    SUM(salario) AS total_salarios,
    ROUND(AVG(salario), 2) AS media_salarial,
    MIN(salario) AS menor_salario,
    MAX(salario) AS maior_salario
FROM funcionarios
GROUP BY setor;
```

Essa consulta permite visualizar, para cada setor:

- Quantidade de funcionários.
- Soma dos salários.
- Média salarial.
- Menor salário.
- Maior salário.

O uso de aliases com `AS` facilita a identificação de cada resultado.

## 11. Conclusão

Com esta prática, foi possível compreender como utilizar funções de agregação para resumir e analisar informações armazenadas em uma tabela.

Também foram realizados agrupamentos com `GROUP BY` e filtros com `HAVING`, além de consultas combinando diferentes funções.

Esses recursos são importantes para análise de dados, pois permitem transformar registros individuais em informações consolidadas, facilitando a interpretação dos resultados.