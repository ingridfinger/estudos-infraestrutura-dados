# 🗄️₊˚⊹ Aula 08 - Prática: Relacionamentos e JOIN

## 1. Objetivo da prática

Nesta prática, foi desenvolvido um relacionamento entre as tabelas `funcionarios` e `setores`, utilizando chaves estrangeiras e diferentes tipos de `JOIN`.

O objetivo foi compreender como relacionar informações armazenadas em tabelas distintas e consultar esses dados de maneira integrada.

## 2. Criando a tabela de setores

Primeiramente, foi criada a tabela `setores`, responsável por armazenar os setores da empresa.

```sql
CREATE TABLE setores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome_setor VARCHAR(100) NOT NULL UNIQUE
);
```

Foram utilizadas as seguintes configurações:

- `id`: identificador único de cada setor.
- `AUTO_INCREMENT`: gera automaticamente os identificadores.
- `PRIMARY KEY`: define a chave primária.
- `NOT NULL`: impede que o nome do setor seja nulo.
- `UNIQUE`: impede nomes de setores duplicados.

## 3. Inserindo dados na tabela

Em seguida, foram inseridos dois setores:

```sql
INSERT INTO setores (nome_setor)
VALUES
('Inteligencia de Dados'),
('Tecnologia');
```

Para verificar os registros:

```sql
SELECT * FROM setores;
```

Resultado:

| id | nome_setor |
|---|---|
| 1 | Inteligencia de Dados |
| 2 | Tecnologia |

## 4. Adicionando a chave estrangeira

A tabela `funcionarios` já existia. Para estabelecer o relacionamento, foi adicionada a coluna `id_setor`.

```sql
ALTER TABLE funcionarios
ADD COLUMN id_setor INT;
```

Depois, os funcionários foram associados aos seus respectivos setores:

```sql
UPDATE funcionarios
SET id_setor = 1
WHERE setor = 'Inteligencia de Dados';

UPDATE funcionarios
SET id_setor = 2
WHERE setor = 'Tecnologia';
```

Com os identificadores preenchidos, foi criada a chave estrangeira:

```sql
ALTER TABLE funcionarios
ADD CONSTRAINT fk_funcionarios_setores
FOREIGN KEY (id_setor)
REFERENCES setores(id);
```

A chave estrangeira estabelece que os valores de `funcionarios.id_setor` devem corresponder a identificadores existentes em `setores.id`, quando não forem nulos.

### 4.1 Verificando a estrutura da tabela

Para conferir as colunas e suas propriedades:

```sql
DESCRIBE funcionarios;
```

Também foi utilizado:

```sql
SHOW CREATE TABLE funcionarios;
```

O segundo comando permite visualizar a definição completa da tabela, incluindo a restrição de chave estrangeira.

## 5. INNER JOIN

O primeiro teste foi realizado com `INNER JOIN`, que retorna somente os funcionários que possuem correspondência na tabela `setores`.

```sql
SELECT
    funcionarios.nome,
    funcionarios.cargo,
    setores.nome_setor
FROM funcionarios
INNER JOIN setores
    ON funcionarios.id_setor = setores.id;
```

Resultado:

| nome | cargo | nome_setor |
|---|---|---|
| Ana Souza | Analista de Dados | Inteligencia de Dados |
| Mariana Costa | Estagiaria | Inteligencia de Dados |

O resultado apresenta somente os funcionários que possuem um setor correspondente.

## 6. Utilizando aliases

Para deixar a consulta mais organizada, foram utilizados aliases para representar as tabelas.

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
- `f` representa `funcionarios`.
- `s` representa `setores`.

Os aliases permitem escrever consultas mais curtas, principalmente quando existem várias tabelas envolvidas.

## 7. LEFT JOIN

Para testar o comportamento do `LEFT JOIN`, foi inserida uma funcionária sem setor associado.

```sql
INSERT INTO funcionarios (nome, cargo, setor, salario, id_setor)
VALUES ('Beatriz Lima', 'Estagiaria', NULL, 2000.00, NULL);
```

Em seguida, foi executada a consulta:

```sql
SELECT
    f.nome,
    f.cargo,
    s.nome_setor
FROM funcionarios AS f
LEFT JOIN setores AS s
    ON f.id_setor = s.id;
```

Resultado:

| nome | cargo | nome_setor |
|---|---|---|
| Ana Souza | Analista de Dados | Inteligencia de Dados |
| Mariana Costa | Estagiaria | Inteligencia de Dados |
| Beatriz Lima | Estagiaria | NULL |

A funcionária Beatriz aparece mesmo sem possuir um setor associado, pois o `LEFT JOIN` preserva todos os registros da tabela da esquerda (`funcionarios`).

## 8. RIGHT JOIN

Depois, foi utilizado o `RIGHT JOIN` para visualizar todos os setores, inclusive aqueles sem funcionários associados.

```sql
SELECT
    s.nome_setor,
    f.nome AS funcionario
FROM funcionarios AS f
RIGHT JOIN setores AS s
    ON f.id_setor = s.id;
```

Resultado:

| nome_setor | funcionario |
|---|---|
| Inteligencia de Dados | Mariana Costa |
| Inteligencia de Dados | Ana Souza |
| Tecnologia | NULL |

O setor Tecnologia aparece mesmo sem possuir funcionários associados, pois o `RIGHT JOIN` preserva todos os registros da tabela da direita (`setores`).

## 9. Combinando JOIN e funções de agregação

Por último, foi realizada uma consulta combinando `INNER JOIN`, `SUM()` e `GROUP BY`.

```sql
SELECT
    s.nome_setor,
    SUM(f.salario) AS total_salarios
FROM funcionarios AS f
INNER JOIN setores AS s
    ON f.id_setor = s.id
GROUP BY s.nome_setor;
```

Resultado:

| nome_setor | total_salarios |
|---|---:|
| Inteligencia de Dados | 7000.00 |

A consulta agrupa os funcionários por setor e calcula a soma dos salários de cada grupo.

A funcionária Beatriz não aparece no cálculo porque não possui um setor associado e foi utilizado `INNER JOIN`.

## 10. Conclusão

Com a prática, foi possível compreender como criar relacionamentos entre tabelas utilizando chaves primárias e estrangeiras.

Também foram testados os principais tipos de `JOIN`, observando as diferenças entre os resultados de cada consulta.

Por fim, foi realizada uma consulta integrando relacionamentos e funções de agregação, demonstrando como o MySQL permite combinar informações de diferentes tabelas para produzir resultados úteis em análises de dados.