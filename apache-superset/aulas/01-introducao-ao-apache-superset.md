# 📊₊˚⊹ Aula 01 - Introdução ao Apache Superset

## 1. O que é Apache Superset?

O **Apache Superset** é uma plataforma de Business Intelligence (BI) de código aberto (*open source*), utilizada para explorar, analisar e visualizar dados.

A ferramenta permite conectar diferentes fontes de dados, executar consultas SQL, criar gráficos e desenvolver dashboards interativos.

Seu objetivo é facilitar a interpretação de grandes volumes de dados, transformando informações armazenadas em bancos de dados em visualizações que auxiliam na análise e na tomada de decisões.

### Exemplos de utilização

Uma organização pode utilizar o Apache Superset para:

- Visualizar a quantidade de beneficiários por município.
- Acompanhar o número de atendimentos por mês.
- Comparar indicadores entre diferentes períodos.
- Analisar a distribuição de beneficiários por programa.
- Acompanhar resultados por meio de gráficos e indicadores.

## 2. O que é Business Intelligence (BI)?

**Business Intelligence (BI)**, ou Inteligência de Negócios, é o conjunto de processos e ferramentas utilizados para transformar dados em informações úteis para análise e tomada de decisões.

O BI permite organizar, explorar e interpretar dados para identificar padrões, tendências e resultados.

### Exemplo

Imagine que uma secretaria possua milhares de registros de atendimentos realizados durante o ano.

Em vez de analisar cada registro individualmente, uma ferramenta de BI pode organizar essas informações em gráficos e indicadores, permitindo responder perguntas como:

- Qual município teve mais atendimentos?
- Em qual mês houve maior procura?
- Qual programa possui mais beneficiários?
- Como os indicadores mudaram em relação ao ano anterior?

**Resumindo:** BI transforma dados em informações que facilitam a compreensão de uma situação e apoiam decisões.

## 3. O que significa Open Source?

*Open source*, ou código aberto, é um modelo de desenvolvimento e distribuição de software no qual seu código-fonte pode ser acessado, estudado, modificado e distribuído conforme os termos de sua licença.

O Apache Superset é um projeto de código aberto mantido pela comunidade Apache e distribuído sob a licença Apache 2.0.

Uma das vantagens desse modelo é permitir que organizações utilizem e adaptem a ferramenta sem precisar adquirir uma licença comercial do próprio Superset.

Entretanto, código aberto não significa ausência de custos. A infraestrutura, os servidores, a implantação, a manutenção e o suporte podem gerar despesas.

## 4. Principais funcionalidades do Apache Superset

O Apache Superset oferece diferentes recursos para explorar e visualizar dados.

### 4.1. SQL Lab

É um ambiente que permite escrever e executar consultas SQL diretamente nas fontes de dados conectadas.

Com ele, é possível consultar tabelas, aplicar filtros, realizar agrupamentos e combinar informações utilizando comandos SQL.

### 4.2. Visualizações

Permite transformar dados em representações gráficas, facilitando a identificação de padrões e tendências.

Alguns exemplos:

- Gráficos de barras.
- Gráficos de linhas.
- Gráficos de pizza.
- Tabelas.
- Mapas e visualizações geográficas.

### 4.3. Dashboards

São painéis que reúnem diferentes gráficos, tabelas e indicadores em uma única interface.

Permitem acompanhar diversas informações de maneira organizada e interativa.

### 4.4. Filtros interativos

Permitem selecionar critérios para modificar as informações apresentadas nos gráficos e dashboards.

Por exemplo, é possível filtrar os dados por município, programa, categoria ou período.

### 4.5. Métricas

Permitem definir indicadores calculados a partir dos dados, como quantidade de registros, soma de valores e médias.

Esses indicadores podem ser utilizados nas visualizações e nos dashboards.

## 5. Como funciona o Apache Superset?

O Apache Superset se conecta a bancos de dados externos para consultar as informações que serão utilizadas nas análises.

Ele não precisa armazenar todos os dados que serão visualizados, pois utiliza as fontes de dados existentes na organização.

### Fluxo simplificado

1. **Banco de dados:** armazena os dados originais.
2. **Conexão:** permite que o Superset acesse o banco de dados.
3. **Consultas:** os dados são explorados por meio de SQL ou dos recursos visuais da ferramenta.
4. **Visualizações:** os resultados são apresentados em gráficos e indicadores.
5. **Dashboard:** reúne as visualizações em um painel para facilitar a análise.

