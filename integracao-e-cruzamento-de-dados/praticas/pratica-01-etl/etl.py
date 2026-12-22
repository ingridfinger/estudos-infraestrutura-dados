# Importa a biblioteca Pandas, utilizada para manipulação e análise de dados.
import pandas as pd


# ETAPA 1: EXTRACT (EXTRAÇÃO)

# Define o caminho do arquivo CSV que contém os dados dos funcionários.
caminho_arquivo = "dados/funcionarios.csv"

# Lê o arquivo CSV e armazena os dados em um DataFrame.
dados = pd.read_csv(caminho_arquivo)

# Exibe os dados extraídos para verificar se a leitura foi realizada corretamente.
print("Dados extraídos:")
print(dados)


# ETAPA 2: TRANSFORM (TRANSFORMAÇÃO)

# Padroniza os nomes dos funcionários.
# Cada palavra começa com letra maiúscula e as demais ficam minúsculas.
dados["nome"] = dados["nome"].str.title()

# Padroniza os nomes dos setores.
dados["setor"] = dados["setor"].str.title()

# Substitui os valores ausentes da coluna setor por "Não informado".
dados["setor"] = dados["setor"].fillna("Não informado")

# Remove registros duplicados, desconsiderando a coluna id na comparação.
dados = dados.drop_duplicates(
    subset=["nome", "cargo", "setor", "salario"]
)

# Converte os valores da coluna salario para o formato numérico.
# Valores inválidos são convertidos para NaN.
dados["salario"] = pd.to_numeric(
    dados["salario"], errors="coerce"
)

# Exibe os dados após as transformações.
print("\nDados após a padronização, tratamento e remoção de duplicatas:")
print(dados)


# ETAPA 3: LOAD (CARGA)

# Define o caminho do arquivo que receberá os dados tratados.
caminho_saida = "dados/funcionarios_tratados.csv"

# Salva os dados tratados em um novo arquivo CSV.
dados.to_csv(caminho_saida, index=False)

# Exibe uma mensagem confirmando a conclusão do processo.
print("\nProcesso ETL concluído!")
print(f"Dados tratados salvos em: {caminho_saida}")


# ETAPA 4: VALIDACAO DOS DADOS

# Lê novamente o arquivo CSV gerado.
dados_validacao = pd.read_csv(caminho_saida)

# Verifica a quantidade de linhas e colunas.
print("\nQuantidade de registros e colunas:")
print(dados_validacao.shape)

# Exibe os tipos de dados de cada coluna.
print("\nTipos de dados:")
print(dados_validacao.dtypes)

# Verifica a quantidade de valores ausentes em cada coluna.
print("\nValores ausentes por coluna:")
print(dados_validacao.isnull().sum())