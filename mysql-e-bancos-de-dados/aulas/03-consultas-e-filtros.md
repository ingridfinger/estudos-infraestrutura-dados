# 🗄️₊˚⊹ Aula 03 - Consultas e filtros

## 1. Introdução

As consultas permitem recuperar informações armazenadas em um banco de dados. No MySQL, utilizamos o comando `SELECT` para consultar registros de uma tabela.

Além de selecionar dados, podemos filtrar, ordenar e limitar os resultados para encontrar exatamente as informações desejadas.

## 2. SELECT — Consultando dados

O comando `SELECT` permite buscar informações em uma tabela.

**Sintaxe:**

```sql
SELECT coluna1, coluna2
FROM nome_tabela;
```

Para selecionar todas as colunas, utilizamos o caractere `*`:

```sql
SELECT *
FROM funcionarios;
```

Também podemos selecionar apenas as colunas desejadas:

```sql
SELECT nome, cargo
FROM funcionarios;
```

## 3. WHERE — Filtrando registros

A cláusula `WHERE` permite definir condições para selecionar somente os registros que atendem a determinados critérios.

**Sintaxe:**

```sql
SELECT coluna
FROM tabela
WHERE condição;
```

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE salario > 3000;
```

Nesse caso, são retornados apenas os funcionários com salário superior a 3000.

### 3.1 Operadores de comparação

| Operador | Significado |
|---|---|
| `=` | Igual |
| `!=` ou `<>` | Diferente |
| `>` | Maior que |
| `<` | Menor que |
| `>=` | Maior ou igual |
| `<=` | Menor ou igual |

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE cargo = 'Estagiaria';
```

### 3.2 Operadores lógicos

Podemos combinar condições utilizando operadores lógicos.

- `AND`: todas as condições precisam ser verdadeiras.
- `OR`: pelo menos uma das condições precisa ser verdadeira.

Exemplo com `AND`:

```sql
SELECT *
FROM funcionarios
WHERE cargo = 'Estagiaria'
AND salario > 2000;
```

Exemplo com `OR`:

```sql
SELECT *
FROM funcionarios
WHERE cargo = 'Estagiaria'
OR salario > 4000;
```

## 4. ORDER BY — Ordenando resultados

A cláusula `ORDER BY` permite organizar os registros de acordo com uma ou mais colunas.

Existem duas formas principais de ordenação:

- `ASC`: ordem crescente (padrão).
- `DESC`: ordem decrescente.

Exemplo:

```sql
SELECT *
FROM funcionarios
ORDER BY salario ASC;
```

Para ordenar do maior salário para o menor:

```sql
SELECT *
FROM funcionarios
ORDER BY salario DESC;
```

Também podemos ordenar por mais de uma coluna:

```sql
SELECT *
FROM funcionarios
ORDER BY setor ASC, salario DESC;
```

Nesse exemplo, os registros são organizados primeiro pelo setor e, dentro de cada setor, pelo salário em ordem decrescente.

## 5. LIMIT — Limitando resultados

A cláusula `LIMIT` define a quantidade máxima de registros retornados por uma consulta.

Exemplo:

```sql
SELECT *
FROM funcionarios
LIMIT 2;
```

Nesse caso, são retornados no máximo dois registros.

Também podemos combinar `ORDER BY` e `LIMIT`:

```sql
SELECT *
FROM funcionarios
ORDER BY salario DESC
LIMIT 1;
```

Essa consulta retorna o funcionário com o maior salário.

## 6. LIKE — Buscando padrões de texto

O operador `LIKE` permite pesquisar valores que correspondem a determinado padrão de texto.

Utilizamos dois caracteres especiais:

- `%`: representa qualquer quantidade de caracteres, inclusive nenhum.
- `_`: representa exatamente um caractere.

Exemplos:

```sql
-- Nomes que começam com a letra A
SELECT *
FROM funcionarios
WHERE nome LIKE 'A%';

-- Nomes que terminam com a letra a
SELECT *
FROM funcionarios
WHERE nome LIKE '%a';

-- Nomes que contêm a palavra Ana
SELECT *
FROM funcionarios
WHERE nome LIKE '%Ana%';

-- Nomes com quatro caracteres
SELECT *
FROM funcionarios
WHERE nome LIKE '____';
```

## 7. IN — Verificando múltiplos valores

O operador `IN` permite verificar se um valor pertence a uma lista de possibilidades.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE cargo IN ('Estagiaria', 'Analista de Dados');
```

Essa consulta retorna os funcionários que possuem qualquer um dos cargos informados.

O `IN` pode simplificar consultas que utilizariam vários operadores `OR`.

## 8. BETWEEN — Consultando intervalos

O operador `BETWEEN` permite selecionar valores dentro de um intervalo.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE salario BETWEEN 2000 AND 5000;
```

A consulta retorna funcionários com salários entre 2000 e 5000.

**Importante:** o `BETWEEN` inclui os dois limites do intervalo.

Portanto, valores iguais a 2000 ou 5000 também serão considerados.

## 9. IS NULL e IS NOT NULL — Verificando valores nulos

No MySQL, `NULL` representa a ausência de um valor conhecido ou informado.

Para verificar valores nulos, não devemos utilizar `= NULL`. É necessário utilizar:

- `IS NULL`: retorna registros em que a coluna não possui valor.
- `IS NOT NULL`: retorna registros em que a coluna possui algum valor.

Exemplo:

```sql
SELECT *
FROM funcionarios
WHERE id_setor IS NULL;
```

Para encontrar funcionários que possuem um setor associado:

```sql
SELECT *
FROM funcionarios
WHERE id_setor IS NOT NULL;
```

**Atenção:** `NULL` não é a mesma coisa que zero (`0`) ou uma string vazia (`''`). São situações diferentes.

## 10. Combinando filtros

Podemos combinar diferentes cláusulas em uma mesma consulta para obter resultados mais específicos.

Exemplo:

```sql
SELECT nome, cargo, salario
FROM funcionarios
WHERE salario >= 2000
AND cargo = 'Estagiaria'
ORDER BY salario DESC
LIMIT 5;
```

Essa consulta:
1. Seleciona as colunas nome, cargo e salário.
2. Filtra funcionários com salário maior ou igual a 2000.
3. Considera somente aqueles com cargo de estagiário.
4. Ordena os resultados pelo salário, do maior para o menor.
5. Limita o resultado a cinco registros.

## 11. Resumo

| Comando ou operador | Função |
|---|---|
| `SELECT` | Consulta dados |
| `WHERE` | Filtra registros |
| `AND` | Exige que todas as condições sejam verdadeiras |
| `OR` | Permite que pelo menos uma condição seja verdadeira |
| `ORDER BY` | Ordena os resultados |
| `ASC` | Ordenação crescente |
| `DESC` | Ordenação decrescente |
| `LIMIT` | Limita a quantidade de resultados |
| `LIKE` | Pesquisa padrões de texto |
| `IN` | Verifica valores dentro de uma lista |
| `BETWEEN` | Filtra valores dentro de um intervalo |
| `IS NULL` | Identifica valores nulos |
| `IS NOT NULL` | Identifica valores não nulos |

As consultas e os filtros são fundamentais para trabalhar com bancos de dados, pois permitem localizar, organizar e analisar informações de maneira eficiente.