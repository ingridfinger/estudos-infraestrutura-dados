# 📊₊˚⊹ Aula 07 — Dashboards

## 1. Objetivo

Esta prática teve como objetivo aplicar os conhecimentos sobre dashboards no Apache Superset, criando um painel visual para reunir diferentes gráficos e indicadores relacionados aos funcionários.

Foram utilizadas as quatro visualizações desenvolvidas na Prática 06, permitindo integrar informações em uma única interface.

## 2. Ambiente utilizado

- **Ferramenta:** Apache Superset
- **Versão:** 6.1.0
- **Banco de dados:** MySQL
- **Banco utilizado:** `estudos_mysql`
- **Dataset principal:** `funcionarios`

## 3. Criação do Dashboard

Foi criado um novo dashboard no Apache Superset com o título:

**Indicadores de Funcionários**

O painel foi desenvolvido com o objetivo de reunir informações sobre a quantidade e a distribuição dos funcionários, além de permitir a consulta dos registros individuais.

## 4. Adição das visualizações

Foram adicionados ao dashboard os quatro gráficos criados anteriormente:

| Visualização | Tipo |
|---|---|
| Quantidade de Funcionários por Setor | Bar Chart |
| Distribuição de Funcionários por Cargo | Pie Chart |
| Total de Funcionários | Big Number |
| Visão Geral dos Funcionários | Table |

As visualizações foram reutilizadas diretamente do ambiente do Superset, sem necessidade de recriá-las.

## 5. Organização do Layout

Após adicionar os gráficos, foi realizada a organização dos componentes dentro do dashboard.

A disposição utilizada foi:

1. **Parte superior:** indicador de Total de Funcionários.
2. **Parte central:** gráfico de Quantidade de Funcionários por Setor e gráfico de Distribuição de Funcionários por Cargo, posicionados lado a lado.
3. **Parte inferior:** tabela Visão Geral dos Funcionários.

Essa organização prioriza a apresentação do indicador principal, seguida pelas visualizações comparativas e pelos dados detalhados.

## 6. Resultado da Prática

Ao final da atividade, foi criado o dashboard **Indicadores de Funcionários**, reunindo as quatro visualizações em um único painel.

O dashboard permite:

- Consultar o total de funcionários cadastrados.
- Comparar a quantidade de funcionários por setor.
- Visualizar a distribuição dos funcionários por cargo.
- Consultar os dados individuais dos funcionários.

A integração das visualizações facilita o acompanhamento das informações e oferece uma visão mais ampla dos dados disponíveis.

## 7. Considerações finais

A prática demonstrou como o Apache Superset permite reunir gráficos e indicadores em dashboards, facilitando a organização, a visualização e a análise de informações.

Também foi possível compreender a importância da escolha das visualizações e da organização do layout para construir painéis claros e úteis para o acompanhamento de dados.