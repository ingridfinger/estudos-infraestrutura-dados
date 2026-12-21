# Aula 01 - ETL e Tratamento de Dados 🎀

## 1. Introdução ao ETL

ETL é a sigla para **Extract, Transform, Load** (Extrair, Transformar e Carregar).

É um processo utilizado para coletar dados de diferentes fontes, realizar transformações e armazená-los em um destino.

O ETL permite integrar informações, corrigir inconsistências, padronizar dados e preparar bases para análises e relatórios.

**Exemplo:**

Uma empresa possui:
- Dados de funcionários em um banco MySQL.
- Informações financeiras em uma planilha Excel.
- Dados de vendas em outro sistema.

O processo ETL permite reunir essas informações, tratá-las e armazená-las em uma base centralizada.

## 2. As três etapas do ETL

### 2.1 Extract (Extração)

Consiste em coletar dados de diferentes fontes, como:
- Bancos de dados;
- Arquivos CSV e Excel;
- APIs;
- Sistemas externos.

### 2.2 Transform (Transformação)

Consiste em tratar e preparar os dados extraídos para que possam ser utilizados corretamente.

Algumas operações realizadas nessa etapa:
- Padronização de informações;
- Tratamento de valores nulos;
- Identificação de duplicidades;
- Correção de inconsistências;
- Conversão de tipos de dados.

### 2.3 Load (Carga)

Consiste em armazenar os dados transformados em um destino.

Esse destino pode ser:
- Banco de dados;
- Data Warehouse;
- Data Lake;
- Plataforma de análise.

## 3. Fontes de dados

Os processos ETL podem trabalhar com diferentes fontes de informação.

### 3.1 Bancos de dados

Armazenam informações estruturadas em tabelas.

Exemplos:
- MySQL;
- PostgreSQL;
- SQL Server;
- Oracle.

### 3.2 Arquivos CSV e Excel

São utilizados para armazenar e compartilhar dados em formato de tabela.

### 3.3 APIs

API significa *Application Programming Interface* (Interface de Programação de Aplicações).

Permite que diferentes sistemas se comuniquem e compartilhem informações. As respostas frequentemente são disponibilizadas no formato JSON.

### 3.4 Sistemas externos

São sistemas que armazenam informações de diferentes áreas de uma organização, como:
- Sistemas de RH;
- Sistemas financeiros;
- Sistemas de vendas;
- Sistemas ERP.

## 4. Transformação e tratamento de dados

A transformação é uma das etapas mais importantes do ETL, pois prepara os dados para serem utilizados.

### 4.1 Padronização de informações

Consiste em uniformizar dados que representam a mesma informação, mas estão escritos de maneiras diferentes.

Exemplo:

- Campo Grande
- campo grande
- CAMPO GRANDE

Todos podem ser padronizados para: `Campo Grande`.

### 4.2 Tratamento de valores nulos

Valores nulos representam informações ausentes.

Dependendo da situação, podem ser preenchidos, substituídos, removidos ou mantidos.

Um valor nulo não representa necessariamente um erro.

**Exemplo:** um funcionário pode não possuir um setor associado no banco de dados.

### 4.3 Identificação de duplicidades

Consiste em identificar registros repetidos e avaliar se devem ser removidos.

**Exemplo:** um mesmo funcionário aparece duas vezes na base de dados.

### 4.4 Correção de inconsistências

Consiste em identificar informações incorretas ou incompatíveis com as regras dos dados.

Exemplos:
- Salários negativos;
- Datas inválidas;
- Idades impossíveis;
- Códigos de setores inexistentes.

### 4.5 Conversão de tipos de dados

Consiste em alterar o tipo de um dado quando necessário.

Exemplos:
- Texto `"2500"` para número;
- Texto `"18/12/2026"` para data;
- Texto `"true"` para valor booleano.

## 5. ETL e ELT

ETL e ELT são abordagens utilizadas para integrar e processar dados. A principal diferença está no momento em que ocorre a transformação.

### 5.1 ETL (Extract, Transform, Load)

No ETL, os dados são extraídos, transformados e depois carregados no destino.

**Fluxo:**

Extract → Transform → Load

A transformação acontece antes do armazenamento final.

Pode ser interessante quando os dados precisam ser tratados e validados antes de serem armazenados.

### 5.2 ELT (Extract, Load, Transform)

No ELT, os dados são extraídos, carregados inicialmente no destino e transformados depois, utilizando os recursos do próprio ambiente.

**Fluxo:**

Extract → Load → Transform

Pode ser interessante quando o destino possui capacidade de processamento para realizar as transformações.

### 5.3 Diferenças entre ETL e ELT

| Característica | ETL | ELT |
|---|---|---|
| Ordem | Extrair, transformar e carregar | Extrair, carregar e transformar |
| Transformação | Antes da carga | Depois da carga |
| Processamento | Antes do destino final | No ambiente de destino |

## 6. Ferramentas utilizadas em processos ETL

Existem ferramentas que auxiliam na criação e automação de processos de integração e transformação de dados.

- **Apache Airflow:** permite organizar, agendar e monitorar fluxos de trabalho de dados.
- **Talend:** ferramenta de integração e transformação de dados.
- **Pentaho Data Integration (PDI):** permite extrair, transformar e carregar dados de diferentes fontes.
- **Python:** pode ser utilizado para criar scripts de extração, limpeza, transformação e carregamento.
- **Apache NiFi:** facilita a movimentação e o processamento de dados entre diferentes sistemas.

O Python terá atenção especial nos nossos estudos, pois será utilizado posteriormente para processar e integrar dados.

**Observação:** o Apache Superset não é uma ferramenta ETL propriamente dita. Ele é utilizado para visualização e análise de dados, podendo consumir informações que já passaram por processos de tratamento.

## 7. Fluxo prático de um processo ETL

Imagine que uma organização precise reunir informações de funcionários armazenadas em diferentes fontes:

- Banco MySQL com dados dos funcionários;
- Planilha Excel com informações complementares;
- API com dados de outro sistema.

O processo pode funcionar da seguinte maneira:

1. **Extração:** coleta os dados do MySQL, da planilha Excel e da API.
2. **Transformação:** reúne as informações, padroniza os nomes, trata valores nulos, verifica duplicidades e corrige inconsistências.
3. **Carga:** armazena os dados tratados em um banco de dados de destino.
4. **Análise:** os dados preparados podem ser utilizados no Apache Superset para criar gráficos e dashboards.

O processo ETL ajuda a garantir que os dados estejam organizados e preparados antes de serem utilizados nas análises.

## 8. Conclusão

O ETL é um processo importante para a integração e preparação de dados. Ele permite reunir informações de diferentes fontes, realizar tratamentos e armazenar os resultados em um destino adequado.

Compreender suas etapas e ferramentas é fundamental para trabalhar com integração de dados, automação de processos e análise de informações.