# 📊₊˚⊹ Aula 06 - Gráficos e visualizações

## 1. Introdução às visualizações de dados

As visualizações de dados são representações gráficas de informações que facilitam a compreensão, a interpretação e a identificação de padrões nos dados.

No Apache Superset, elas permitem transformar dados armazenados em bancos de dados e organizados em Datasets em gráficos e indicadores que auxiliam na análise e na tomada de decisões.

### 1.1 Importância das visualizações

As visualizações facilitam:

- A identificação de padrões e tendências.
- A comparação entre diferentes categorias.
- A identificação de possíveis anomalias.
- A interpretação de grandes volumes de dados.
- A comunicação dos resultados de uma análise.

### 1.2 Relação entre Datasets e visualizações

Para criar um gráfico no Superset, utilizamos um Dataset como fonte de dados.

O processo envolve:

1. Selecionar um Dataset.
2. Escolher o tipo de visualização.
3. Configurar as dimensões e métricas.
4. Executar a consulta e visualizar os resultados.
5. Salvar o gráfico, quando desejado.

**Exemplo:** utilizando o Dataset `funcionarios`, podemos selecionar a coluna `setor` como dimensão e a métrica `AVG(salario)` para representar a média salarial por setor em um gráfico de barras.

## 2. Tipos de gráficos disponíveis no Apache Superset

O Apache Superset disponibiliza diferentes tipos de visualizações, cada uma adequada a determinados objetivos de análise.

A disponibilidade e as opções podem variar conforme a versão instalada e os plugins disponíveis.

### 2.1 Principais tipos de gráficos

| Tipo de gráfico | Finalidade |
|---|---|
| Table | Apresentar dados em formato de tabela. |
| Pivot Table | Organizar dados em linhas e colunas, permitindo agrupamentos e agregações. |
| Bar Chart | Comparar valores entre categorias. |
| Line Chart | Representar tendências e variações, especialmente ao longo do tempo. |
| Pie Chart | Demonstrar proporções entre categorias. |
| Area Chart | Representar tendências e a evolução de valores, destacando áreas. |
| Scatter Plot | Analisar a relação entre duas variáveis numéricas. |
| Big Number | Destacar um indicador numérico. |
| Big Number with Trendline | Apresentar um indicador numérico acompanhado de uma tendência. |

### 2.2 Outros tipos de visualizações

O Superset também pode oferecer visualizações como:

- **Box Plot:** apresenta a distribuição dos dados e ajuda a identificar possíveis valores discrepantes.
- **Heatmap:** utiliza cores para representar a intensidade de valores em uma matriz.
- **Treemap:** representa categorias por meio de retângulos proporcionais aos valores.
- **Histogram:** apresenta a distribuição de frequência de valores numéricos.
- **Funnel Chart:** representa etapas de um processo e a redução de valores entre elas.

### 2.3 Escolha do gráfico adequado

A escolha deve considerar o objetivo da análise e as características dos dados.

Exemplos:

- Comparar salários entre setores: Bar Chart.
- Apresentar a proporção de funcionários por cargo: Pie Chart.
- Destacar a quantidade total de funcionários: Big Number.
- Consultar registros detalhados: Table.
- Analisar evolução mensal de indicadores: Line Chart.

Nem todos os tipos de gráficos são adequados para qualquer Dataset. Por exemplo, gráficos temporais precisam de informações de data ou período para representar uma evolução ao longo do tempo.

## 3. Configuração de gráficos

A criação de gráficos no Superset acontece principalmente por meio da interface Explore, na qual selecionamos o Dataset e configuramos a visualização.

### 3.1 Seleção do Dataset

O primeiro passo é escolher a fonte de dados que será utilizada.

O Dataset define quais colunas e métricas estarão disponíveis para a construção do gráfico.

### 3.2 Escolha do tipo de visualização

Depois de selecionar o Dataset, escolhemos o tipo de gráfico que melhor representa as informações que desejamos analisar.

### 3.3 Configuração de dimensões e métricas

A configuração depende do tipo de gráfico escolhido.

- **Dimensões:** representam categorias utilizadas para organizar ou agrupar os dados.
- **Métricas:** representam valores calculados, agregados ou indicadores numéricos.

Por exemplo, para analisar a média salarial por setor:

- Dimensão: `setor`.
- Métrica: `AVG(salario)`.
- Visualização: Bar Chart.

### 3.4 Agrupamentos e ordenação

O Superset permite agrupar os resultados por dimensões e ordenar os valores apresentados.

Essas configurações ajudam a organizar a visualização e facilitam a comparação entre categorias.

### 3.5 Eixos e configurações adicionais

Dependendo do tipo de gráfico, podem existir configurações para:

- Definir os campos dos eixos X e Y.
- Escolher dimensões e métricas.
- Configurar ordenação.
- Ajustar limites e escalas.
- Definir opções específicas da visualização.

As opções disponíveis dependem do tipo de gráfico selecionado.

## 4. Personalização das visualizações

Além de configurar os dados, o Superset permite personalizar a apresentação dos gráficos.

A personalização ajuda a tornar as visualizações mais claras, organizadas e adequadas ao objetivo da análise.

### 4.1 Títulos e descrições

