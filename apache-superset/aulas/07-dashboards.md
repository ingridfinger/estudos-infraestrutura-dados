# 📊₊˚⊹ Aula 07 - Dashboards

## 1. Introdução aos Dashboards

### 1.1. O que são Dashboards?

Um **dashboard** é um painel visual que reúne diferentes gráficos, indicadores e informações em uma única interface.

Seu objetivo é facilitar o acompanhamento e a análise de dados, permitindo que o usuário visualize informações importantes sem precisar consultar cada gráfico individualmente.

No Apache Superset, os dashboards podem reunir visualizações criadas a partir de diferentes datasets e consultas.

Exemplo: um dashboard de funcionários pode apresentar:
- Quantidade de funcionários por setor.
- Distribuição de funcionários por cargo.
- Total de funcionários cadastrados.
- Tabela com os dados individuais dos funcionários.

### 1.2. Gráficos individuais x Dashboards

É importante compreender a diferença entre gráficos individuais e dashboards:

| Gráfico individual | Dashboard |
|---|---|
| Apresenta uma visualização específica. | Reúne várias visualizações. |
| Analisa uma informação ou perspectiva. | Oferece uma visão mais ampla. |
| Pode ser salvo individualmente. | Organiza gráficos e indicadores em um painel. |

Um gráfico pode existir independentemente de um dashboard, mas um dashboard utiliza visualizações para apresentar informações de maneira integrada.

### 1.3. Finalidade dos Dashboards

Os dashboards são utilizados para:

- **Monitoramento:** acompanhar indicadores e informações importantes.
- **Análise:** identificar padrões, tendências e possíveis problemas.
- **Comparação:** observar diferenças entre categorias ou períodos.
- **Tomada de decisão:** apoiar decisões com base nos dados apresentados.
- **Comunicação:** compartilhar informações de maneira visual e organizada.

## 2. Criação de Dashboards

### 2.1. Interface de gerenciamento

O Apache Superset possui uma área dedicada ao gerenciamento de dashboards.

Nela, é possível visualizar os painéis existentes, acessar suas configurações e criar novos dashboards.

### 2.2. Criação de um novo Dashboard

Um dashboard pode ser criado pela interface do Superset, recebendo um título e reunindo visualizações existentes.

O processo envolve:

1. Acessar a área de Dashboards.
2. Criar um novo dashboard.
3. Definir seu título.
4. Adicionar gráficos existentes.
5. Organizar as visualizações.
6. Salvar as alterações.

### 2.3. Adição de gráficos existentes

Uma das principais funcionalidades é a possibilidade de adicionar gráficos já criados no Superset.

Isso evita a necessidade de recriar visualizações e permite reutilizar análises em diferentes dashboards.

Por exemplo, podemos utilizar os quatro gráficos criados na Aula 06 em um dashboard de funcionários.

## 3. Organização e Layout

### 3.1. Posicionamento e redimensionamento

Os gráficos podem ser organizados dentro do dashboard conforme a necessidade da análise.

É possível ajustar:
- Posição dos componentes.
- Largura e altura das visualizações.
- Distribuição dos gráficos na página.
- Espaçamento entre os elementos.

### 3.2. Organização dos componentes

A organização deve facilitar a leitura e permitir que o usuário compreenda rapidamente as informações.

Uma estrutura comum é:

1. Indicadores principais na parte superior.
2. Gráficos comparativos na região central.
3. Tabelas e informações detalhadas na parte inferior.

### 3.3. Boas práticas de layout

Um bom dashboard deve:
- Apresentar as informações mais importantes primeiro.
- Agrupar gráficos relacionados.
- Evitar excesso de elementos.
- Manter uma organização visual consistente.
- Facilitar a identificação dos indicadores.

## 4. Configurações e Personalização

### 4.1. Título e descrição

O título deve identificar claramente o objetivo do dashboard.

A descrição pode explicar quais informações são apresentadas e qual é a finalidade do painel.

Exemplo:

- **Título:** Indicadores de Funcionários.
- **Descrição:** Painel de acompanhamento da quantidade e distribuição de funcionários por setor e cargo.

### 4.2. Aparência e apresentação

A apresentação visual influencia diretamente a compreensão dos dados.

É importante considerar:
- Clareza dos títulos.
- Consistência entre as visualizações.
- Organização dos gráficos.
- Legibilidade das informações.

### 4.3. Configurações de exibição

O Superset oferece configurações para controlar a apresentação e o comportamento dos dashboards.

Essas configurações podem variar conforme a versão e as permissões disponíveis na instalação.

## 5. Salvamento e Gerenciamento

### 5.1. Salvamento de alterações

Após criar ou modificar um dashboard, é necessário salvar as alterações para preservar sua configuração.

Isso inclui mudanças no posicionamento, tamanho e organização dos gráficos.

### 5.2. Edição de dashboards existentes

Dashboards salvos podem ser editados posteriormente, permitindo:
- Adicionar novas visualizações.
- Remover gráficos.
- Alterar a organização.
- Modificar informações de identificação.
- Atualizar a apresentação.

### 5.3. Publicação e acesso

O acesso aos dashboards depende das configurações de usuários, permissões e acesso aos recursos do Superset.

É importante garantir que os usuários tenham as permissões necessárias para visualizar os painéis e os dados utilizados por eles.

## 6. Boas Práticas

### 6.1. Clareza e organização

Um dashboard deve responder a perguntas importantes sem exigir que o usuário procure informações em vários lugares.

### 6.2. Escolha dos indicadores

Os indicadores devem estar relacionados ao objetivo do painel.

Não é necessário incluir todos os dados disponíveis. Devemos priorizar aqueles que realmente contribuem para a análise.

### 6.3. Evitar excesso de informações

Muitos gráficos, cores e indicadores podem dificultar a interpretação.

Um dashboard eficiente apresenta somente as informações relevantes, organizadas de maneira lógica.

### 6.4. Construção de dashboards úteis

Antes de criar um dashboard, é interessante definir:

- Quem utilizará o painel?
- Qual problema ele pretende ajudar a analisar?
- Quais indicadores são importantes?
- Quais visualizações representam melhor os dados?

## 7. Resumo da aula

| Conceito | Descrição |
|---|---|
| Dashboard | Painel que reúne diferentes visualizações. |
| Gráfico individual | Representação visual específica de dados. |
| Layout | Organização e posicionamento dos componentes. |
| Personalização | Ajustes na apresentação do painel. |
| Gerenciamento | Salvamento, edição e controle de acesso. |
| Indicadores | Informações utilizadas para monitoramento e análise. |