### Banco de dados de metadados

Além das fontes de dados utilizadas nas análises, o Superset possui um banco de dados próprio para armazenar seus metadados.

Esse banco guarda informações internas da aplicação, como configurações, usuários, conexões e dashboards.

É importante diferenciar:

- **Banco de dados analítico:** contém as informações que queremos consultar e visualizar.
- **Banco de dados de metadados:** armazena configurações e informações internas do próprio Superset.

## 6. Apache Superset x Qlik

O Qlik e o Apache Superset são ferramentas utilizadas em Business Intelligence, permitindo explorar dados, criar visualizações e desenvolver dashboards.

Entretanto, possuem características e modelos de funcionamento diferentes.

| Característica | Qlik | Apache Superset |
|---|---|---|
| Modelo de distribuição | Comercial | Código aberto |
| Dashboards | Sim | Sim |
| Gráficos e visualizações | Sim | Sim |
| Consultas SQL | Sim, entre outros recursos | Sim |
| Personalização | Conforme a solução e seus recursos | Código aberto e extensível |
| Infraestrutura | Depende da solução contratada | Precisa ser configurada e mantida |

O Apache Superset pode ser uma alternativa ou complemento a ferramentas comerciais de BI, dependendo das necessidades da organização.

Entretanto, não substitui automaticamente todas as funcionalidades de outras plataformas. É necessário avaliar recursos, infraestrutura, segurança, desempenho e necessidades dos usuários.

## 7. Relação com outras tecnologias estudadas

O Apache Superset faz parte de um conjunto de tecnologias que podem trabalhar em conjunto em um ambiente de dados.

| Tecnologia | Principal responsabilidade |
|---|---|
| MySQL | Armazenar e consultar dados relacionais. |
| MongoDB | Armazenar dados em documentos. |
| ETL | Extrair, transformar e carregar dados. |
| Apache Superset | Explorar e visualizar dados. |
| Docker | Executar aplicações em containers. |
| Git/GitHub | Controlar versões e colaborar no desenvolvimento. |

### Exemplo de integração

Imagine que uma organização receba dados de diferentes sistemas.

1. Um processo ETL pode extrair e transformar essas informações.
2. Os dados tratados podem ser armazenados no MySQL.
3. O Apache Superset pode se conectar ao MySQL.
4. As informações podem ser apresentadas em gráficos e dashboards.

Assim, cada tecnologia desempenha uma função específica dentro do fluxo de trabalho.

**Observação:** o Superset também pode consultar outras fontes compatíveis, desde que possua os drivers e configurações necessários.

## 8. Vantagens e pontos de atenção

### Vantagens

- Código aberto.
- Integração com diferentes bancos de dados.
- Criação de dashboards interativos.
- Suporte a consultas SQL.
- Diversos tipos de visualizações.
- Possibilidade de personalização.
- Comunidade ativa de desenvolvimento.

### Pontos de atenção

- Exige configuração e manutenção.
- Precisa de infraestrutura adequada.
- Pode exigir instalação de drivers para conexão com bancos de dados.
- Segurança, permissões e controle de acesso precisam ser configurados corretamente.
- Não substitui processos de ETL nem sistemas de armazenamento de dados.

## 9. Conclusão

O Apache Superset é uma ferramenta de Business Intelligence que permite explorar, analisar e visualizar dados provenientes de diferentes fontes.

Por meio de recursos como SQL Lab, visualizações, métricas, filtros e dashboards, é possível transformar dados armazenados em bancos de dados em informações mais fáceis de interpretar.

Seu modelo de código aberto também permite que organizações avaliem sua utilização como alternativa ou complemento a ferramentas comerciais de BI.

Durante as próximas aulas, serão estudados sua instalação com Docker, conexão com MySQL, criação de gráficos e desenvolvimento de dashboards.

## 10. Referências

- [Documentação oficial do Apache Superset](https://superset.apache.org/docs/intro/)
- [Documentação oficial — Conectando a bancos de dados](https://superset.apache.org/docs/databases/)
- [Documentação oficial — Criando o primeiro dashboard](https://superset.apache.org/user-docs/using-superset/creating-your-first-dashboard/)
- [Repositório oficial do Apache Superset no GitHub](https://github.com/apache/superset)