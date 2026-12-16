# 📊₊˚⊹ Aula 04 - SQL Lab e consultas

## 1. Introdução ao SQL Lab

O SQL Lab é o ambiente de consultas SQL integrado ao Apache Superset. Ele permite escrever e executar comandos diretamente nos bancos de dados conectados à plataforma.

Por meio dele, podemos explorar dados, realizar consultas, analisar resultados e preparar informações que poderão ser utilizadas na construção de gráficos e dashboards.

### 1.1 Para que serve?

O SQL Lab é utilizado para:

- Explorar tabelas e conhecer a estrutura dos dados.
- Consultar registros específicos.
- Filtrar, ordenar e agrupar informações.
- Relacionar tabelas por meio de JOINs.
- Criar consultas para responder perguntas de negócio.
- Preparar consultas que poderão ser salvas como datasets virtuais.

Exemplo: consultar a quantidade de funcionários por setor.

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios
FROM funcionarios
GROUP BY setor;
```

### 1.2 SQL Lab e outros recursos do Superset

Cada recurso do Superset possui uma finalidade específica:

| Recurso | Finalidade |
|---|---|
| SQL Lab | Escrever e executar consultas SQL. |
| Datasets | Organizar e disponibilizar dados para análise. |
| Charts | Criar gráficos e visualizações. |
| Dashboards | Reunir gráficos e indicadores em painéis. |

O SQL Lab é utilizado principalmente para explorar dados e preparar consultas antes da criação de visualizações.

## 2. Conhecendo a interface

A interface do SQL Lab reúne ferramentas para selecionar conexões, navegar pelas tabelas, escrever consultas e analisar resultados.

### 2.1 Editor SQL

É a área destinada à escrita dos comandos SQL.

Podemos utilizar instruções como:

- `SELECT`
- `WHERE`
- `ORDER BY`
- `GROUP BY`
- `HAVING`
- `JOIN`

O editor permite escrever consultas simples ou complexas, conforme a necessidade da análise.

### 2.2 Seleção do banco de dados e schema

Antes de executar uma consulta, precisamos selecionar a conexão com o banco de dados desejado e, quando aplicável, o schema.

No nosso ambiente, utilizaremos a conexão MySQL criada anteriormente, cujo banco é `estudos_mysql`.

A conexão selecionada determina em qual banco a consulta será executada. Por isso, devemos conferir essa seleção antes de executar o SQL.

### 2.3 Navegador de tabelas

O navegador permite explorar os schemas e as tabelas disponíveis na conexão.

Suas principais funcionalidades incluem:

- Visualizar tabelas existentes.
- Consultar nomes de colunas.
- Conhecer a estrutura das tabelas.
- Visualizar amostras dos dados, quando disponíveis.

No nosso banco, temos as tabelas `funcionarios` e `setores`.

### 2.4 Painel de resultados

Após executar uma consulta, o Superset apresenta os resultados em uma tabela.

Esse painel permite conferir os registros retornados, verificar se a consulta produziu o resultado esperado e analisar as informações.

### 2.5 Limite de resultados

O SQL Lab permite definir um limite de linhas retornadas.

Esse recurso é importante para evitar que consultas exploratórias retornem uma quantidade excessiva de dados.

Por exemplo, uma consulta limitada a 1000 linhas não apresentará mais do que esse limite na saída, mesmo que a tabela possua mais registros.

## 3. Executando consultas SQL

O SQL Lab utiliza a linguagem SQL para consultar os dados do banco conectado.

Como já estudamos os principais comandos SQL no módulo anterior, podemos aplicá-los diretamente no Superset.

### 3.1 Consultando tabelas

Para visualizar todos os registros de uma tabela:

```sql
SELECT *
FROM funcionarios;
```

Também podemos selecionar apenas as colunas necessárias:

```sql
SELECT
    nome,
    cargo,
    salario
FROM funcionarios;
```

### 3.2 Utilizando filtros

O comando `WHERE` permite selecionar registros que atendam a determinadas condições.

```sql
SELECT *
FROM funcionarios
WHERE salario > 3000;
```

Nesse exemplo, serão retornados somente os funcionários com salário superior a 3000.

### 3.3 Ordenando resultados

O comando `ORDER BY` organiza os resultados de acordo com uma ou mais colunas.

```sql
SELECT
    nome,
    salario
