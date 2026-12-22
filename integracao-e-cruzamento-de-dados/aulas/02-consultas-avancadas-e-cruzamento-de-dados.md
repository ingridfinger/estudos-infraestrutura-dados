# Aula 02 - Consultas Avançadas e Cruzamento de Dados 🎀

## 1. Introdução

Consultas SQL permitem buscar, combinar, filtrar e organizar informações armazenadas em bancos de dados.

Em análises de dados, muitas vezes precisamos trabalhar com informações distribuídas em diferentes tabelas, realizar cálculos e preparar resultados para relatórios e dashboards.

Nesta aula, aprofundamos alguns recursos do SQL que permitem construir consultas mais elaboradas e organizar melhor os dados para análise.

## 2. JOIN com Múltiplas Tabelas

Uma consulta SQL pode utilizar vários `JOIN` para combinar informações de três ou mais tabelas.

Cada `JOIN` estabelece uma relação entre a tabela atual e outra tabela, utilizando uma condição definida com `ON`.

### Exemplo

```sql
SELECT
    f.nome,
    s.nome_setor,
    p.nome_projeto
FROM funcionarios AS f
INNER JOIN setores AS s
    ON f.id_setor = s.id
INNER JOIN projetos AS p
    ON f.id_projeto = p.id;
```

Nesse exemplo:

- A tabela `funcionarios` é utilizada como base.
- O primeiro `INNER JOIN` relaciona funcionários e setores.
- O segundo `INNER JOIN` relaciona funcionários e projetos.
- O resultado apresenta informações das três tabelas.

*Observação: o exemplo utiliza uma estrutura fictícia para demonstrar o relacionamento entre as tabelas.*

### Relacionamentos e quantidade de registros

Em relacionamentos de um para muitos (1:N) ou muitos para muitos (N:N), um mesmo registro pode aparecer em várias linhas no resultado de um JOIN.

Por exemplo, se um funcionário participa de três projetos diferentes, ele poderá aparecer em três linhas, uma para cada projeto.

Isso não significa necessariamente que existam registros duplicados. Cada linha representa uma associação diferente.

### INNER JOIN e LEFT JOIN

Quando trabalhamos com relacionamentos, é importante compreender como os diferentes tipos de JOIN tratam registros sem correspondência.

- `INNER JOIN`: retorna somente os registros que possuem correspondência nas duas tabelas.
- `LEFT JOIN`: retorna todos os registros da tabela à esquerda, mesmo quando não existe correspondência na tabela à direita. Nesse caso, os campos sem correspondência recebem `NULL`.

Por exemplo, um funcionário que não participa de nenhum projeto não aparecerá em um `INNER JOIN` entre funcionários e projetos, mas poderá aparecer em um `LEFT JOIN` iniciado pela tabela de funcionários.

## 3. Subconsultas (Subqueries)

Uma subconsulta é uma consulta SQL executada dentro de outra consulta.

Ela permite utilizar o resultado de um `SELECT` como parte de outra operação, facilitando filtros e cálculos mais elaborados.

### 3.1 Subconsulta no WHERE

Podemos utilizar uma subconsulta no `WHERE` para filtrar registros com base no resultado de outra consulta.

**Exemplo:** encontrar funcionários que recebem acima da média salarial da empresa.

```sql
SELECT nome, salario
FROM funcionarios
WHERE salario > (
    SELECT AVG(salario)
    FROM funcionarios
);
```

Nesse exemplo:

- A consulta externa seleciona o nome e o salário dos funcionários.
- A subconsulta calcula a média salarial.
- O `WHERE` compara o salário de cada funcionário com a média calculada.

Uma vantagem é que o cálculo é realizado automaticamente durante a execução da consulta, sem precisar informar manualmente o valor da média.

### 3.2 Subconsulta no FROM

Também podemos utilizar uma subconsulta no `FROM`, tratando seu resultado como uma tabela temporária.

**Exemplo:** calcular a média salarial de cada setor.

```sql
SELECT *
FROM (
    SELECT
        setor,
        AVG(salario) AS media_salarial
    FROM funcionarios
    GROUP BY setor
) AS medias;
```

Nesse exemplo:

- A subconsulta seleciona os setores e calcula a média salarial.
- O `GROUP BY setor` agrupa os funcionários de acordo com seus setores.
- O resultado é utilizado como uma tabela temporária chamada `medias`.
- A consulta externa seleciona os registros dessa tabela.

### 3.3 Subconsultas com funções de agregação

Subconsultas podem trabalhar com funções de agregação, como:

- `COUNT()`: quantidade de registros.
- `SUM()`: soma dos valores.
- `AVG()`: média dos valores.
- `MIN()`: menor valor.
- `MAX()`: maior valor.

Esses recursos permitem realizar cálculos e utilizar os resultados em outras consultas.

## 4. CTEs (Common Table Expressions)

