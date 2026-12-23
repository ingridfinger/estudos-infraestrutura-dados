# Aula 03 - Python para Processamento de Dados 🎀

## 1. Python aplicado ao processamento de dados

O processamento de dados consiste em transformar dados brutos em informações organizadas e úteis para análise.

Python é uma linguagem bastante utilizada nessa atividade, pois permite automatizar tarefas como:

- Leitura de arquivos e bases de dados.
- Limpeza e tratamento de dados.
- Identificação e remoção de registros duplicados.
- Tratamento de valores ausentes.
- Realização de cálculos e agrupamentos.
- Integração de diferentes fontes de dados.
- Exportação dos dados processados.

A automatização torna o processamento mais eficiente, consistente e fácil de repetir.

### Principais bibliotecas

| Biblioteca | Finalidade |
|---|---|
| Pandas | Manipulação, organização e análise de dados. |
| NumPy | Operações numéricas e matemáticas. |
| OpenPyXL | Leitura e escrita de arquivos Excel. |
| Requests | Realização de requisições HTTP e comunicação com APIs. |
| Matplotlib | Criação de gráficos e visualizações. |

## 2. Biblioteca Pandas

Pandas é uma biblioteca Python utilizada para manipular, organizar, transformar e analisar dados estruturados.

Para utilizá-la, fazemos a importação:

```python
import pandas as pd
```

O alias `pd` é uma convenção bastante utilizada.

### 2.1 Series

Uma Series é uma estrutura de dados unidimensional, semelhante a uma coluna de valores.

Exemplo:

```python
import pandas as pd

salarios = pd.Series([3000, 4500, 5200])

print(salarios)
```

### 2.2 DataFrame

Um DataFrame é uma estrutura de dados bidimensional, organizada em linhas e colunas, semelhante a uma tabela.

Exemplo:

```python
dados = {
    "nome": ["Ana", "Mariana", "Lucas"],
    "salario": [3000, 4500, 5200]
}

df = pd.DataFrame(dados)

print(df)
```

Um DataFrame pode ser entendido como uma tabela composta por várias colunas, sendo que cada coluna pode ser representada por uma Series.

### 2.3 Métodos e atributos importantes

O Pandas oferece recursos para visualizar e compreender a estrutura dos dados.

| Recurso | Finalidade |
|---|---|
| `head()` | Exibe as primeiras linhas. |
| `tail()` | Exibe as últimas linhas. |
| `shape` | Retorna a quantidade de linhas e colunas. |
| `columns` | Retorna os nomes das colunas. |
| `dtypes` | Exibe os tipos de dados das colunas. |
| `info()` | Apresenta informações gerais sobre o DataFrame. |
| `describe()` | Apresenta estatísticas descritivas das colunas numéricas. |

É importante diferenciar métodos e atributos:

- Métodos executam operações e geralmente utilizam parênteses, como `df.head()`.
- Atributos fornecem informações sobre o objeto, como `df.shape` e `df.columns`.

## 3. Leitura de arquivos com Pandas

O Pandas permite importar dados de diferentes formatos de arquivos, transformando-os em DataFrames para facilitar sua manipulação.

### 3.1 Arquivos CSV

Para carregar arquivos CSV, utilizamos `read_csv()`.

```python
df = pd.read_csv("funcionarios.csv")
```

Alguns parâmetros importantes:

| Parâmetro | Finalidade |
|---|---|
| `sep` | Define o separador dos valores. |
| `encoding` | Define a codificação dos caracteres. |
| `header` | Define a linha utilizada como cabeçalho. |
| `nrows` | Limita a quantidade de linhas carregadas. |

Exemplo:

```python
df = pd.read_csv("funcionarios.csv", sep=";")
```

### 3.2 Arquivos Excel

Para carregar arquivos Excel, utilizamos `read_excel()`.

```python
df = pd.read_excel("funcionarios.xlsx")
```

