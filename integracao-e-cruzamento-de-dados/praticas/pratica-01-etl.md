# Prática 01 - Construindo um Processo ETL 🎀

## 1. Objetivo

Construir um processo ETL utilizando Python e Pandas, passando pelas etapas de extração, transformação e carga de dados.

A prática teve como objetivo trabalhar com dados fictícios de funcionários, identificar problemas na base original, realizar os tratamentos necessários e gerar um novo arquivo CSV com os dados tratados.

## 2. Ferramentas utilizadas

- **Python:** linguagem utilizada para desenvolver o processo ETL.
- **Pandas:** biblioteca utilizada para manipulação e tratamento dos dados.
- **Visual Studio Code:** editor utilizado para desenvolver o código.
- **CSV:** formato utilizado para armazenar os dados originais e tratados.

## 3. Estrutura dos arquivos

```text
pratica-01-etl/
├── dados/
│   ├── funcionarios.csv
│   └── funcionarios_tratados.csv
└── etl.py
```

- `funcionarios.csv`: arquivo original com os dados dos funcionários.
- `funcionarios_tratados.csv`: arquivo gerado após o processo ETL.
- `etl.py`: script Python responsável pela execução do processo.

## 4. Preparação dos dados

Foi criado um arquivo CSV com oito registros fictícios de funcionários, contendo as colunas:

- `id`: identificador do funcionário.
- `nome`: nome do funcionário.
- `cargo`: cargo ocupado.
- `setor`: setor de atuação.
- `salario`: salário do funcionário.

Foram inseridos intencionalmente alguns problemas nos dados para possibilitar a prática de tratamento:

| Problema identificado | Exemplo |
|---|---|
| Nome fora do padrão | MARIANA COSTA |
| Setor em letras minúsculas | financeiro |
| Setor em letras maiúsculas | TECNOLOGIA |
| Setor ausente | Beatriz Lima |
| Registro duplicado | Ana Souza |
| Salário inválido | abc |

## 5. Desenvolvimento do processo ETL

### 5.1. Extract — Extração

A primeira etapa consistiu na leitura do arquivo `funcionarios.csv` utilizando a função `pd.read_csv()`.

O conteúdo foi armazenado em um DataFrame chamado `dados`, permitindo a manipulação das informações com Pandas.

Após a leitura, os dados foram exibidos no terminal para verificar se a extração ocorreu corretamente.

### 5.2. Transform — Transformação

Na etapa de transformação, foram realizados os seguintes tratamentos:

**Padronização dos nomes**

Foi utilizado o método `.str.title()` para padronizar os nomes dos funcionários, deixando a primeira letra de cada palavra em maiúscula e as demais em minúsculas.

```python
dados["nome"] = dados["nome"].str.title()
```

**Padronização dos setores**

O mesmo método foi aplicado à coluna `setor`, garantindo um padrão único para os nomes dos setores.

```python
dados["setor"] = dados["setor"].str.title()
```

**Tratamento de valores ausentes**

Foi utilizado o método `.fillna()` para substituir o valor ausente da coluna `setor` por `"Não informado"`.

```python
dados["setor"] = dados["setor"].fillna("Não informado")
```

**Remoção de registros duplicados**

Foi utilizado o método `.drop_duplicates()` para identificar e remover registros duplicados.

Como os registros duplicados possuíam IDs diferentes, foi utilizado o parâmetro `subset` para comparar as colunas `nome`, `cargo`, `setor` e `salario`, desconsiderando a coluna `id`.

```python
dados = dados.drop_duplicates(
    subset=["nome", "cargo", "setor", "salario"]
)
```

O primeiro registro de Ana Souza foi mantido, enquanto o segundo foi removido.

**Conversão dos salários**

A função `pd.to_numeric()` foi utilizada para converter os valores da coluna `salario` para o formato numérico.

O parâmetro `errors="coerce"` permitiu converter valores inválidos em `NaN`, evitando erros durante a conversão.

```python
dados["salario"] = pd.to_numeric(
    dados["salario"], errors="coerce"
)
```

Dessa forma, o salário inválido de João Pedro foi convertido em `NaN`. O registro do funcionário foi preservado, sem inventar um valor para seu salário.

### 5.3. Load — Carga

Após as transformações, os dados foram exportados para um novo arquivo chamado `funcionarios_tratados.csv`, utilizando o método `.to_csv()`.

```python
dados.to_csv(caminho_saida, index=False)
```

O parâmetro `index=False` evitou que os índices do DataFrame fossem adicionados como uma coluna extra no arquivo CSV.

O arquivo original foi preservado, e os dados tratados foram salvos separadamente na pasta `dados`.

## 6. Validação dos dados

Após a carga, o arquivo `funcionarios_tratados.csv` foi lido novamente utilizando `pd.read_csv()`.

Foram realizadas três verificações:

**Quantidade de registros e colunas**

```python
dados_validacao.shape
```

Resultado:

```text
(7, 5)
```

O arquivo possui sete registros e cinco colunas.

**Tipos de dados**

```python
dados_validacao.dtypes
```

Resultado:

```text
id           int64
nome           str
cargo          str
setor          str
salario    float64
```

A verificação confirmou que a coluna `salario` foi reconhecida como numérica.

**Verificação de valores ausentes**

```python
dados_validacao.isnull().sum()
```

Resultado:

```text
id         0
nome       0
cargo      0
setor      0
salario    1
```

Foi identificado apenas um valor ausente, correspondente ao salário de João Pedro.

## 7. Resultado final

Ao final do processo, os dados passaram de oito para sete registros, após a remoção da duplicidade.

As principais alterações realizadas foram:

- Padronização dos nomes dos funcionários.
- Padronização dos nomes dos setores.
- Substituição do setor ausente por `"Não informado"`.
- Remoção do registro duplicado de Ana Souza.
- Conversão dos salários para valores numéricos.
- Identificação e preservação do salário inválido como valor ausente.
- Exportação dos dados tratados para um novo arquivo CSV.
- Validação da quantidade de registros, dos tipos de dados e dos valores ausentes.

## 8. Conclusão

A prática permitiu desenvolver um processo ETL completo utilizando Python e Pandas.

Foi possível compreender como extrair dados de um arquivo CSV, identificar inconsistências, realizar transformações e carregar os resultados em um novo arquivo.

Também foi possível perceber a importância da validação após a carga, garantindo que os dados tratados apresentem a estrutura e os resultados esperados.

A atividade proporcionou uma aplicação prática dos conceitos de ETL e uma introdução à manipulação e à qualidade de dados utilizando Python.