# Prática 03 — Processamento e Integração de Dados com Pandas 🎀

## 1. Objetivo da prática

O objetivo desta prática foi desenvolver um processo de processamento e integração de dados utilizando Python e a biblioteca Pandas.

Foram utilizados dois arquivos CSV como fontes de dados: um contendo informações de funcionários e outro contendo informações dos setores da organização.

Durante a prática, foram realizadas as seguintes atividades:

- Carregamento e exploração dos arquivos CSV.
- Padronização e limpeza dos dados.
- Conversão de valores para tipos adequados.
- Remoção de registros duplicados.
- Criação de novas colunas e filtragem de registros.
- Ordenação dos dados.
- Integração entre diferentes DataFrames.
- Agrupamento e geração de indicadores.
- Exportação dos resultados para CSV e Excel.
- Validação dos arquivos exportados.

## 2. Ambiente utilizado

- **Linguagem:** Python
- **Biblioteca principal:** Pandas
- **Biblioteca para exportação Excel:** OpenPyXL
- **Editor:** Visual Studio Code
- **Fontes de dados:** arquivos CSV

### Instalação das bibliotecas

Para instalar o Pandas, foi utilizado o comando:

```bash
python -m pip install pandas
```

Para permitir a exportação dos dados para arquivos Excel (`.xlsx`), também foi instalada a biblioteca OpenPyXL:

```bash
python -m pip install openpyxl
```

## 3. Estrutura dos arquivos

A prática foi organizada da seguinte maneira:

```text
pratica-03-python-pandas/
├── dados/
│   ├── funcionarios.csv
│   ├── setores.csv
│   ├── funcionarios_processados.csv
│   ├── indicadores_por_setor.csv
│   ├── funcionarios_processados.xlsx
│   └── indicadores_por_setor.xlsx
└── processamento.py
```

Os arquivos `funcionarios.csv` e `setores.csv` representam as fontes originais dos dados.

Os demais arquivos são resultados gerados pelo processamento realizado no script `processamento.py`.