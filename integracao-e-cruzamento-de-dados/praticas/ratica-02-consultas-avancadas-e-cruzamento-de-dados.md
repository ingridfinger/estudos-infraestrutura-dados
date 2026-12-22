# Aula 02 - Consultas Avançadas e Cruzamento de Dados 🎀

## 1. Objetivo

Praticar consultas SQL avançadas para combinar informações de diferentes tabelas, realizar cálculos, organizar consultas complexas e consolidar dados para análises.

Durante a prática, foram utilizados relacionamentos entre funcionários, setores e projetos, além de subconsultas, CTEs, UNION e funções de agregação.

## 2. Ambiente utilizado

- **Banco de dados:** MySQL 8.4
- **Container Docker:** `mysql-aula04`
- **Banco:** `estudos_mysql`
- **Tabelas utilizadas:** `funcionarios` e `setores`
- **Tabelas criadas:** `projetos` e `funcionario_projetos`

## 3. Preparação das tabelas

Inicialmente, foram consultadas as tabelas existentes no banco de dados e verificadas suas estruturas.

Em seguida, foram criadas duas novas tabelas para representar os projetos e o relacionamento entre funcionários e projetos.

### 3.1. Tabela projetos

```sql
CREATE TABLE projetos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome_projeto VARCHAR(100) NOT NULL
);
```

Foram cadastrados três projetos inicialmente:

```sql
INSERT INTO projetos (nome_projeto)
VALUES
    ('Sistema de Relatorios'),
    ('Portal de Servicos'),
    ('Analise de Dados');
```

Posteriormente, foi adicionado o projeto `Aplicativo Interno`, sem funcionários associados, para testar o comportamento do LEFT JOIN.

### 3.2. Tabela funcionario_projetos

Como um funcionário pode participar de vários projetos e um projeto pode possuir vários funcionários, foi criada uma tabela associativa para representar o relacionamento N:N.

```sql
CREATE TABLE funcionario_projetos (
    id_funcionario INT NOT NULL,
    id_projeto INT NOT NULL,
    PRIMARY KEY (id_funcionario, id_projeto),
    FOREIGN KEY (id_funcionario) REFERENCES funcionarios(id),
    FOREIGN KEY (id_projeto) REFERENCES projetos(id)
);
```

Foram cadastradas sete associações entre funcionários e projetos:

```sql
INSERT INTO funcionario_projetos (id_funcionario, id_projeto)
VALUES
    (1, 1),
    (1, 2),
    (3, 1),
    (5, 2),
    (5, 3),
    (6, 3),
    (7, 1);
```

A chave primária composta impede que a mesma associação entre funcionário e projeto seja cadastrada mais de uma vez.

## 4. JOIN com múltiplas tabelas

Foram utilizadas três tabelas na mesma consulta para relacionar funcionários, projetos e suas associações.

```sql
SELECT
    f.nome,
    p.nome_projeto
FROM funcionario_projetos AS fp
INNER JOIN funcionarios AS f
    ON fp.id_funcionario = f.id
INNER JOIN projetos AS p
    ON fp.id_projeto = p.id
ORDER BY f.nome, p.nome_projeto;
```

A consulta retornou sete associações entre funcionários e projetos.

Foi observado que um funcionário associado a mais de um projeto aparece em mais de uma linha. Isso acontece porque cada linha representa uma associação entre funcionário e projeto, não necessariamente um registro duplicado.

Também foi testada a inversão da perspectiva, iniciando a consulta pela tabela `projetos`:

```sql
SELECT
    p.nome_projeto,
    f.nome AS funcionario
FROM projetos AS p
INNER JOIN funcionario_projetos AS fp
    ON p.id = fp.id_projeto
INNER JOIN funcionarios AS f
    ON fp.id_funcionario = f.id
ORDER BY p.nome_projeto, f.nome;
```

### 4.1. Utilizando LEFT JOIN

Para visualizar também os projetos sem funcionários associados, foi utilizada uma consulta com LEFT JOIN:

