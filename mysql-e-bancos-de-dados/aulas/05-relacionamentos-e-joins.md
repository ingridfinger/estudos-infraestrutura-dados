# 🗄️₊˚⊹ Aula 05 - Relacionamentos e JOIN

## 1. Introdução

Em bancos de dados relacionais, as informações são organizadas em tabelas que podem se relacionar entre si.

Essa organização evita a repetição desnecessária de dados e facilita a manutenção e a consulta das informações.

Para conectar registros de tabelas diferentes, utilizamos relacionamentos e operações de junção, conhecidas como `JOIN`.

## 2. Relacionamentos entre tabelas

Um relacionamento define como os registros de uma tabela se associam aos registros de outra.

Existem três tipos principais:

### 2.1 Relacionamento 1:1 (um para um)

Cada registro de uma tabela está relacionado a, no máximo, um registro de outra tabela, e vice-versa.

Exemplo: uma pessoa e seu passaporte.

### 2.2 Relacionamento 1:N (um para muitos)

Um registro de uma tabela pode estar relacionado a vários registros de outra tabela, mas cada registro da segunda tabela pertence a apenas um registro da primeira.

Exemplo: um setor pode possuir vários funcionários, mas cada funcionário pertence a um setor.

### 2.3 Relacionamento N:N (muitos para muitos)

Vários registros de uma tabela podem estar relacionados a vários registros de outra.

Exemplo: alunos e disciplinas. Um aluno pode cursar várias disciplinas, e uma disciplina pode possuir vários alunos.

Para implementar esse relacionamento, normalmente criamos uma terceira tabela, chamada tabela associativa ou intermediária.

## 3. Chaves primárias e estrangeiras

As chaves são fundamentais para estabelecer relacionamentos entre tabelas.

### 3.1 PRIMARY KEY

A `PRIMARY KEY` identifica cada registro de uma tabela de forma única.

Suas principais características são:
- Não permite valores duplicados.
- Não permite valores `NULL`.
- Cada tabela possui apenas uma chave primária, que pode ser composta por uma ou mais colunas.

### 3.2 FOREIGN KEY

A `FOREIGN KEY` (chave estrangeira) estabelece uma ligação entre tabelas.

Ela referencia uma chave primária ou outra chave única de uma tabela relacionada, garantindo a integridade referencial.

Exemplo:

```sql
CREATE TABLE setores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome_setor VARCHAR(100) NOT NULL
);

CREATE TABLE funcionarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    id_setor INT,
    FOREIGN KEY (id_setor) REFERENCES setores(id)
);
```

Nesse exemplo, a coluna `id_setor` da tabela `funcionarios` referencia a coluna `id` da tabela `setores`.

Como um setor pode possuir vários funcionários, a chave estrangeira fica na tabela do lado N do relacionamento.

## 4. JOIN — Combinando tabelas

O `JOIN` permite combinar registros de duas ou mais tabelas com base em uma condição de relacionamento.

No MySQL, os principais tipos são:
- `INNER JOIN`
- `LEFT JOIN`
- `RIGHT JOIN`

Para os exemplos, considere as tabelas `funcionarios` e `setores`, relacionadas pela coluna `id_setor`.

## 5. INNER JOIN — Correspondências entre tabelas

O `INNER JOIN` retorna somente os registros que possuem correspondência nas duas tabelas, de acordo com a condição definida no `ON`.

**Sintaxe:**

```sql
SELECT colunas
FROM tabela1
INNER JOIN tabela2
    ON tabela1.chave = tabela2.chave;
```

Exemplo:

```sql
SELECT
    funcionarios.nome,
    funcionarios.cargo,
    setores.nome_setor
FROM funcionarios
INNER JOIN setores
    ON funcionarios.id_setor = setores.id;
```

Nesse exemplo, são retornados somente os funcionários que possuem um setor correspondente na tabela `setores`.

Registros sem correspondência não aparecem no resultado.

## 6. LEFT JOIN — Preservando todos os registros da tabela esquerda

O `LEFT JOIN` retorna todos os registros da tabela posicionada à esquerda do comando, mesmo quando não existe correspondência na tabela da direita.