Os títulos devem representar claramente o conteúdo do gráfico.

Uma descrição pode complementar o título, explicando a finalidade da visualização ou o indicador apresentado.

Exemplo:

- Título: `Média salarial por setor`.
- Descrição: `Comparação da média salarial dos funcionários agrupados por setor.`

### 4.2 Cores e estilos

As cores podem ser utilizadas para diferenciar categorias e destacar informações importantes.

É recomendável manter uma combinação visual consistente e evitar o uso excessivo de cores que dificultem a interpretação.

### 4.3 Rótulos e legendas

Rótulos e legendas ajudam a identificar os valores e as categorias representadas.

Dependendo do gráfico, podem ser configurados:

- Rótulos de dados.
- Legendas.
- Nomes das categorias.
- Informações apresentadas nos eixos.

### 4.4 Formatação numérica

A formatação dos valores melhora a leitura dos indicadores.

Por exemplo, valores salariais podem ser apresentados em formato monetário, enquanto quantidades podem ser exibidas como números inteiros.

### 4.5 Boas práticas de personalização

- Utilizar títulos objetivos.
- Evitar excesso de informações.
- Escolher cores que facilitem a leitura.
- Manter legendas compreensíveis.
- Utilizar formatos numéricos adequados.
- Priorizar a clareza da informação.

## 5. Interpretação dos gráficos

Criar uma visualização não é suficiente: também é necessário interpretar corretamente as informações apresentadas.

A interpretação permite identificar padrões, comparar resultados e obter informações úteis para apoiar decisões.

### 5.1 Comparação entre categorias

Gráficos de barras permitem comparar valores entre diferentes categorias.

**Exemplo:** ao analisar a média salarial por setor, podemos identificar diferenças entre os grupos apresentados.

### 5.2 Identificação de tendências

Gráficos de linhas e áreas podem demonstrar tendências e variações ao longo do tempo.

Para isso, é necessário possuir dados temporais adequados, como datas, meses ou anos.

### 5.3 Análise de proporções

Gráficos de pizza permitem observar a participação de cada categoria em relação ao total.

São úteis quando o objetivo é compreender a distribuição de um conjunto de dados.

### 5.4 Identificação de padrões e possíveis anomalias

As visualizações podem ajudar a identificar:

- Valores muito diferentes dos demais.
- Concentração de registros em determinadas categorias.
- Variações inesperadas.
- Distribuições desequilibradas.
- Possíveis valores discrepantes (*outliers*).

Esses casos devem ser investigados antes de qualquer conclusão.

### 5.5 Cuidados na interpretação

É importante considerar:

- A origem e a qualidade dos dados.
- O período analisado.
- A quantidade de registros.
- A escala utilizada nos gráficos.
- A possibilidade de informações ausentes.
- O contexto da análise.

Uma correlação entre variáveis não significa necessariamente que uma delas seja a causa da outra.

## 6. Salvamento e gerenciamento de gráficos

Depois de configurar e personalizar uma visualização, podemos salvá-la no Apache Superset para utilizá-la novamente.

### 6.1 Salvando gráficos

No Superset, depois de configurar o gráfico no Explore, podemos utilizar a opção **Save** para salvá-lo.

Durante o salvamento, normalmente podemos:

- Definir um nome para o gráfico.
- Adicionar uma descrição, quando disponível.
- Escolher um dashboard existente para adicioná-lo ou deixá-lo salvo sem dashboard.
- Salvar as alterações de um gráfico já existente ou criar uma nova visualização, dependendo da opção escolhida.

**Exemplo:** podemos salvar um gráfico com o nome `Média salarial por setor`, utilizando o Dataset `funcionarios` e a métrica `Média Salarial`.

### 6.2 Gráficos e dashboards

Um gráfico salvo pode ser utilizado individualmente ou adicionado a um dashboard.

A diferença é:

- **Gráfico:** representa uma visualização específica dos dados.
- **Dashboard:** reúne diferentes gráficos e visualizações em uma única tela, permitindo acompanhar vários indicadores em conjunto.

Por exemplo, um dashboard de funcionários poderia reunir:

- Total de funcionários.
- Média salarial por setor.
- Distribuição de funcionários por cargo.
- Tabela com os dados dos funcionários.

### 6.3 Gerenciamento de gráficos

O Superset permite acessar e gerenciar as visualizações salvas.

Entre as possibilidades estão:

- Consultar os gráficos existentes.
- Abrir um gráfico para visualizar seus resultados.
- Editar configurações e personalizações.
- Salvar alterações.
- Excluir gráficos que não são mais necessários, conforme as permissões do usuário.

É importante manter nomes e descrições claros para facilitar a identificação das visualizações.

### 6.4 Boas práticas

- Utilizar nomes objetivos e descritivos.
- Adicionar descrições quando necessário.
- Evitar criar gráficos duplicados sem necessidade.
- Conferir os resultados antes de salvar.
- Organizar visualizações relacionadas em dashboards.
- Revisar gráficos quando os dados ou objetivos da análise mudarem.

**Exemplo prático:** em vez de salvar um gráfico com o nome `Gráfico 1`, utilizar `Quantidade de funcionários por setor`. Assim, fica mais fácil entender sua finalidade posteriormente.