```sql
SELECT
    p.nome_projeto,
    f.nome AS funcionario
FROM projetos AS p
LEFT JOIN funcionario_projetos AS fp
    ON p.id = fp.id_projeto
LEFT JOIN funcionarios AS f
    ON fp.id_funcionario = f.id
ORDER BY p.nome_projeto, f.nome;
```

O resultado apresentou oito linhas, incluindo o projeto `Aplicativo Interno`, que apareceu com o funcionário como NULL.

Isso demonstrou que o LEFT JOIN mantém todos os registros da tabela à esquerda, mesmo quando não existem correspondências nas tabelas relacionadas.

## 5. Subconsultas (Subqueries)

Foram realizadas consultas utilizando SELECTs internos para calcular valores e utilizar seus resultados em consultas externas.

### 5.1. Subconsulta no WHERE

Primeiramente, foi calculada a média salarial geral:

```sql
SELECT AVG(salario) AS media_salarial
FROM funcionarios;
```

Resultado: R$ 4.345,00.

Em seguida, foi utilizada uma subconsulta para retornar os funcionários que recebem acima dessa média:

```sql
SELECT
    nome,
    salario
FROM funcionarios
WHERE salario > (
    SELECT AVG(salario)
    FROM funcionarios
)
ORDER BY salario DESC;
```

A subconsulta calcula automaticamente a média salarial, permitindo que a consulta principal compare o salário de cada funcionário com esse valor.

O resultado apresentou dez funcionários com salários acima da média geral.

### 5.2. Subconsulta no FROM

Também foi utilizada uma subconsulta no FROM para calcular a média salarial por setor:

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

A consulta interna agrupa os funcionários por setor e calcula a média salarial de cada grupo. Seu resultado é utilizado pela consulta externa como uma tabela derivada chamada `medias`.

Foi observado que os funcionários sem setor informado também formam um grupo, identificado como NULL.

Em seguida, foi aplicado um filtro sobre o resultado da subconsulta:

```sql
SELECT *
FROM (
    SELECT
        setor,
        AVG(salario) AS media_salarial
    FROM funcionarios
    GROUP BY setor
) AS medias
WHERE media_salarial > 4000;
```

O resultado apresentou os setores Inteligencia de Dados, Tecnologia e Financeiro, cujas médias salariais são superiores a R$ 4.000,00.

## 6. CTEs (Common Table Expressions)

Foram utilizadas CTEs para organizar consultas em etapas, utilizando a instrução WITH.

### 6.1. Utilizando uma CTE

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
WHERE media_salarial > 4000;
```

A CTE `medias` calcula a média salarial de cada setor. A consulta principal utiliza esse resultado para filtrar os setores com média superior a R$ 4.000,00.

### 6.2. Utilizando múltiplas CTEs

Também foi realizada uma consulta com duas CTEs para calcular a média salarial e a quantidade de funcionários por setor:

```sql
WITH medias AS (
    SELECT
        setor,
        AVG(salario) AS media_salarial
    FROM funcionarios
    GROUP BY setor
),
quantidades AS (
    SELECT
        setor,
        COUNT(*) AS quantidade_funcionarios
    FROM funcionarios
    GROUP BY setor
)
SELECT
    m.setor,
    m.media_salarial,
    q.quantidade_funcionarios
FROM medias AS m
INNER JOIN quantidades AS q
    ON m.setor <=> q.setor;
```

O resultado apresentou a média salarial e a quantidade de funcionários de cada setor.

Foi utilizado o operador `<=>`, específico do MySQL, que realiza uma comparação considerando também valores NULL. Dessa forma, o setor sem identificação pôde ser relacionado corretamente entre as duas CTEs.

As CTEs ajudam a dividir consultas complexas em etapas menores, facilitando a leitura, a organização e a manutenção do código SQL.

## 7. UNION e UNION ALL

Foram utilizadas as instruções UNION e UNION ALL para combinar resultados de diferentes consultas SELECT.

### 7.1. Utilizando UNION

A primeira consulta combinou funcionários dos setores Financeiro e Tecnologia:

```sql
SELECT nome, setor
FROM funcionarios
WHERE setor = 'Financeiro'

