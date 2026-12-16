# 📊₊˚⊹ Prática 05 - Datasets e preparação dos dados

## 1. Objetivo

Explorar e configurar Datasets no Apache Superset, compreender a utilização de dimensões e métricas, criar métricas personalizadas e colunas calculadas, aplicar filtros e organizar as informações dos Datasets.

A prática foi realizada utilizando o Apache Superset 6.1.0, conectado ao banco de dados MySQL `estudos_mysql`.

## 2. Exploração dos Datasets

Acessando **Data → Datasets**, foram explorados os Datasets disponíveis:

- `funcionarios`: Dataset baseado na tabela física `funcionarios` do MySQL.
- `setores`: Dataset baseado na tabela física `setores` do MySQL.
- `media_salarial_por_setor`: Dataset virtual criado anteriormente a partir de uma consulta SQL.

### 2.1 Dataset funcionarios

Foram identificadas as seguintes colunas:

| Coluna | Tipo identificado |
|---|---|
| `id` | Numeric |
| `nome` | String |
| `cargo` | String |
| `setor` | String |
| `salario` | Numeric |
| `id_setor` | Numeric |

Também foi identificada a métrica padrão `COUNT(*)`.

### 2.2 Dataset setores

Foram identificadas as colunas:

| Coluna | Tipo identificado |
|---|---|
| `id` | Numeric |
| `nome_setor` | String |

As colunas dos dois Datasets estavam habilitadas como dimensões (*Is dimension*) e filtros (*Is filterable*).

## 3. Criação de métricas personalizadas

No Dataset `funcionarios`, foram criadas duas métricas personalizadas.

### 3.1 Métrica de média salarial

| Campo | Configuração |
|---|---|
| Metric Key | `media_salarial` |
| Label | Média Salarial |
| SQL Expression | `AVG(salario)` |

Essa métrica calcula a média salarial dos registros considerados na consulta.

### 3.2 Métrica de total de funcionários

| Campo | Configuração |
|---|---|
| Metric Key | `total_funcionarios` |
| Label | Total de Funcionários |
| SQL Expression | `COUNT(*)` |

Essa métrica contabiliza a quantidade de registros de funcionários.

### 3.3 Teste das métricas

No Explore do Dataset `funcionarios`, foi utilizado o modo **Aggregate**.

Primeiramente, foram testadas as métricas individualmente e, em seguida, em conjunto.

Resultado geral:

| Métrica | Resultado |
|---|---:|
| Total de Funcionários | 3 |
| Média Salarial | R$ 3.000,00 |

Depois, a dimensão `setor` foi adicionada à análise.

Resultado por setor:

| Setor | Total de Funcionários | Média Salarial |
|---|---:|---:|
| Inteligencia de Dados | 2 | R$ 3.500,00 |
| N/A | 1 | R$ 2.000,00 |

Os resultados demonstraram que as métricas personalizadas funcionam corretamente tanto individualmente quanto agrupadas por dimensão.

## 4. Criação de coluna calculada

Ainda nas configurações do Dataset `funcionarios`, foi utilizada a seção **Calculated columns** para criar uma coluna calculada.

Configuração:

| Campo | Valor |
|---|---|
| SQL Expression | `salario * 1.10` |
| Label | Salário com Reajuste |
| Data Type | NUMERIC |

A expressão simula um reajuste salarial de 10%, calculando um novo valor para cada funcionário.

Os demais campos opcionais foram mantidos vazios.

### 4.1 Teste da coluna calculada

No Explore, foi utilizado o modo **Raw records**, selecionando a coluna calculada.

Resultados:

| Salário original | Salário com reajuste |
|---:|---:|
| R$ 4.800,00 | R$ 5.280,00 |
| R$ 2.200,00 | R$ 2.420,00 |
| R$ 2.000,00 | R$ 2.200,00 |

Os valores demonstraram que a expressão foi aplicada corretamente.

A coluna calculada não modificou os salários armazenados no MySQL. O cálculo foi realizado pelo Superset durante a consulta.

## 5. Aplicação de filtros

No Explore do Dataset `funcionarios`, foi utilizado o modo **Raw records** para testar filtros sobre os registros individuais.

### 5.1 Filtro por setor

Configuração:

| Campo | Valor |
|---|---|
| Column | `setor` |
| Operator | `=` |
| Filter value | `Inteligencia de Dados` |

Resultado:

| Nome | Setor |
|---|---|
| Ana Souza | Inteligencia de Dados |
| Mariana Costa | Inteligencia de Dados |

O filtro retornou somente os funcionários associados ao setor selecionado.

### 5.2 Filtro por salário

Foi adicionado um segundo filtro, mantendo o filtro de setor.

Configuração adicional:

| Campo | Valor |
|---|---|
| Column | `salario` |
| Operator | `>` |
| Filter value | `3000` |

Resultado:

| Nome | Setor |
|---|---|
| Ana Souza | Inteligencia de Dados |

Apenas Ana Souza atendeu simultaneamente às duas condições: pertencer ao setor selecionado e possuir salário superior a R$ 3.000,00.

### 5.3 Remoção dos filtros

Após os testes, os dois filtros foram removidos e a consulta foi atualizada.

Com isso, os três funcionários voltaram a aparecer, confirmando que os filtros podem ser adicionados, combinados e removidos sem modificar os dados originais.

## 6. Organização dos Datasets

Foram exploradas as configurações gerais dos Datasets, acessando **Settings → Basic**.

### 6.1 Descrição do Dataset setores

Foi preenchido o campo Description com:

> Tabela de setores da organização, utilizada para identificar e agrupar os funcionários por área.

### 6.2 Descrição do Dataset funcionarios

Foi preenchido o campo Description com:

> Cadastro de funcionários, com informações sobre identificação, cargo, setor e salário. Utilizado para análises e indicadores relacionados à equipe.

As descrições foram salvas com sucesso.

As demais configurações foram mantidas sem alterações.

## 7. Gráficos salvos

Durante a prática, foram salvos gráficos para registrar as análises realizadas:

- **Análise de Funcionários por Setor — Métricas:** apresenta a quantidade de funcionários e a média salarial agrupadas por setor.
- **Simulação de Reajuste Salarial — 10%:** apresenta os salários calculados com o reajuste de 10%.
- **Funcionários — Visão Geral:** apresenta os registros gerais dos funcionários, sem filtros aplicados.

## 8. Observações e problemas encontrados

Durante a exploração do Superset, foi apresentada a mensagem:

`Data error — Empty query?`

O erro aparecia ao abrir o Explore sem uma consulta configurada. Após selecionar o modo de consulta e configurar as colunas ou métricas, foi possível executar as consultas normalmente.

Também foi identificada uma interrupção na conexão com o MySQL porque o container `mysql-aula04` estava parado. O container foi iniciado novamente e a conexão voltou a funcionar.

Nenhum dado original do banco de dados foi alterado durante a prática.

## 9. Aprendizados

Nesta prática, foram desenvolvidas habilidades relacionadas a:

- Exploração e gerenciamento de Datasets.
- Identificação de dimensões e métricas.
- Criação de métricas personalizadas utilizando funções SQL.
- Agrupamento de resultados por dimensões.
- Criação de colunas calculadas.
- Utilização de expressões SQL em cálculos por registro.
- Aplicação e combinação de filtros.
- Organização e descrição de Datasets.
- Criação de visualizações a partir de Datasets preparados.