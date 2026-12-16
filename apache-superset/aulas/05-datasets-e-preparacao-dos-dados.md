# 📊₊˚⊹ Aula 05 - Datasets e preparação dos dados

## 1. Introdução aos Datasets no Apache Superset

No Apache Superset, um **Dataset** representa uma fonte de dados utilizada para criar gráficos, explorar informações e construir dashboards.

Ele funciona como uma camada intermediária entre o banco de dados e as visualizações, disponibilizando os campos e as informações que serão utilizados nas análises.

Os Datasets podem ser baseados em tabelas existentes no banco de dados ou em consultas SQL armazenadas no próprio Superset.

### 1.1. Tipos de Datasets

Existem dois tipos principais:

**Physical Dataset (Dataset físico)**

É baseado em uma tabela ou view já existente no banco de dados.

Exemplo:
- `funcionarios`
- `setores`

Esses Datasets utilizam estruturas que já existem na fonte de dados.

**Virtual Dataset (Dataset virtual)**

É baseado em uma consulta SQL armazenada no Apache Superset.

Permite criar uma fonte de dados personalizada a partir de consultas, incluindo filtros, agrupamentos, junções e cálculos.

Exemplo:

O Dataset `media_salarial_por_setor`, criado anteriormente, utiliza uma consulta SQL para calcular a quantidade de funcionários e a média salarial por setor.

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    AVG(salario) AS media_salarial
FROM funcionarios
GROUP BY setor
HAVING AVG(salario) > 2500;
```

Diferentemente de uma tabela física, o Dataset virtual não cria automaticamente uma nova tabela no banco de dados. A consulta fica armazenada no Superset.

## 2. Criação e gerenciamento de Datasets

O Apache Superset permite criar e gerenciar Datasets por meio da seção **Data → Datasets**.

Nessa área, é possível visualizar os Datasets disponíveis e acessar suas configurações.

Entre as principais operações estão:

- Criar novos Datasets a partir de tabelas ou consultas SQL.
- Editar as configurações de um Dataset.
- Atualizar os metadados das colunas.
- Visualizar os campos disponíveis.
- Configurar métricas e propriedades utilizadas nas análises.

### 2.1. Metadados

Os metadados descrevem as características de um Dataset e ajudam o Superset a interpretar e disponibilizar seus campos.

Entre as informações estão:

- Nome do Dataset.
- Banco de dados de origem.
- Schema utilizado.
- Colunas disponíveis.
- Tipos de dados.
- Métricas configuradas.

A configuração adequada dos metadados facilita a utilização dos dados em gráficos, consultas e dashboards.

## 3. Colunas, dimensões e métricas

Para trabalhar com Datasets no Superset, é importante compreender a diferença entre colunas, dimensões e métricas.

### 3.1. Colunas

As colunas representam os campos disponíveis em um Dataset.

No Dataset `funcionarios`, por exemplo, temos:

- `id`
- `nome`
- `cargo`
- `setor`
- `salario`
- `id_setor`

Cada coluna possui características próprias, como nome e tipo de dado.

### 3.2. Dimensões

As dimensões são campos utilizados para organizar, categorizar e segmentar os dados durante uma análise.

Elas permitem agrupar informações de acordo com determinadas características.

Exemplos no Dataset `funcionarios`:

- `setor`
- `cargo`
- `nome`

Uma dimensão permite responder perguntas como:

- Quantos funcionários existem em cada setor?
- Quais cargos estão presentes na organização?
- Como os salários estão distribuídos entre os setores?

### 3.3. Métricas

As métricas representam valores calculados ou agregados utilizados para analisar os dados quantitativamente.

Entre as funções de agregação mais comuns estão:

| Função | Descrição |
|---|---|
| `COUNT()` | Conta registros. |
| `SUM()` | Calcula a soma dos valores. |
| `AVG()` | Calcula a média dos valores. |
| `MIN()` | Retorna o menor valor. |
| `MAX()` | Retorna o maior valor. |

Exemplos:

- `COUNT(*)`: quantidade de funcionários.
- `SUM(salario)`: soma dos salários.
- `AVG(salario)`: média salarial.
- `MAX(salario)`: maior salário.

**Diferença entre dimensão e métrica:**

- Dimensão: indica por qual categoria os dados serão analisados.
- Métrica: indica qual valor será calculado.

Por exemplo, para descobrir a média salarial de cada setor:

- Dimensão: `setor`.
- Métrica: `AVG(salario)`.

## 4. Métricas calculadas

O Apache Superset permite configurar métricas personalizadas diretamente nos Datasets.

Essas métricas utilizam expressões SQL para realizar cálculos e podem ser reutilizadas em diferentes análises.

Exemplos:

| Nome da métrica | Expressão SQL |
|---|---|
| `media_salarial` | `AVG(salario)` |
| `total_funcionarios` | `COUNT(*)` |
| `maior_salario` | `MAX(salario)` |

A utilização de métricas personalizadas facilita a padronização dos cálculos e evita a necessidade de recriar as mesmas expressões em diferentes gráficos.

### 4.1. Métricas calculadas e colunas calculadas

É importante diferenciar métricas calculadas de colunas calculadas.

**Métrica calculada**

Realiza uma agregação sobre um conjunto de registros.

Exemplo:

```sql
AVG(salario)
```

Calcula a média salarial dos registros considerados na análise.

**Coluna calculada**

Utiliza uma expressão para produzir um valor para cada registro, sem necessariamente realizar uma agregação.

Exemplo:

```sql
salario * 1.10
```

Calcula um valor correspondente ao salário acrescido de 10% para cada funcionário.

Portanto, a principal diferença está no nível do cálculo: métricas trabalham com agregações, enquanto colunas calculadas produzem valores por registro.

## 5. Organização e preparação dos dados

A preparação dos dados é uma etapa importante para garantir que as informações estejam organizadas e possam ser utilizadas corretamente nas análises.

Antes de construir gráficos e dashboards, é necessário verificar as características e a qualidade dos campos disponíveis.

### 5.1. Verificação dos tipos de dados

Cada coluna deve possuir um tipo de dado adequado à informação que representa.

Exemplos:

| Tipo | Utilização |
|---|---|
| `INTEGER` | Números inteiros, como identificadores. |
| `VARCHAR` | Textos, como nomes e cargos. |
| `DECIMAL` | Números decimais, como valores salariais. |
| `DATE` | Datas. |
| `BOOLEAN` | Valores verdadeiro ou falso. |

A configuração correta dos tipos de dados permite que o Superset interprete os campos adequadamente e disponibilize recursos compatíveis com cada tipo.

### 5.2. Identificação de valores nulos e inconsistências

Também é importante verificar a existência de valores nulos e inconsistências.

Alguns exemplos:

- Campos sem preenchimento.
- Informações duplicadas.
- Valores em formatos diferentes.
- Dados incompatíveis com o tipo esperado.

Esses problemas podem afetar os resultados das consultas e a interpretação das visualizações.

### 5.3. Boas práticas de preparação

Algumas práticas importantes incluem:

- Utilizar nomes claros e consistentes para tabelas e colunas.
- Verificar se os tipos de dados estão configurados corretamente.
- Identificar valores nulos e inconsistências.
- Manter os campos necessários para cada análise.
- Criar métricas reutilizáveis quando apropriado.
- Evitar repetir cálculos desnecessariamente.
- Organizar os Datasets para facilitar sua utilização em gráficos e dashboards.

## 6. Resumo da aula

Nesta aula, foram apresentados os principais conceitos relacionados aos Datasets e à preparação dos dados no Apache Superset.

Os principais pontos estudados foram:

- **Datasets:** fontes de dados utilizadas para construir análises e visualizações.
- **Physical Datasets:** baseados em tabelas ou views existentes.
- **Virtual Datasets:** baseados em consultas SQL armazenadas no Superset.
- **Gerenciamento:** criação, edição e configuração de Datasets.
- **Colunas:** campos disponíveis em uma fonte de dados.
- **Dimensões:** utilizadas para categorizar e organizar informações.
- **Métricas:** utilizadas para realizar cálculos e agregações.
- **Métricas personalizadas:** cálculos configurados para reutilização.
- **Colunas calculadas:** expressões que produzem valores por registro.
- **Preparação dos dados:** organização dos campos, verificação dos tipos e identificação de inconsistências.

A organização adequada dos Datasets facilita o desenvolvimento de análises, gráficos e dashboards, contribuindo para a qualidade e a padronização das informações no Apache Superset.