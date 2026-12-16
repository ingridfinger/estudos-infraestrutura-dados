# 📊₊˚⊹ Prática 10 -Recursos Adicionais

## 1. SQL Lab — Saved Queries e Query History

Durante a exploração do SQL Lab, foram identificados dois recursos:

### Saved Queries

Permite armazenar consultas SQL para reutilização.

Foi encontrada uma consulta salva com a descrição `Media salarial por setor`, contendo o seguinte comando:

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    AVG(salario) AS media_salarial
FROM funcionarios
GROUP BY setor
HAVING AVG(salario) > 2500;
```

A consulta agrupa os funcionários por setor, calcula a quantidade de funcionários e a média salarial, retornando somente os grupos cuja média salarial é superior a 2500.

### Query History

O histórico apresenta as consultas executadas no SQL Lab.

Foram observadas informações como:

- Time: data e horário da execução.
- Duration: tempo de execução.
- Tab name: nome da aba da consulta.
- Database: banco de dados utilizado.
- Schema: esquema utilizado.
- Tables: tabelas envolvidas.
- User: usuário responsável pela execução.
- Rows: quantidade de linhas retornadas.
- SQL: comando SQL executado.

Também foi possível visualizar o código SQL das consultas diretamente pelo histórico.

**Diferença entre os recursos:**
- Saved Queries: armazena consultas salvas para reutilização.
- Query History: mantém o registro das consultas executadas.

## 2. Annotation Layers

Foi acessada a página de Annotation Layers.

A listagem estava vazia, apresentando a mensagem `No annotation layers yet`.

Ao explorar a opção de criação, foram identificados dois campos:

- Annotation layer name: nome da camada de anotações (obrigatório).
- Description: descrição da camada.

Nenhuma camada foi criada durante a prática.

## 3. CSS Templates

Foi acessada a página CSS Templates, na qual foram encontrados dois modelos: `Flat` e `Courier Black`.

### Flat

Foram observadas as seguintes personalizações:

- `.navbar`: controla a transparência da barra de navegação.
- `.navbar:hover`: altera a opacidade da barra quando o cursor passa sobre ela.
- `.chart-header .header`: define o peso e o tamanho da fonte dos títulos dos gráficos.
- Bloco comentado com a paleta de cores `bnbColors`.

### Courier Black

Além das regras presentes no modelo Flat, foram identificadas personalizações adicionais:

- `h2`: define a cor branca e o tamanho de fonte de 52px.
- `.navbar`: remove a sombra da barra de navegação.
- `.nvd3 text`: define o tamanho e a família da fonte dos textos dos gráficos.
- `body`: aplica fundo preto e fonte monoespaçada.

O modelo também contém o bloco comentado com a paleta `bnbColors`.

**Observação:** os códigos foram apenas visualizados, sem alterações ou aplicação de novas personalizações.

## 4. Themes

Foi acessada a página Themes, na qual foram encontrados dois temas:

- `THEME_DEFAULTSystem`
- `THEME_DARKSystem`

Os temas foram apenas observados, sem aplicação ou alteração.

## 5. Favorites

Foi identificado que os favoritos podem ser acessados diretamente pela página principal do Superset.

Nas seções Dashboards e Charts, existem três opções de filtragem:

- **Favorite:** exibe os itens marcados com estrela.
- **Mine:** exibe os itens do próprio usuário.
- **All:** exibe todos os itens disponíveis.

O mesmo funcionamento foi observado tanto para dashboards quanto para gráficos.

## 6. Exportação e Importação

Foi explorado o menu de ações do dashboard `Indicadores de Funcionários`.

Foram encontradas as seguintes opções:

- **Export PDF:** exporta o dashboard em PDF.
- **Download as image:** permite baixar uma imagem do dashboard.
- **Export YAML:** exporta os recursos e suas configurações em um pacote ZIP.
- **Export as example:** disponibiliza outra opção de exportação do dashboard.

### Estrutura do pacote ZIP

Após utilizar Export YAML, foi baixado um arquivo ZIP contendo os seguintes diretórios e arquivos:

**charts/**
Contém os arquivos YAML dos quatro gráficos:
- Visão Geral dos Funcionários.
- Total de Funcionários.
- Quantidade de Funcionários por Setor.
- Distribuição de Funcionários por Cargo.

**dashboard/**
Contém o arquivo YAML correspondente ao dashboard `Indicadores de Funcionários`.

**dataset/**
Contém a organização `other` e o arquivo correspondente ao dataset `funcionarios`.

**databases/**
Contém o arquivo YAML `other`.

**metadata/**
Contém um arquivo YAML com metadados da exportação.

### Importação

Também foram localizadas opções de importação nas páginas específicas:

- Na aba Dashboards, existe a opção de importar dashboards.
- Na aba Charts, existe a opção de importar gráficos.

A importação não foi realizada durante a prática.

## 7. Considerações finais

Nesta prática, foram explorados recursos adicionais do Apache Superset 6.1.0, incluindo consultas salvas, histórico de consultas, camadas de anotações, templates CSS, temas, favoritos e opções de exportação e importação.

A exploração permitiu conhecer recursos que complementam a criação e o gerenciamento de gráficos e dashboards, além de observar como os recursos podem ser organizados em pacotes para transferência entre ambientes.

Nenhuma configuração foi alterada e nenhum recurso foi importado durante a prática.