O parâmetro `sheet_name` permite selecionar uma planilha específica dentro do arquivo.

Para trabalhar com arquivos `.xlsx`, geralmente é necessário instalar a biblioteca OpenPyXL:

```bash
python -m pip install openpyxl
```

### 3.3 Arquivos JSON

Para carregar arquivos JSON, utilizamos `read_json()`.

```python
df = pd.read_json("funcionarios.json")
```

JSON é um formato bastante utilizado na troca de informações entre sistemas e em APIs.

## 4. Manipulação e transformação de dados

Depois de carregar os dados, podemos realizar diferentes operações para selecionar, filtrar, modificar e organizar as informações.

### 4.1 Seleção de colunas

Para selecionar uma única coluna:

```python
df["nome"]
```

O resultado é uma Series.

Para selecionar várias colunas:

```python
df[["nome", "salario"]]
```

O resultado é um DataFrame.

### 4.2 Seleção de linhas com loc[] e iloc[]

O Pandas oferece duas formas importantes de selecionar registros:

- `loc[]`: realiza seleções utilizando rótulos dos índices e nomes das colunas.
- `iloc[]`: realiza seleções utilizando posições numéricas.

Exemplos:

```python
df.loc[0]
df.iloc[0]

df.loc[0, "nome"]
df.iloc[0, 1]
```

### 4.3 Filtragem de dados

Podemos utilizar condições para selecionar somente os registros que atendem a determinados critérios.

Exemplo: funcionários com salário superior a R$ 4.000.

```python
df[df["salario"] > 4000]
```

Também é possível combinar condições:

- `&`: representa E.
- `|`: representa OU.
- `~`: representa negação.

Exemplo:

```python
df[(df["salario"] > 4000) & (df["setor"] == "Tecnologia")]
```

É necessário utilizar parênteses em cada condição ao combiná-las.

### 4.4 Renomeação de colunas

O método `rename()` permite alterar os nomes das colunas.

```python
df = df.rename(columns={
    "nome": "nome_funcionario",
    "salario": "salario_mensal"
})
```

### 4.5 Criação e alteração de colunas

Podemos criar novas colunas realizando operações com os dados existentes.

Exemplo: calcular o salário anual.

```python
df["salario_anual"] = df["salario"] * 12
```

Também podemos alterar os valores de uma coluna já existente.

Exemplo: aplicar um aumento de 10% nos salários.

```python
df["salario"] = df["salario"] * 1.10
```

### 4.6 Ordenação de dados

O método `sort_values()` permite ordenar os registros com base em uma coluna.

```python
df.sort_values(by="salario")
```

Para ordenar em ordem decrescente:

```python
df.sort_values(by="salario", ascending=False)
```

## 5. Agrupamento e agregação de dados

O Pandas permite agrupar registros e calcular indicadores utilizando o método `groupby()`.

Exemplo:

```python
df.groupby("setor")
```

O agrupamento organiza os registros de acordo com os valores de uma coluna. Para obter resultados numéricos, normalmente aplicamos funções de agregação.

### 5.1 Principais funções de agregação

| Função | Finalidade |
|---|---|
| `count()` | Conta os valores não ausentes. |
| `size()` | Conta todas as linhas de cada grupo. |
| `sum()` | Calcula a soma. |
| `mean()` | Calcula a média. |
| `max()` | Retorna o maior valor. |
| `min()` | Retorna o menor valor. |

Exemplo: calcular a média salarial por setor.

```python
df.groupby("setor")["salario"].mean()
```

### 5.2 Diferença entre count() e size()

Embora ambas sejam utilizadas para contagem, existe uma diferença importante:

- `count()` contabiliza somente os valores não ausentes da coluna selecionada.
- `size()` contabiliza todas as linhas de cada grupo, independentemente de valores ausentes em outras colunas.

### 5.3 Utilizando várias agregações

O método `agg()` permite aplicar diferentes funções de agregação em uma mesma operação.

