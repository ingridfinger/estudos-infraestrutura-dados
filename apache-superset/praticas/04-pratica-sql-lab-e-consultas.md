# 📊₊˚⊹ Prática 04 - SQL Lab e Consultas

## 1. Objetivo

Explorar o SQL Lab do Apache Superset, executar consultas SQL em um banco de dados MySQL conectado à plataforma, analisar os resultados e criar um dataset virtual para utilização em visualizações.

## 2. Ambiente utilizado

- **Apache Superset:** versão 6.1.0
- **Banco de dados:** MySQL 8.4
- **Database:** `estudos_mysql`
- **Conexão no Superset:** `estudos_mysql`
- **Tabelas utilizadas:** `funcionarios` e `setores`

## 3. Acessando o SQL Lab

1. Acessar o Apache Superset pelo endereço `http://localhost:8088`.
2. Abrir a opção **SQL Lab**.
3. Selecionar a conexão com o banco de dados `estudos_mysql`.
4. Abrir uma nova consulta (*New Query*).

O Schema Browser apresentou as tabelas `funcionarios` e `setores`, permitindo consultar suas estruturas e colunas.

## 4. Executando consultas SQL

### 4.1. Consultando os funcionários

```sql
SELECT * FROM funcionarios;
```

A consulta retornou os três registros cadastrados na tabela `funcionarios`, permitindo visualizar os dados disponíveis.

### 4.2. Consultando os setores

```sql
SELECT * FROM setores;
```

A consulta retornou os setores cadastrados: Inteligencia de Dados e Tecnologia.

### 4.3. Aplicando filtros

Consulta para identificar funcionários com salário superior a R$ 3.000,00:

```sql
SELECT
    nome,
    cargo,
    salario
FROM funcionarios
WHERE salario > 3000;
```

**Resultado:** Ana Souza, Analista de Dados, com salário de R$ 4.800,00.

### 4.4. Ordenando os resultados

Consulta para ordenar os funcionários pelo salário, do maior para o menor:

```sql
SELECT
    nome,
    salario
FROM funcionarios
ORDER BY salario DESC;
```

**Resultado:** os registros foram apresentados em ordem decrescente de salário.

### 4.5. Utilizando INNER JOIN

Consulta para relacionar funcionários e setores:

```sql
SELECT
    f.nome,
    f.cargo,
    s.nome_setor
FROM funcionarios f
INNER JOIN setores s
    ON f.id_setor = s.id;
```

**Resultado:** foram retornados os funcionários que possuem correspondência entre suas referências de setor e os registros da tabela `setores`.

### 4.6. Utilizando LEFT JOIN

Consulta para visualizar todos os funcionários, inclusive aqueles sem setor associado:

```sql
SELECT
    f.nome,
    f.cargo,
    s.nome_setor
FROM funcionarios f
LEFT JOIN setores s
    ON f.id_setor = s.id;
```

**Resultado:** os três funcionários foram apresentados. Beatriz Lima apareceu com o campo `nome_setor` vazio, pois não possui setor associado.

### 4.7. Utilizando GROUP BY e funções de agregação

Consulta para calcular a quantidade de funcionários e a média salarial por setor:

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    AVG(salario) AS media_salarial
FROM funcionarios
GROUP BY setor;
```

**Resultado:** os funcionários foram agrupados de acordo com o setor, apresentando a quantidade de registros e a média salarial de cada grupo.

### 4.8. Utilizando HAVING

Consulta para apresentar somente os setores cuja média salarial seja superior a R$ 2.500,00:

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    AVG(salario) AS media_salarial
FROM funcionarios
GROUP BY setor
HAVING AVG(salario) > 2500;
```

**Resultado:** somente o setor Inteligencia de Dados foi apresentado, com dois funcionários e média salarial de R$ 3.500,00.

## 5. Salvando consultas e criando um dataset virtual

Após executar as consultas, foi realizada a criação de uma consulta reutilizável no Superset.

1. Salvar a consulta com o nome `Media salarial por setor`.
2. Utilizar a opção **Save or Overwrite Dataset**.
3. Selecionar **Save as new**.
4. Definir o nome `media_salarial_por_setor`.
5. Salvar o dataset virtual.

O dataset foi disponibilizado na seção **Data → Datasets**, associado ao banco `mysql` e ao schema `estudos_mysql`.

### 5.1. Consulta SQL do dataset virtual

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    AVG(salario) AS media_salarial
FROM funcionarios
GROUP BY setor
HAVING AVG(salario) > 2500;
```

O dataset virtual armazena a consulta SQL no Superset, permitindo utilizar seu resultado em visualizações sem criar uma tabela física no MySQL.

## 6. Criando uma visualização

A partir do dataset virtual `media_salarial_por_setor`, foi criada uma visualização do tipo **Table**.

Procedimentos:

1. Acessar **Charts → + Chart**.
2. Selecionar o dataset `media_salarial_por_setor`.
3. Escolher o tipo de visualização **Table**.
4. Configurar as colunas:
   - `setor`
   - `quantidade_funcionarios`
   - `media_salarial`
5. Selecionar o modo **Raw records** para apresentar os registros sem uma nova agregação.
6. Manter os campos de métricas e ordenação adicionais sem configuração.
7. Executar a criação do gráfico.
8. Salvar com o nome **Média salarial por setor**.

### 6.1. Resultado da visualização

| Setor | Quantidade de funcionários | Média salarial |
|---|---:|---:|
| Inteligencia de Dados | 2 | 3500 |

A visualização apresentou corretamente os dados retornados pela consulta SQL.

## 7. Conhecimentos desenvolvidos

- Navegação e utilização do SQL Lab.
- Execução de consultas SQL diretamente pelo Superset.
- Aplicação de filtros e ordenação.
- Utilização de relacionamentos com `INNER JOIN` e `LEFT JOIN`.
- Aplicação de funções de agregação.
- Agrupamento de dados com `GROUP BY` e filtragem com `HAVING`.
- Salvamento e reutilização de consultas.
- Criação de datasets virtuais.
- Criação e configuração de gráficos do tipo Table.

## 8. Considerações finais

A prática permitiu explorar o SQL Lab como ferramenta de consulta e análise de dados dentro do Apache Superset. Também foi possível compreender como consultas SQL podem ser transformadas em datasets virtuais e utilizadas na criação de visualizações.

O exercício demonstrou a integração entre o banco de dados MySQL, o SQL Lab, os datasets e os gráficos do Superset.