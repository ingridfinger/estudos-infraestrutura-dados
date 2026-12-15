# 📊₊˚⊹ Aula 08 — Filtros e Interatividade

## 1. Filtros no Apache Superset

### 1.1. O que são filtros?

Os **filtros** são recursos utilizados para limitar os dados apresentados em gráficos e dashboards, de acordo com critérios definidos pelo usuário.

Eles permitem visualizar somente as informações relevantes para determinada análise, sem modificar os dados originais armazenados no banco de dados.

Por exemplo, em um dashboard de funcionários, podemos utilizar filtros para:
- Visualizar funcionários de um setor específico.
- Selecionar determinado cargo.
- Analisar informações de um período específico, quando houver dados temporais disponíveis.

### 1.2. Como funcionam os filtros?

Os filtros aplicam condições aos dados utilizados pelas visualizações.

Quando um usuário seleciona determinado valor, o Superset atualiza as visualizações afetadas para apresentar somente os registros correspondentes ao critério selecionado.

Exemplo:

| Nome | Cargo | Setor |
|---|---|---|
| Ana Souza | Analista de Dados | Inteligencia de Dados |
| Mariana Costa | Estagiaria | Inteligencia de Dados |
| Beatriz Lima | Estagiaria | Sem setor |

Ao selecionar o setor `Inteligencia de Dados`, o resultado passa a apresentar somente Ana e Mariana.

### 1.3. Finalidade dos filtros

Os filtros são úteis para:

- **Refinar análises:** visualizar somente os registros desejados.
- **Comparar informações:** analisar diferentes categorias.
- **Explorar dados:** investigar informações específicas.
- **Personalizar visualizações:** permitir que cada usuário selecione o que deseja visualizar.

## 2. Filtros por período

### 2.1. O que são filtros temporais?

Os filtros por período permitem selecionar intervalos de datas para analisar dados relacionados a determinado momento.

São especialmente úteis em dashboards que apresentam informações históricas, indicadores de desempenho e evolução ao longo do tempo.

Exemplos:
- Últimos 7 dias.
- Últimos 30 dias.
- Mês atual.
- Ano atual.
- Intervalo personalizado.

### 2.2. Seleção de intervalos de datas

O usuário pode selecionar uma data inicial e uma data final para limitar os registros considerados na análise.

Por exemplo, em um dashboard de atendimentos, seria possível visualizar somente os registros realizados durante determinado mês.

### 2.3. Análise em diferentes períodos

A utilização de filtros temporais permite comparar resultados e identificar tendências.

Por exemplo:
- Comparar o desempenho de dois meses.
- Acompanhar o crescimento de indicadores.
- Identificar períodos com maior volume de registros.

**Importante:** para utilizar filtros temporais, o dataset precisa possuir uma coluna de data ou horário adequada. O dataset `funcionarios` utilizado nas práticas anteriores não possui essa informação.

## 3. Filtros por categorias

### 3.1. O que são filtros categóricos?

São filtros utilizados para selecionar valores específicos de colunas que representam categorias.

Exemplos:
- Setor.
- Cargo.
- Cidade.
- Tipo de atendimento.
- Status de um registro.

### 3.2. Filtragem por categorias

Um filtro categórico permite selecionar um ou mais valores disponíveis em determinada coluna.

No dataset `funcionarios`, podemos utilizar:
- `setor`: selecionar Inteligencia de Dados ou registros sem setor.
- `cargo`: selecionar Analista de Dados ou Estagiaria.

Isso permite explorar os dados de acordo com diferentes características dos funcionários.

### 3.3. Seleção de valores específicos

Dependendo da configuração, os filtros podem permitir:
- Selecionar um único valor.
- Selecionar vários valores.
- Pesquisar opções disponíveis.
- Limpar a seleção e retornar à visualização original.

## 4. Interação entre gráficos

### 4.1. Como as visualizações podem interagir?

Em um dashboard interativo, os gráficos podem responder às seleções realizadas pelo usuário em outros componentes.

Isso permite explorar diferentes perspectivas dos mesmos dados.

Por exemplo, ao selecionar determinado setor, outras visualizações configuradas para receber esse filtro podem atualizar seus resultados.

### 4.2. Aplicação de filtros entre gráficos

O Superset permite configurar como os filtros afetam as visualizações de um dashboard.

É importante compreender que nem todo filtro afeta automaticamente todos os gráficos: seu escopo e as configurações das visualizações determinam quais componentes serão filtrados.

## 5. Dashboards dinâmicos

### 5.1. O que são dashboards dinâmicos?

São dashboards que permitem ao usuário interagir com as informações apresentadas, modificando os critérios de análise e atualizando as visualizações.

Em vez de apresentar somente resultados fixos, permitem explorar os dados de diferentes maneiras.

### 5.2. Atualização das visualizações

Quando um filtro é aplicado, as visualizações dentro de seu escopo podem atualizar seus resultados conforme os critérios selecionados.

Isso facilita a análise sem exigir a criação de um novo dashboard para cada situação.

### 5.3. Benefícios dos dashboards interativos

- Maior flexibilidade na análise.
- Exploração de diferentes categorias.
- Facilidade para encontrar informações específicas.
- Redução da necessidade de criar visualizações duplicadas.
- Melhor experiência para os usuários.

## 6. Resumo da aula

| Conceito | Descrição |
|---|---|
| Filtros | Limitam os dados apresentados conforme critérios selecionados. |
| Filtros temporais | Permitem selecionar intervalos de datas. |
| Filtros categóricos | Permitem selecionar valores de categorias. |
| Interação entre gráficos | Permite que visualizações respondam a filtros compartilhados. |
| Dashboard dinâmico | Painel que permite explorar dados por meio de interações. |