FROM funcionarios
ORDER BY salario DESC;
```

A palavra-chave `DESC` organiza os valores em ordem decrescente. Já `ASC` organiza em ordem crescente.

### 3.4 Utilizando JOINs

Podemos combinar informações de diferentes tabelas por meio de JOINs.

```sql
SELECT
    f.nome,
    f.cargo,
    s.nome_setor
FROM funcionarios AS f
INNER JOIN setores AS s
    ON f.id_setor = s.id;
```

Essa consulta relaciona funcionários e setores, permitindo visualizar informações armazenadas em tabelas diferentes.

### 3.5 Funções de agregação

Também podemos utilizar funções como `COUNT()`, `SUM()`, `AVG()`, `MIN()` e `MAX()`.

```sql
SELECT
    setor,
    COUNT(*) AS quantidade,
    AVG(salario) AS media_salarial
FROM funcionarios
GROUP BY setor;
```

Essa consulta agrupa os funcionários por setor e calcula a quantidade de funcionários e a média salarial de cada grupo.

**Importante:** o SQL Lab não possui uma linguagem SQL própria. Ele envia as consultas ao banco selecionado. Portanto, a sintaxe e os recursos disponíveis dependem do sistema de banco de dados utilizado.

## 4. Recursos do SQL Lab

Além de executar consultas, o SQL Lab oferece recursos para organizar e recuperar o trabalho realizado.

### 4.1 Salvar consultas

Podemos salvar uma consulta SQL para utilizá-la novamente sem precisar escrevê-la do zero.

As consultas salvas podem receber nomes e descrições que facilitem sua identificação.

Exemplo de nome:

`consulta-funcionarios-por-setor`

Esse recurso é útil quando trabalhamos frequentemente com as mesmas análises.

### 4.2 Histórico de consultas

O histórico permite consultar execuções anteriores e recuperar informações sobre consultas realizadas.

É útil para:

- Revisar comandos executados anteriormente.
- Recuperar consultas para reutilização.
- Investigar erros.
- Acompanhar consultas executadas.

O histórico e as consultas salvas são recursos diferentes: o primeiro registra consultas executadas; o segundo permite guardar consultas intencionalmente para reutilização.

### 4.3 Exportar resultados

O SQL Lab permite exportar resultados de consultas em formato CSV.

Esse recurso pode ser útil quando precisamos analisar dados em outra ferramenta, compartilhar resultados ou trabalhar com uma planilha.

### 4.4 Formatação SQL

O editor oferece um recurso de formatação do código SQL.

A formatação organiza a consulta, melhora sua legibilidade e facilita a manutenção.

Exemplo sem formatação:

```sql
SELECT nome, cargo, salario FROM funcionarios WHERE salario > 3000 ORDER BY salario DESC;
```

Exemplo formatado:

```sql
SELECT
    nome,
    cargo,
    salario
FROM funcionarios
WHERE salario > 3000
ORDER BY salario DESC;
```

## 5. Consultas e análise de dados

O SQL Lab também pode ser utilizado para investigar informações e responder perguntas relacionadas ao negócio.

### 5.1 Exploração dos dados

Antes de criar gráficos ou dashboards, podemos utilizar consultas SQL para entender melhor os dados disponíveis.

Algumas perguntas que podemos investigar:

- Quantos funcionários existem em cada setor?
- Qual é a média salarial de cada setor?
- Quais funcionários possuem salário acima de determinado valor?
- Quais setores possuem funcionários cadastrados?
- Existem registros sem setor associado?

### 5.2 Construindo consultas para análise

Imagine que a equipe deseja identificar a quantidade de funcionários por setor e a média salarial de cada grupo.

Podemos utilizar:

```sql
SELECT
    setor,
    COUNT(*) AS quantidade_funcionarios,
    AVG(salario) AS media_salarial
