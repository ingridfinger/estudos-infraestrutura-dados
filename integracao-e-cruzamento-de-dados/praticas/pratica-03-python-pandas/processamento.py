
import pandas as pd

# 1. DEFINIÇÃO DOS CAMINHOS DOS ARQUIVOS

# Caminhos dos arquivos CSV utilizados como fontes de dados.
caminho_funcionarios = "dados/funcionarios.csv"
caminho_setores = "dados/setores.csv"


# 2. CARREGAMENTO DOS DADOS

# Lendo os arquivos CSV e armazenando seus conteúdos
# em DataFrames do Pandas.
funcionarios = pd.read_csv(caminho_funcionarios)
setores = pd.read_csv(caminho_setores)


# 3. EXPLORAÇÃO INICIAL DOS DADOS

# Visualizando os primeiros registros dos funcionários.
print("\n=== DADOS ORIGINAIS DOS FUNCIONÁRIOS ===")
print(funcionarios.head())

# Exibindo informações sobre as colunas, tipos de dados
# e quantidade de valores não nulos.
funcionarios.info()

# Apresentando estatísticas descritivas das colunas numéricas,
# como média, desvio padrão, valores mínimo e máximo.
print("\n=== ESTATÍSTICAS DOS FUNCIONÁRIOS ===")
print(funcionarios.describe())

# Visualizando os dados dos setores.
print("\n=== DADOS DOS SETORES ===")
print(setores.head())

# Verificando a estrutura e os tipos de dados do DataFrame.
setores.info()


# 4. TRATAMENTO E LIMPEZA DOS DADOS

# Padronizando a escrita dos nomes dos funcionários
# e dos cargos, utilizando a formatação de título.
funcionarios["nome"] = funcionarios["nome"].str.title()
funcionarios["cargo"] = funcionarios["cargo"].str.title()

# Convertendo os salários para valores numéricos.
# Valores que não puderem ser convertidos serão substituídos
# por NaN, permitindo identificar dados inválidos ou ausentes.
funcionarios["salario"] = pd.to_numeric(
    funcionarios["salario"],
    errors="coerce"
)

# Conferindo os salários após a conversão.
print("\n=== SALÁRIOS TRATADOS ===")
print(funcionarios[["nome", "salario"]])

# Verificando o tipo de dado da coluna salário.
print("\nTipo da coluna salario:")
print(funcionarios["salario"].dtype)

# Removendo registros duplicados com base nas colunas
# nome, cargo, id_setor e salario.
# Por padrão, a primeira ocorrência é mantida.
funcionarios = funcionarios.drop_duplicates(
    subset=["nome", "cargo", "id_setor", "salario"]
)

# Conferindo os dados após a remoção das duplicidades.
print("\n=== DADOS SEM DUPLICATAS ===")
print(funcionarios)

# Verificando a quantidade de registros restantes.
print("\nQuantidade de registros:", len(funcionarios))


# 5. TRANSFORMAÇÃO DOS DADOS

# Criando uma nova coluna com o salário anual.
# O cálculo considera 12 meses de salário.
# Valores NaN permanecem ausentes após a operação.
funcionarios["salario_anual"] = funcionarios["salario"] * 12

print("\n=== SALÁRIO ANUAL ===")
print(funcionarios[["nome", "salario", "salario_anual"]])

# Filtrando os funcionários que possuem salário
# estritamente maior que R$ 4.500.
funcionarios_acima_media = funcionarios[
    funcionarios["salario"] > 4500
]

print("\n=== FUNCIONÁRIOS COM SALÁRIO ACIMA DE R$ 4.500 ===")
print(funcionarios_acima_media[["nome", "salario"]])

# Ordenando os funcionários pelo salário em ordem decrescente,
# ou seja, do maior salário para o menor.
funcionarios_ordenados = funcionarios.sort_values(
    by="salario",
    ascending=False
)

print("\n=== FUNCIONÁRIOS ORDENADOS POR SALÁRIO ===")
print(funcionarios_ordenados[["nome", "salario"]])


# 6. INTEGRAÇÃO DOS DADOS

# Combinando os DataFrames de funcionários e setores
# utilizando a coluna id_setor como chave de relacionamento.
#
# O parâmetro how="left" mantém todos os funcionários,
# mesmo quando não existe correspondência na tabela de setores.
# Essa operação é equivalente a um LEFT JOIN no SQL.
funcionarios_com_setores = pd.merge(
    funcionarios,
    setores,
    on="id_setor",
    how="left"
)

print("\n=== FUNCIONÁRIOS COM SEUS SETORES ===")
print(funcionarios_com_setores)


# 7. AGRUPAMENTO E GERAÇÃO DE INDICADORES

# Agrupando os funcionários pelo nome do setor e calculando
# indicadores para cada grupo.
indicadores_por_setor = funcionarios_com_setores.groupby(
    "nome_setor"
).agg(
    # size: conta todas as linhas de cada grupo.
    quantidade_funcionarios=("id", "size"),

    # count: conta somente os salários que possuem valores.
    salarios_informados=("salario", "count"),

    # mean: calcula a média salarial.
    media_salarial=("salario", "mean"),

    # max: identifica o maior salário.
    maior_salario=("salario", "max"),

    # min: identifica o menor salário.
    menor_salario=("salario", "min")
).reset_index()

# reset_index() transforma o índice dos grupos novamente
# em uma coluna comum do DataFrame.
print("\n=== INDICADORES POR SETOR ===")
print(indicadores_por_setor)


# 8. EXPORTAÇÃO DOS DADOS

# Exportando o DataFrame de funcionários com seus setores
# para um arquivo CSV.
funcionarios_com_setores.to_csv(
    "dados/funcionarios_processados.csv",
    index=False
)

# Exportando os indicadores agrupados por setor para CSV.
indicadores_por_setor.to_csv(
    "dados/indicadores_por_setor.csv",
    index=False
)

print("\nArquivos CSV exportados com sucesso!")

# Exportando os funcionários processados para Excel.
# A biblioteca OpenPyXL é utilizada pelo Pandas
# para trabalhar com arquivos no formato .xlsx.
funcionarios_com_setores.to_excel(
    "dados/funcionarios_processados.xlsx",
    index=False
)

# Exportando os indicadores por setor para Excel.
indicadores_por_setor.to_excel(
    "dados/indicadores_por_setor.xlsx",
    index=False
)

print("\nArquivos Excel exportados com sucesso!")


# 9. VALIDAÇÃO DOS ARQUIVOS EXPORTADOS

# Reabrindo os arquivos CSV para verificar se os dados
# foram gravados corretamente.
funcionarios_validacao = pd.read_csv(
    "dados/funcionarios_processados.csv"
)

indicadores_validacao = pd.read_csv(
    "dados/indicadores_por_setor.csv"
)

# Conferindo a quantidade de linhas e colunas dos funcionários.
print("\n=== VALIDAÇÃO DOS FUNCIONÁRIOS ===")
print(funcionarios_validacao.shape)

# Verificando a quantidade de valores ausentes por coluna.
print(funcionarios_validacao.isnull().sum())

# Conferindo a estrutura dos indicadores por setor.
print("\n=== VALIDAÇÃO DOS INDICADORES ===")
print(indicadores_validacao.shape)

# Verificando se existem valores ausentes nos indicadores.
print(indicadores_validacao.isnull().sum())
