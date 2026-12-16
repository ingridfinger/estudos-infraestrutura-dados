# 📊₊˚⊹ Prática 06 - Gráficos e Visualizações

## 1. Objetivo

Esta prática teve como objetivo aplicar os conhecimentos sobre gráficos e visualizações no Apache Superset, utilizando o dataset `funcionarios` para criar diferentes representações dos dados.

Foram desenvolvidos quatro gráficos, explorando diferentes tipos de visualização, métricas, dimensões e opções de personalização.

## 2. Ambiente utilizado

- **Ferramenta:** Apache Superset
- **Versão:** 6.1.0
- **Banco de dados:** MySQL
- **Banco utilizado:** `estudos_mysql`
- **Dataset:** `funcionarios`

O dataset contém informações sobre os funcionários, incluindo identificador, nome, cargo, setor e salário.

## 3. Criação dos gráficos

### 3.1. Quantidade de Funcionários por Setor

**Tipo de gráfico:** Bar Chart

**Objetivo:** visualizar a quantidade de funcionários agrupada por setor.

**Configurações utilizadas:**

- Dataset: `funcionarios`
- Eixo X (X Axis): `setor`
- Métrica (Metrics): `Total de Funcionários`
- Orientação das barras: Vertical
- Título do eixo X: `Setor`
- Título do eixo Y: `Quantidade de Funcionários`
- Exibição dos valores: ativada

**Resultado:**

| Setor | Quantidade de funcionários |
|---|---:|
| Inteligencia de Dados | 2 |
| Sem setor associado | 1 |

O gráfico permite comparar a quantidade de funcionários entre os setores, identificando também os registros sem setor associado.

**Nome salvo:** `Quantidade de Funcionários por Setor`

### 3.2. Distribuição de Funcionários por Cargo

**Tipo de gráfico:** Pie Chart

**Objetivo:** representar a distribuição dos funcionários de acordo com seus cargos.

**Configurações utilizadas:**

- Dataset: `funcionarios`
- Dimensão: `cargo`
- Métrica: `Total de Funcionários`
- Tipo de rótulo: Percentage
- Exibição dos rótulos: ativada
- Posicionamento dos rótulos: externo
- Linhas dos rótulos: ativadas
- Legenda: ativada
- Formato Donut: desativado

**Resultado:**

| Cargo | Quantidade | Percentual |
|---|---:|---:|
| Estagiaria | 2 | 66,7% |
| Analista de Dados | 1 | 33,3% |

A visualização permite identificar a proporção de funcionários em cada cargo.

**Nome salvo:** `Distribuição de Funcionários por Cargo`

### 3.3. Total de Funcionários

**Tipo de gráfico:** Big Number

**Objetivo:** apresentar um indicador numérico com a quantidade total de funcionários cadastrados.

**Configurações utilizadas:**

- Dataset: `funcionarios`
- Métrica: `Total de Funcionários`
- Formato numérico: Adaptive
- Subtítulo: `Total de Funcionários`

**Resultado:**

O indicador apresentou o valor **3**, correspondente ao total de registros de funcionários.

Esse tipo de visualização é útil para destacar indicadores importantes de maneira simples e direta.

**Nome salvo:** `Total de Funcionários`

### 3.4. Visão Geral dos Funcionários

**Tipo de gráfico:** Table

**Objetivo:** apresentar os registros dos funcionários em formato tabular, permitindo consultar suas principais informações.

**Configurações utilizadas:**

- Dataset: `funcionarios`
- Tipo de consulta: Raw records
- Colunas selecionadas:
  - `id`
  - `nome`
  - `cargo`
  - `setor`
  - `salario`

**Personalização:**

- Page length: 10
- Search box: ativado
- Allow columns to be rearranged: ativado
- Render columns in HTML format: desativado
- Show cell bars: desativado

As demais opções de formatação visual não foram utilizadas.

**Resultado:**

| ID | Nome | Cargo | Setor | Salário |
|---:|---|---|---|---:|
| 1 | Ana Souza | Analista de Dados | Inteligencia de Dados | 4800 |
| 3 | Mariana Costa | Estagiaria | Inteligencia de Dados | 2200 |
| 4 | Beatriz Lima | Estagiaria | N/A | 2000 |

O valor `N/A` indica que a funcionária Beatriz Lima não possui um setor associado.

A tabela permite consultar os dados individualmente e utilizar a pesquisa para localizar registros.

**Nome salvo:** `Visão Geral dos Funcionários`

## 4. Resultado da prática

Ao final da atividade, foram criadas e salvas quatro visualizações no Apache Superset:

| Visualização | Tipo |
|---|---|
| Quantidade de Funcionários por Setor | Bar Chart |
| Distribuição de Funcionários por Cargo | Pie Chart |
| Total de Funcionários | Big Number |
| Visão Geral dos Funcionários | Table |

A prática permitiu explorar diferentes tipos de gráficos, selecionar dimensões e métricas, configurar eixos, personalizar rótulos e legendas e apresentar os dados de maneiras distintas.

Também foi possível observar como cada visualização atende a uma finalidade analítica diferente: comparação entre categorias, distribuição proporcional, destaque de indicadores e consulta detalhada de registros.

## 5. Considerações finais

A atividade demonstrou como o Apache Superset permite transformar dados armazenados em um banco de dados em visualizações úteis para análise e acompanhamento de informações.

A escolha adequada do tipo de gráfico e a configuração de suas dimensões, métricas e opções visuais são importantes para garantir que os dados sejam apresentados de maneira clara e compreensível.