FROM funcionarios
GROUP BY setor
ORDER BY quantidade_funcionarios DESC;
```

A consulta transforma registros individuais em informações agrupadas, facilitando a interpretação dos dados.

Esse tipo de resultado pode servir como base para indicadores e visualizações.

### 5.3 Interpretando os resultados

Executar uma consulta é apenas uma parte do processo. Também precisamos compreender o resultado.

É importante verificar:

- Se os registros retornados correspondem ao objetivo da consulta.
- Se os agrupamentos foram realizados corretamente.
- Se existem valores nulos.
- Se os cálculos fazem sentido.
- Se o resultado responde à pergunta que motivou a análise.

Uma consulta pode ser executada sem erros e ainda assim apresentar um resultado inadequado devido a uma condição incorreta ou a um relacionamento mal definido.

## 6. Integração com os recursos do Superset

Um dos recursos mais importantes do SQL Lab é a possibilidade de transformar uma consulta SQL em um dataset virtual.

### 6.1 O que é um dataset virtual?

Um dataset virtual é uma fonte de dados definida a partir de uma consulta SQL no Superset.

Ele permite utilizar o resultado de uma consulta como base para construir gráficos e outras visualizações.

Exemplo: reunir o nome dos funcionários, seus cargos, salários e respectivos setores.

```sql
SELECT
    f.nome,
    f.cargo,
    f.salario,
    s.nome_setor
FROM funcionarios AS f
LEFT JOIN setores AS s
    ON f.id_setor = s.id;
```

Essa consulta pode ser salva como um dataset virtual e utilizada posteriormente na criação de gráficos.

### 6.2 Tabelas físicas e datasets virtuais

É importante compreender a diferença entre esses conceitos:

| Tabela física | Dataset virtual |
|---|---|
| Está armazenada no banco de dados. | É definido por uma consulta SQL no Superset. |
| Possui estrutura e registros próprios. | Apresenta os resultados da consulta. |
| Pode ser consultada diretamente. | Pode combinar e transformar dados de diferentes tabelas. |
| É administrada no banco de dados. | É administrado no Superset. |

**Atenção:** um dataset virtual não significa necessariamente que os dados foram copiados para uma nova tabela. Em geral, ele representa uma consulta que o Superset utiliza como fonte de dados.

### 6.3 Quando utilizar cada abordagem?

- **Tabela física:** quando os dados já estão organizados no banco e podem ser utilizados diretamente.
- **Dataset virtual:** quando precisamos combinar tabelas, aplicar filtros ou preparar os dados por meio de uma consulta SQL.

A escolha depende da estrutura dos dados e das necessidades da análise.

## 7. Boas práticas

Ao utilizar o SQL Lab, devemos adotar alguns cuidados para manter as consultas organizadas, seguras e eficientes.

### 7.1 Organização e legibilidade

- Utilize identação para organizar as consultas.
- Prefira nomes de aliases claros.
- Evite consultas desnecessariamente complexas.
- Utilize comentários quando necessário.
- Selecione apenas as colunas que serão utilizadas.

### 7.2 Desempenho das consultas

Consultas muito complexas ou que retornam grandes quantidades de dados podem consumir muitos recursos do banco.

Algumas boas práticas:

- Utilize filtros para reduzir os registros retornados.
- Evite `SELECT *` quando não precisar de todas as colunas.
- Utilize limites em consultas exploratórias.
- Evite executar repetidamente consultas desnecessariamente pesadas.
- Considere os relacionamentos e índices das tabelas.

### 7.3 Segurança e permissões

O acesso ao SQL Lab depende das permissões configuradas no Superset e das permissões existentes no banco de dados.

Por isso:

- Utilize usuários com permissões adequadas à atividade.
- Evite executar comandos de alteração ou exclusão sem necessidade.
- Não compartilhe credenciais em consultas salvas ou documentações.
- Tenha cuidado ao executar comandos que modificam os dados.

No nosso ambiente, utilizamos o usuário `superset_reader`, que possui permissão de leitura (`SELECT`) no banco `estudos_mysql`.

Essa configuração é adequada ao objetivo de explorar os dados sem alterar o banco.

## 8. Fluxo de trabalho: do SQL Lab ao dashboard

Podemos resumir o processo de utilização do SQL Lab dentro do Superset da seguinte forma:

1. **Selecionar o banco de dados:** escolher a conexão e o schema.
2. **Escrever e executar a consulta:** consultar, filtrar, agrupar e relacionar dados.
3. **Analisar os resultados:** verificar se os dados respondem à pergunta.
4. **Salvar como dataset virtual, se necessário:** disponibilizar a consulta para criação de visualizações.
5. **Criar gráficos e dashboards:** transformar os resultados em informações visuais.

Esse fluxo conecta o trabalho com SQL à construção de análises no Apache Superset.

## Referências

- [Apache Superset 6.1 — Exploring Data](https://superset.apache.org/docs/6.1.0/using-superset/exploring-data/)
- [Apache Superset — Documentação oficial](https://superset.apache.org/docs/)