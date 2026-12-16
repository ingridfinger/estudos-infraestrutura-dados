# 📊₊˚⊹ Prática 11 - Projeto Prático Integrador

## 1. Objetivo

Desenvolver um dashboard interativo no Apache Superset para acompanhar indicadores de funcionários, permitindo analisar a quantidade de funcionários por setor, a distribuição por cargo e a média salarial.

O projeto reúne os conhecimentos desenvolvidos ao longo do módulo, utilizando dados armazenados no MySQL e visualizações construídas no Superset.

## 2. Banco de Dados

Foi utilizado o banco de dados `estudos_mysql`, criado anteriormente no MySQL, com as tabelas:

- `funcionarios`
- `setores`

Para ampliar a base de dados e tornar as análises mais representativas, foram adicionados novos registros fictícios, totalizando 20 funcionários.

### Distribuição dos funcionários

| Setor | Quantidade |
|---|---:|
| Inteligencia de Dados | 6 |
| Tecnologia | 5 |
| Recursos Humanos | 4 |
| Financeiro | 4 |
| Sem setor (`NULL`) | 1 |
| **Total** | **20** |

O registro de Beatriz Lima foi mantido sem setor associado, permitindo também visualizar como o Superset apresenta valores nulos.

## 3. Gráficos e Visualizações

Foram utilizados os gráficos desenvolvidos durante as aulas anteriores e criado um novo gráfico para complementar as análises.

### Quantidade de Funcionários por Setor

- Tipo: Bar Chart.
- Dataset: `funcionarios`.
- Dimensão: `setor`.
- Métrica: quantidade de funcionários.

Apresenta a quantidade de funcionários em cada setor.

### Distribuição de Funcionários por Cargo

- Tipo: Pie Chart.
- Dataset: `funcionarios`.
- Dimensão: `cargo`.
- Métrica: quantidade de funcionários.

Apresenta a distribuição dos funcionários de acordo com seus cargos.

### Média Salarial por Setor

- Tipo: Bar Chart.
- Dataset: `funcionarios`.
- Dimensão: `setor`.
- Métrica: média (`Average`) da coluna `salario`.

Apresenta a média salarial dos funcionários de cada setor.

### Total de Funcionários

- Tipo: Big Number.
- Métrica: quantidade total de funcionários.

Apresenta o total de funcionários cadastrados na base de dados.

### Visão Geral dos Funcionários

- Tipo: Table.
- Dataset: `funcionarios`.
- Colunas: `id`, `nome`, `cargo`, `setor` e `salario`.

Apresenta os registros individuais dos funcionários.

## 4. Dashboard

Foi utilizado o dashboard `Indicadores de Funcionários`, criado anteriormente durante a Aula 07.

Os gráficos foram organizados lado a lado, na seguinte ordem:

1. Quantidade de Funcionários por Setor.
2. Distribuição de Funcionários por Cargo.
3. Média Salarial por Setor.

O indicador de total de funcionários foi mantido na parte superior, enquanto a tabela com os dados detalhados ficou na parte inferior.

### Visualização do dashboard

![Dashboard Indicadores de Funcionários](../imagens/dashboard-indicadores-funcionarios.jpg)

## 5. Filtro Interativo

Foi reutilizado o filtro global `Setor`, desenvolvido durante a Aula 08.

Foram testadas as seguintes seleções:

- Tecnologia: 5 funcionários.
- Financeiro: 4 funcionários.
- Recursos Humanos: 4 funcionários.
- Inteligencia de Dados: 6 funcionários.
- `NULL`: 1 funcionário.

Também foi testada a seleção de mais de um setor e a limpeza do filtro, retornando todos os funcionários ao dashboard.

Todas as opções funcionaram corretamente.

## 6. Validação do Projeto

Após a ampliação da base de dados, foram realizadas consultas no MySQL e no SQL Lab para verificar os registros e confirmar a atualização das visualizações.

Também foram conferidos os gráficos, o indicador de total de funcionários, a tabela e o funcionamento do filtro global.

O dashboard apresentou os 20 funcionários cadastrados e os indicadores foram atualizados corretamente.

## 7. Considerações Finais

Nesta prática, foi desenvolvido um dashboard interativo para análise de indicadores de funcionários utilizando MySQL 8.4, Apache Superset 6.1.0 e Docker.

O projeto permitiu aplicar os conhecimentos adquiridos ao longo do módulo, envolvendo conexão com bancos de dados, datasets, consultas SQL, gráficos, dashboards e filtros interativos.

Com a conclusão do projeto, foi possível reunir esses recursos em um painel de visualização para análise e acompanhamento dos dados.