UNION

SELECT nome, setor
FROM funcionarios
WHERE setor = 'Tecnologia';
```

O resultado apresentou nove funcionários, sendo quatro do Financeiro e cinco da Tecnologia.

O UNION elimina linhas duplicadas do resultado combinado.

### 7.2. Utilizando UNION ALL

A mesma consulta foi executada utilizando UNION ALL:

```sql
SELECT nome, setor
FROM funcionarios
WHERE setor = 'Financeiro'

UNION ALL

SELECT nome, setor
FROM funcionarios
WHERE setor = 'Tecnologia';
```

O resultado também apresentou nove funcionários, pois não existiam linhas duplicadas entre os dois conjuntos.

Para visualizar a diferença entre as instruções, foi realizado um teste utilizando duas consultas idênticas para o funcionário de ID 1:

```sql
SELECT nome, setor
FROM funcionarios
WHERE id = 1

UNION

SELECT nome, setor
FROM funcionarios
WHERE id = 1;
```

O resultado apresentou apenas uma linha, pois o UNION removeu a repetição.

Em seguida, a consulta foi executada com UNION ALL:

```sql
SELECT nome, setor
FROM funcionarios
WHERE id = 1

UNION ALL

SELECT nome, setor
FROM funcionarios
WHERE id = 1;
```

Dessa vez, foram retornadas duas linhas iguais, demonstrando que o UNION ALL mantém todas as ocorrências.

**Regras para utilização:**

- As consultas precisam retornar a mesma quantidade de colunas.
- As colunas correspondentes precisam possuir tipos de dados compatíveis.
- A ordem das colunas deve corresponder ao significado desejado, pois a combinação acontece por posição.

## 8. Consolidação de indicadores para análise

Para finalizar a prática, foi construída uma consulta para consolidar indicadores dos funcionários por setor.

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    ROUND(AVG(salario), 2) AS media_salarial,
    MAX(salario) AS maior_salario,
    MIN(salario) AS menor_salario
FROM funcionarios
GROUP BY setor
ORDER BY quantidade_funcionarios DESC;
```

A consulta reuniu diferentes informações em um único resultado:

- Quantidade de funcionários por setor.
- Média salarial de cada setor.
- Maior salário de cada setor.
- Menor salário de cada setor.

O resultado obtido foi:

| Setor | Funcionários | Média salarial | Maior salário | Menor salário |
|---|---:|---:|---:|---:|
| Inteligencia de Dados | 6 | 4.616,67 | 7.200,00 | 1.900,00 |
| Tecnologia | 5 | 4.300,00 | 6.800,00 | 1.800,00 |
| Recursos Humanos | 4 | 3.625,00 | 6.200,00 | 1.700,00 |
| Financeiro | 4 | 5.300,00 | 8.500,00 | 2.900,00 |
| NULL | 1 | 2.000,00 | 2.000,00 | 2.000,00 |

O setor NULL representa o funcionário que não possui setor informado.

Essa consulta demonstra como diferentes funções de agregação podem ser combinadas para gerar indicadores organizados, que podem ser utilizados posteriormente em relatórios e dashboards.

## 9. Conclusão

A prática permitiu aplicar consultas SQL avançadas para relacionar informações de diferentes tabelas, trabalhar com relacionamentos N:N, utilizar subconsultas e CTEs, combinar resultados com UNION e UNION ALL e consolidar indicadores por setor.

Também foi possível compreender melhor como essas técnicas contribuem para o cruzamento, a organização e a preparação de dados para análises.

Esses conhecimentos são importantes para desenvolver consultas mais completas e preparar conjuntos de dados que poderão ser utilizados em ferramentas de análise e visualização, como o Apache Superset.