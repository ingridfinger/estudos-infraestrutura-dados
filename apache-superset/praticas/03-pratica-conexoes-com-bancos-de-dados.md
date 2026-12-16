# 📊₊˚⊹ Prática 03 - Conexões com bancos de dados

## 1. Objetivo

Conectar o Apache Superset ao banco de dados MySQL criado anteriormente no Módulo 02, permitindo consultar suas tabelas e disponibilizar os dados para futuras visualizações e dashboards.

Nesta prática, utilizamos o banco `estudos_mysql`, contendo as tabelas `funcionarios` e `setores`.

## 2. Ambiente utilizado

| Componente | Configuração |
|---|---|
| Apache Superset | 6.1.0 |
| MySQL | 8.4.13 |
| Banco de dados | estudos_mysql |
| Container MySQL | mysql-aula04 |
| Porta do MySQL no host | 3307 |
| Driver Python | PyMySQL 1.1.1 |
| Biblioteca de conexão | SQLAlchemy |

O Superset foi executado em containers Docker, utilizando PostgreSQL como banco de metadados e Redis como serviço de cache e mensageria.

O MySQL foi utilizado como banco de dados externo, contendo os dados que seriam consultados pelo Superset.

## 3. Configuração do usuário de leitura no MySQL

Para conectar o Superset ao MySQL, foi criado um usuário específico com permissões somente de leitura.

Criação do usuário:

```sql
CREATE USER 'superset_reader'@'%'
IDENTIFIED BY 'SUA_SENHA_FORTE';
```

Concessão de permissão de leitura no banco:

```sql
GRANT SELECT ON estudos_mysql.*
TO 'superset_reader'@'%';
```

A configuração foi conferida utilizando:

```sql
SHOW GRANTS FOR 'superset_reader'@'%';
```

O usuário recebeu permissão `SELECT` sobre as tabelas do banco `estudos_mysql`, sem permissões de alteração ou exclusão de dados.

## 4. Instalação do driver PyMySQL

Para permitir a comunicação entre o Apache Superset e o MySQL, foi necessário disponibilizar o driver PyMySQL no ambiente Docker do Superset.

No arquivo `requirements-local.txt`, foi adicionada a dependência:

```text
PyMySQL==1.1.1
```

Após a instalação, a versão do pacote foi verificada nos containers:

```powershell
docker exec superset_app python -c "from importlib.metadata import version; print(version('PyMySQL'))"
```

Também foi verificado se o SQLAlchemy conseguia carregar o dialeto:

```powershell
docker exec superset_app python -c "from sqlalchemy.dialects import registry; print(registry.load('mysql.pymysql'))"
```

O resultado confirmou o carregamento de `MySQLDialect_pymysql`.

## 5. Configuração de compatibilidade com MySQLdb

Durante os testes, mesmo com o PyMySQL instalado e a URI utilizando o driver correto, o SQL Lab apresentou o erro:

```text
MySQL Error
mysql error: No module named 'MySQLdb'
```

Para resolver o problema, foi adicionada uma configuração de compatibilidade no arquivo `superset_config.py`, permitindo que o PyMySQL fosse utilizado como substituto do MySQLdb.

As duas linhas adicionadas foram:

```python
import pymysql
pymysql.install_as_MySQLdb()
```

O restante das configurações existentes do Celery foi preservado.

Após salvar o arquivo, os serviços do Superset foram reiniciados:

```powershell
docker compose -f docker-compose-image-tag.yml restart superset superset-worker superset-worker-beat
```

A saúde dos containers foi verificada com:

```powershell
docker compose -f docker-compose-image-tag.yml ps
```

Os serviços `superset_app` e `superset_worker` retornaram ao estado `healthy`.

## 6. Configuração da conexão no Apache Superset

Com o driver instalado e os serviços funcionando, foi criada uma conexão com o MySQL pela interface do Apache Superset.

Caminho utilizado:

**Settings → Database Connections → + Database → Other**

A conexão foi configurada com a seguinte estrutura de URI:

```text
mysql+pymysql://superset_reader:SENHA@host.docker.internal:3307/estudos_mysql
```

Os parâmetros utilizados foram:

- `mysql+pymysql`: dialeto MySQL com driver PyMySQL.
- `superset_reader`: usuário de leitura criado anteriormente.
- `host.docker.internal`: endereço utilizado pelo container para acessar o host.
- `3307`: porta do MySQL disponibilizada no host.
- `estudos_mysql`: banco de dados utilizado na prática.

A senha real foi omitida da documentação.

Após preencher os dados, foi realizado o teste de conexão. A interface apresentou a mensagem **Connection looks good!**, confirmando a comunicação com o MySQL.

## 7. Testes de conexão no SQL Lab

Com a conexão criada, foram realizados testes no SQL Lab para verificar se o Superset conseguia acessar o banco e consultar suas informações.

### 7.1. Identificação do banco selecionado

```sql
SELECT DATABASE();
```

Resultado:

```text
estudos_mysql
```

### 7.2. Listagem das tabelas disponíveis

```sql
SELECT TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_SCHEMA = 'estudos_mysql';
```

Foram identificadas as seguintes tabelas:

- `funcionarios`
- `setores`

### 7.3. Consulta à tabela funcionarios

```sql
SELECT * FROM funcionarios;
```

A consulta retornou os três registros existentes na tabela, demonstrando que o Superset conseguia acessar e ler os dados do MySQL.

### 7.4. Consulta à tabela setores

```sql
SELECT * FROM setores;
```

A consulta retornou os dois registros existentes na tabela, confirmando também o acesso aos dados dos setores.

## 8. Criação dos datasets

Após validar a conexão e as consultas, foram criados os datasets no Apache Superset.

O caminho utilizado foi:

**Data → Datasets → + Dataset**

Foram selecionadas as seguintes configurações:

| Campo | Valor |
|---|---|
| Database | mysql |
| Schema | estudos_mysql |
| Table | funcionarios |

O processo foi repetido para a tabela `setores`.

Ao final, foram criados dois datasets:

- `funcionarios`
- `setores`

### 8.1. Validação das colunas

No dataset `funcionarios`, foram identificadas as seis colunas:

| Coluna |
|---|
| id |
| nome |
| cargo |
| setor |
| salario |
| id_setor |

No dataset `setores`, foram identificadas as duas colunas:

| Coluna |
|---|
| id |
| nome_setor |

A validação confirmou que o Superset reconheceu corretamente a estrutura das duas tabelas.

## 9. Resultados obtidos

Ao final da prática, foi possível:

- Configurar o driver PyMySQL no ambiente Docker.
- Resolver o erro de importação do módulo `MySQLdb` por meio da configuração de compatibilidade.
- Criar uma conexão entre Apache Superset e MySQL.
- Acessar o banco `estudos_mysql`.
- Consultar as tabelas `funcionarios` e `setores`.
- Visualizar os registros armazenados no MySQL.
- Criar e validar os dois datasets no Superset.

A conexão foi estabelecida com sucesso, permitindo utilizar os dados do MySQL no Apache Superset sem duplicar ou migrar as informações.

## 10. Aprendizados

Durante a prática, foi possível compreender como ferramentas de visualização e análise de dados podem acessar bancos externos.

Também foram trabalhados conceitos importantes, como:

- Utilização de drivers para conexão com bancos de dados.
- Integração entre Docker, Python, SQLAlchemy e MySQL.
- Diferença entre banco de metadados e banco de dados de origem.
- Configuração de usuários com permissões específicas.
- Utilização do SQL Lab para executar consultas.
- Criação de datasets como base para a construção de gráficos e dashboards.