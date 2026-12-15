# 📊₊˚⊹ Prática 08 — Filtros e Interatividade

## 1. Objetivo

Criar e configurar um filtro global no dashboard **Indicadores de Funcionários**, utilizando a coluna `setor` do dataset `funcionarios`, e verificar como a seleção dos valores interfere nos gráficos.

## 2. Acesso à configuração dos filtros

1. Abrir o dashboard **Indicadores de Funcionários**.
2. Entrar no modo de edição por meio de **Edit dashboard**.
3. Acessar **Settings**.
4. Selecionar **Add or edit filters and controls**.

Na área **Filters and controls**, foi possível visualizar que ainda não havia filtros globais adicionados.

## 3. Criação do filtro global

Foi criado um filtro com as seguintes configurações:

| Configuração | Valor |
|---|---|
| Filter name | Setor |
| Filter Type | Value |
| Dataset | funcionarios |
| Column | setor |

### Filter Configuration

- **Pre-filter available values:** desativado.

### Filter Settings

- **Allow creation of new values:** desativado.
- **Can select multiple values:** ativado.

As demais opções foram mantidas sem alterações.

Após configurar o filtro, a configuração foi salva.

## 4. Testes realizados

O filtro **Setor** foi exibido no dashboard com dois valores disponíveis:

- `NULL`: representa funcionários sem setor cadastrado.
- `Inteligencia de Dados`: representa funcionários vinculados a esse setor.

Foram realizados os seguintes testes:

| Teste | Resultado esperado | Resultado observado |
|---|---|---|
| Selecionar `Inteligencia de Dados` | Exibir os funcionários desse setor. | Funcionou corretamente. |
| Selecionar `NULL` | Exibir os funcionários sem setor cadastrado. | Funcionou corretamente. |
| Selecionar os dois valores | Exibir os funcionários dos dois grupos. | Funcionou corretamente. |
| Limpar a seleção | Remover a restrição do filtro e voltar à visualização completa. | Funcionou corretamente. |

## 5. Resultado da prática

O filtro global `Setor` foi criado e testado com sucesso no dashboard **Indicadores de Funcionários**.

Foi possível verificar que:

- O filtro permite restringir os dados apresentados nos gráficos.
- A seleção de valores atualiza as visualizações do dashboard.
- É possível selecionar múltiplos valores simultaneamente.
- Registros com valores `NULL` também podem ser utilizados no filtro.
- Ao limpar a seleção, a visualização retorna aos dados sem essa restrição.

**Conclusão:** a prática demonstrou o funcionamento de filtros globais no Apache Superset e sua aplicação para tornar dashboards mais interativos e permitir a exploração dos dados por diferentes critérios.