Exemplo:

```python
df.groupby("setor")["salario"].agg([
    "count",
    "mean",
    "sum",
    "max",
    "min"
])
```

### 5.4 Relação com SQL

| SQL | Pandas |
|---|---|
| `GROUP BY` | `groupby()` |
| `COUNT()` | `count()` ou `size()` |
| `SUM()` | `sum()` |
| `AVG()` | `mean()` |
| `MAX()` | `max()` |
| `MIN()` | `min()` |

Por padrão, o `groupby()` não inclui valores ausentes nas chaves de agrupamento. Para incluir um grupo correspondente a esses valores, podemos utilizar `dropna=False`.

## 6. Integração de dados com Pandas

O Pandas permite combinar informações provenientes de diferentes DataFrames, facilitando o cruzamento de dados.

Dois métodos importantes para essa atividade são `merge()` e `concat()`.

### 6.1 merge()

O método `merge()` combina DataFrames utilizando uma ou mais colunas em comum, funcionando de maneira semelhante aos JOINs do SQL.

Exemplo:

```python
resultado = pd.merge(
    funcionarios,
    setores,
    on="id_setor",
    how="inner"
)
```

O parâmetro `on` define a coluna utilizada para relacionar os dados.

O parâmetro `how` define o tipo de combinação:

| Tipo | Funcionamento |
|---|---|
| `inner` | Mantém somente os registros correspondentes nos dois DataFrames. |
| `left` | Mantém todos os registros do DataFrame da esquerda e as correspondências da direita. |
| `right` | Mantém todos os registros do DataFrame da direita e as correspondências da esquerda. |
| `outer` | Mantém todos os registros dos dois DataFrames. |

### 6.2 concat()

O método `concat()` permite concatenar DataFrames.

Por padrão, os registros são empilhados verticalmente, um abaixo do outro.

Exemplo:

```python
resultado = pd.concat([
    dados_janeiro,
    dados_fevereiro
])
```

Esse método é útil quando temos arquivos com estruturas semelhantes e precisamos reunir seus registros.

Também podemos utilizar `axis=1` para concatenar os DataFrames horizontalmente, colocando suas colunas lado a lado.

### 6.3 Diferença entre merge() e concat()

| Método | Funcionamento |
|---|---|
| `merge()` | Combina dados utilizando uma chave em comum. |
| `concat()` | Concatena DataFrames, empilhando ou colocando estruturas lado a lado. |

## 7. Exportação de dados com Pandas

Após realizar o processamento, podemos exportar os dados tratados para diferentes formatos de arquivos.

### 7.1 Exportação para CSV

Utilizamos `to_csv()`.

```python
df.to_csv("funcionarios_tratados.csv", index=False)
```

O parâmetro `index=False` evita que os índices das linhas sejam adicionados como uma coluna no arquivo exportado.

### 7.2 Exportação para Excel

Utilizamos `to_excel()`.

```python
df.to_excel("funcionarios_tratados.xlsx", index=False)
```

Assim como na leitura de arquivos Excel, a exportação para `.xlsx` geralmente utiliza a biblioteca OpenPyXL.

### 7.3 Outros formatos

O Pandas também permite exportar dados para JSON utilizando `to_json()`.

### 7.4 Diferença entre leitura e exportação

| Formato | Leitura | Exportação |
|---|---|---|
| CSV | `read_csv()` | `to_csv()` |
| Excel | `read_excel()` | `to_excel()` |
| JSON | `read_json()` | `to_json()` |

## 8. Conclusão

Python e Pandas oferecem recursos importantes para o processamento e a integração de dados.

Com esses recursos, é possível importar arquivos de diferentes formatos, realizar transformações, filtrar registros, calcular indicadores, agrupar informações, combinar diferentes DataFrames e exportar os resultados.

Essas operações são fundamentais para construir processos de tratamento e integração de dados, preparando as informações para análises posteriores e criação de dashboards.