Quando não existe correspondência, as colunas da tabela da direita recebem valores `NULL`.

Exemplo:

```sql
SELECT
    f.nome,
    f.cargo,
    s.nome_setor
FROM funcionarios AS f
LEFT JOIN setores AS s
    ON f.id_setor = s.id;
```

Nesse caso, todos os funcionários são retornados, inclusive aqueles que não possuem um setor associado.

## 7. RIGHT JOIN — Preservando todos os registros da tabela direita

O `RIGHT JOIN` funciona de maneira semelhante ao `LEFT JOIN`, mas preserva todos os registros da tabela posicionada à direita do comando.

Quando não existe correspondência, as colunas da tabela da esquerda recebem valores `NULL`.

Exemplo:

```sql
SELECT
    s.nome_setor,
    f.nome AS funcionario
FROM funcionarios AS f
RIGHT JOIN setores AS s
    ON f.id_setor = s.id;
```

Nesse exemplo, todos os setores são retornados, inclusive aqueles que não possuem funcionários associados.

## 8. Diferenças entre os tipos de JOIN

| Tipo | Resultado |
|---|---|
| `INNER JOIN` | Somente registros com correspondência nas duas tabelas |
| `LEFT JOIN` | Todos os registros da tabela esquerda e as correspondências da direita |
| `RIGHT JOIN` | Todos os registros da tabela direita e as correspondências da esquerda |

Uma forma de visualizar:

- `INNER JOIN`: mantém apenas a interseção entre os registros correspondentes.
- `LEFT JOIN`: mantém todos os registros da tabela esquerda.
- `RIGHT JOIN`: mantém todos os registros da tabela direita.

**Importante:** `LEFT JOIN` e `RIGHT JOIN` podem produzir resultados equivalentes quando invertemos a ordem das tabelas e ajustamos o tipo de junção.

## 9. Aliases — Apelidos para tabelas

Os aliases permitem atribuir nomes temporários às tabelas durante uma consulta.

São especialmente úteis quando trabalhamos com várias tabelas, pois deixam o código mais curto e organizado.

Podemos utilizar `AS` para definir um alias.

Exemplo:

```sql
SELECT
    f.nome,
    f.salario,
    s.nome_setor
FROM funcionarios AS f
INNER JOIN setores AS s
    ON f.id_setor = s.id;
```

Nesse exemplo:
- `f` representa a tabela `funcionarios`.
- `s` representa a tabela `setores`.

O uso de aliases facilita a identificação das colunas e evita consultas muito extensas.

## 10. JOIN com funções de agregação

Também podemos combinar `JOIN` com funções de agregação e agrupamentos para realizar análises envolvendo várias tabelas.

Exemplo:

```sql
SELECT
    s.nome_setor,
    SUM(f.salario) AS total_salarios
FROM funcionarios AS f
INNER JOIN setores AS s
    ON f.id_setor = s.id
GROUP BY s.nome_setor;
```

Essa consulta:
1. Combina as tabelas `funcionarios` e `setores`.
2. Agrupa os funcionários pelo nome do setor.
3. Calcula a soma dos salários de cada setor.

Como foi utilizado `INNER JOIN`, funcionários sem setor associado não participam do resultado.

## 11. Resumo

| Conceito | Função |
|---|---|
| Relacionamento 1:1 | Um registro se relaciona com um registro |
| Relacionamento 1:N | Um registro se relaciona com vários registros |
| Relacionamento N:N | Vários registros se relacionam com vários registros |
| `PRIMARY KEY` | Identifica cada registro de forma única |
| `FOREIGN KEY` | Estabelece relacionamento entre tabelas |
| `JOIN` | Combina registros de tabelas diferentes |
| `INNER JOIN` | Retorna somente correspondências |
| `LEFT JOIN` | Preserva todos os registros da tabela esquerda |
| `RIGHT JOIN` | Preserva todos os registros da tabela direita |
| `ON` | Define a condição de junção |
| `AS` | Define aliases para tabelas ou colunas |

Os relacionamentos e os comandos `JOIN` são essenciais para trabalhar com bancos de dados relacionais, permitindo organizar informações em tabelas diferentes e consultar esses dados de maneira integrada.