Uma CTE é uma estrutura que permite criar um resultado temporário dentro de uma consulta SQL.

Ela é declarada utilizando a palavra-chave `WITH` e pode ser utilizada pela consulta principal.

As CTEs ajudam a organizar consultas complexas, tornando o código mais legível e facilitando a compreensão das etapas de processamento.

### Exemplo

Imagine que queremos calcular a média salarial de cada setor e mostrar somente aqueles cuja média seja superior a R$ 3.000.

```sql
WITH medias AS (
    SELECT
        setor,
        AVG(salario) AS media_salarial
    FROM funcionarios
    GROUP BY setor
)
SELECT *
FROM medias
WHERE media_salarial > 3000;
```

Nesse exemplo:

1. A CTE chamada `medias` calcula a média salarial de cada setor.
2. A consulta principal utiliza o resultado da CTE.
3. O `WHERE` filtra os setores cuja média salarial é superior a R$ 3.000.

### Vantagens das CTEs

- Melhor organização das consultas.
- Maior legibilidade do código.
- Separação de etapas de processamento.
- Facilidade para trabalhar com consultas mais elaboradas.

Uma CTE não é uma tabela permanente. Ela existe durante a execução da instrução SQL.

## 5. UNION e UNION ALL

Os comandos `UNION` e `UNION ALL` permitem combinar os resultados de duas ou mais consultas `SELECT`, colocando os registros um abaixo do outro.

### 5.1 UNION

O `UNION` combina os resultados e remove linhas duplicadas.

**Exemplo:**

```sql
SELECT nome FROM funcionarios_2025

UNION

SELECT nome FROM funcionarios_2026;
```

Se um mesmo nome aparecer nas duas consultas, ele será apresentado apenas uma vez, desde que as linhas retornadas sejam iguais.

### 5.2 UNION ALL

O `UNION ALL` também combina os resultados, mas mantém as duplicidades.

**Exemplo:**

```sql
SELECT nome FROM funcionarios_2025

UNION ALL

SELECT nome FROM funcionarios_2026;
```

Se um mesmo nome aparecer nas duas consultas, ele será apresentado nas duas ocorrências.

### Diferenças entre UNION e UNION ALL

| UNION | UNION ALL |
|---|---|
| Remove linhas duplicadas. | Mantém linhas duplicadas. |
| Retorna registros distintos. | Retorna todas as ocorrências. |
| Realiza a eliminação de duplicidades. | Não realiza essa eliminação. |

### Regras para utilização

Para combinar consultas utilizando `UNION` ou `UNION ALL`:

- Todas as consultas precisam retornar a mesma quantidade de colunas.
- As colunas correspondentes precisam apresentar tipos de dados compatíveis.
- As colunas precisam estar na mesma ordem.

**Observação:** a identificação de duplicidades considera todas as colunas retornadas pela consulta. Portanto, registros com o mesmo nome, mas salários diferentes, não serão considerados linhas duplicadas quando ambas as colunas forem selecionadas.

## 6. Cruzamento de Dados Aplicado à Análise

Os recursos estudados podem ser utilizados em conjunto para preparar dados destinados a relatórios, indicadores e dashboards.

Cada recurso possui uma finalidade:

| Recurso | Aplicação |
|---|---|
| JOIN com múltiplas tabelas | Combinar informações de diferentes tabelas. |
| Subconsultas | Realizar cálculos e utilizar seus resultados em outras consultas. |
| CTEs | Organizar consultas em etapas temporárias. |
| UNION | Combinar resultados removendo duplicidades. |
| UNION ALL | Combinar resultados mantendo duplicidades. |

### Exemplo aplicado

Imagine que precisamos preparar um relatório com:

- Nome do setor.
- Quantidade de funcionários.
- Média salarial.
- Maior salário.

Podemos utilizar uma consulta com agrupamento e funções de agregação:

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    AVG(salario) AS media_salarial,
    MAX(salario) AS maior_salario
FROM funcionarios
GROUP BY setor;
```

O resultado apresenta indicadores organizados por setor, que podem ser utilizados posteriormente na construção de gráficos e dashboards.

### Preparação dos dados para visualização

Antes de construir um dashboard, é importante preparar os dados para garantir que as informações apresentadas sejam relevantes, organizadas e consistentes.

Consultas SQL ajudam a:

- Selecionar informações relevantes.
- Combinar dados de diferentes fontes.
- Calcular indicadores.
- Organizar registros.
- Evitar informações desnecessárias.
- Preparar resultados para ferramentas de visualização, como o Apache Superset.

## 7. Conclusão

Consultas avançadas permitem trabalhar com dados de maneira mais organizada e eficiente.

Nesta aula, foram estudados JOINs com múltiplas tabelas, subconsultas, CTEs, UNION e UNION ALL, além de suas aplicações no cruzamento e preparação de dados.

Esses recursos são importantes para construir consultas mais elaboradas, gerar indicadores e preparar informações para análises e visualizações.