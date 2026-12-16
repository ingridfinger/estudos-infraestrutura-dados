# 🗄️₊˚⊹ Aula 04 - Funções de agregação e agrupamentos

## 1. Introdução

As funções de agregação permitem realizar cálculos sobre um conjunto de registros de uma tabela, retornando um único resultado para cada operação.

Elas são muito utilizadas na análise de dados, pois permitem calcular quantidades, somas, médias e identificar valores máximos e mínimos.

No MySQL, as principais funções de agregação são:

- `COUNT()`
- `SUM()`
- `AVG()`
- `MIN()`
- `MAX()`

Também podemos utilizar `GROUP BY` para agrupar registros e `HAVING` para filtrar os grupos resultantes.

## 2. COUNT() — Contando registros

A função `COUNT()` permite contar a quantidade de registros ou valores de uma coluna.

**COUNT(*):** conta todas as linhas retornadas pela consulta, independentemente de existirem valores nulos nas colunas.

```sql
SELECT COUNT(*)
FROM funcionarios;
```

**COUNT(coluna):** conta somente os registros que possuem valores não nulos na coluna informada.

```sql
SELECT COUNT(setor)
FROM funcionarios;
```

A diferença é importante: enquanto `COUNT(*)` considera todas as linhas, `COUNT(coluna)` ignora os valores `NULL` daquela coluna.

## 3. SUM() — Somando valores

A função `SUM()` calcula a soma dos valores de uma coluna numérica.

Exemplo:

```sql
SELECT SUM(salario)
FROM funcionarios;
```

Essa consulta retorna a soma dos salários de todos os funcionários.

Também podemos utilizar um filtro:

```sql
SELECT SUM(salario)
FROM funcionarios
WHERE setor = 'Inteligencia de Dados';
```

Nesse caso, são somados somente os salários dos funcionários que pertencem ao setor informado.

## 4. AVG() — Calculando médias

A função `AVG()` calcula a média aritmética dos valores de uma coluna numérica.

Exemplo:

```sql
SELECT AVG(salario)
FROM funcionarios;
```

O resultado representa a média salarial dos funcionários.

Podemos utilizar `ROUND()` para arredondar o resultado e definir a quantidade de casas decimais.

```sql
SELECT ROUND(AVG(salario), 2)
FROM funcionarios;
```

Nesse exemplo, a média será apresentada com duas casas decimais.

**Importante:** assim como outras funções de agregação que operam sobre valores, `AVG()` ignora valores `NULL`.

## 5. MIN() e MAX() — Identificando valores extremos

As funções `MIN()` e `MAX()` permitem identificar, respectivamente, o menor e o maior valor de uma coluna.

**MIN():**

```sql
SELECT MIN(salario)
FROM funcionarios;
```

Retorna o menor salário registrado.

**MAX():**

```sql
SELECT MAX(salario)
FROM funcionarios;
```

Retorna o maior salário registrado.

Essas funções também podem ser utilizadas com outros tipos de dados, como datas e textos, respeitando a ordem de comparação de cada tipo.

## 6. GROUP BY — Agrupando registros

A cláusula `GROUP BY` permite agrupar registros que possuem o mesmo valor em uma ou mais colunas.

É muito utilizada em conjunto com funções de agregação para produzir resultados separados por categorias.

Exemplo:

```sql
SELECT setor, COUNT(*)
FROM funcionarios
GROUP BY setor;
```

Essa consulta agrupa os funcionários por setor e conta quantos registros existem em cada grupo.

Também podemos utilizar outras funções de agregação:

```sql
SELECT setor, SUM(salario)
FROM funcionarios
GROUP BY setor;
```

Nesse caso, os salários são somados separadamente para cada setor.

Outro exemplo:

```sql
SELECT setor, ROUND(AVG(salario), 2)
FROM funcionarios
GROUP BY setor;
```

Essa consulta calcula a média salarial de cada setor.

**Importante:** quando utilizamos `GROUP BY`, as colunas selecionadas que não estão dentro de funções de agregação geralmente precisam fazer parte do agrupamento.

## 7. HAVING — Filtrando grupos

A cláusula `HAVING` permite aplicar condições aos grupos formados pelo `GROUP BY`.

Ela é especialmente útil quando queremos filtrar resultados com base em uma função de agregação.

Exemplo:

```sql
SELECT setor, SUM(salario)
FROM funcionarios
GROUP BY setor
HAVING SUM(salario) > 3000;
```

Essa consulta:

1. Agrupa os funcionários por setor.
2. Calcula a soma dos salários de cada grupo.
3. Retorna somente os setores cuja soma salarial seja superior a 3000.

## 8. Diferença entre WHERE e HAVING

Embora ambas as cláusulas permitam filtrar resultados, elas são utilizadas em momentos diferentes da consulta.

| WHERE | HAVING |
|---|---|
| Filtra registros individuais | Filtra grupos |
| Atua antes do agrupamento | Atua depois do agrupamento |
| Geralmente utilizado para condições sobre colunas individuais | Muito utilizado com funções de agregação |

**Exemplo com WHERE:**

```sql
SELECT setor, SUM(salario)
FROM funcionarios
WHERE salario > 2000
GROUP BY setor;
```

Primeiro, são selecionados somente os funcionários com salário superior a 2000. Depois, os registros restantes são agrupados por setor e seus salários são somados.

**Exemplo com HAVING:**

```sql
SELECT setor, SUM(salario)
FROM funcionarios
GROUP BY setor
HAVING SUM(salario) > 3000;
```

Nesse caso, todos os registros participam do agrupamento. Depois, são mantidos somente os grupos cuja soma salarial seja superior a 3000.

Podemos utilizar as duas cláusulas na mesma consulta:

```sql
SELECT setor, SUM(salario)
FROM funcionarios
WHERE salario > 2000
GROUP BY setor
HAVING SUM(salario) > 3000;
```

Assim, primeiro filtramos os funcionários individualmente e, depois, filtramos os grupos formados.

## 9. Combinando agrupamentos e ordenação

Também podemos combinar `GROUP BY`, funções de agregação, `HAVING` e `ORDER BY` para produzir consultas mais completas.

Exemplo:

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    SUM(salario) AS total_salarios,
    ROUND(AVG(salario), 2) AS media_salarial
FROM funcionarios
GROUP BY setor
HAVING COUNT(*) > 1
ORDER BY total_salarios DESC;
```

Essa consulta:

1. Agrupa os funcionários por setor.
2. Conta a quantidade de funcionários em cada setor.
3. Calcula a soma e a média dos salários.
4. Mantém somente os setores com mais de um funcionário.
5. Ordena os resultados pela soma dos salários, do maior para o menor.

O uso de `AS` permite definir nomes (aliases) para as colunas resultantes, facilitando a leitura dos resultados.

## 10. Resumo

| Comando ou função | Função |
|---|---|
| `COUNT(*)` | Conta todas as linhas |
| `COUNT(coluna)` | Conta valores não nulos de uma coluna |
| `SUM()` | Soma valores numéricos |
| `AVG()` | Calcula a média |
| `ROUND()` | Arredonda um valor |
| `MIN()` | Retorna o menor valor |
| `MAX()` | Retorna o maior valor |
| `GROUP BY` | Agrupa registros com valores iguais |
| `HAVING` | Filtra grupos |
| `WHERE` | Filtra registros individuais |
| `ORDER BY` | Ordena os resultados |
| `AS` | Define um alias para uma coluna ou expressão |

As funções de agregação e os agrupamentos são ferramentas importantes para análise de dados, pois permitem transformar registros individuais em informações resumidas, facilitando a interpretação e a comparação de resultados.