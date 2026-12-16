# 📊₊˚⊹ Aula 03 - Conexões com bancos de dados

## 1. Objetivos da aula

Nesta aula, estudamos como o Apache Superset se conecta a bancos de dados externos para consultar informações e utilizá-las em análises, gráficos e dashboards.

Ao final, devemos compreender:

- Como funciona a conexão entre o Superset e bancos externos.
- A diferença entre banco de metadados e banco de origem.
- O papel dos drivers e do SQLAlchemy.
- A estrutura de uma URI de conexão.
- Como funcionam as conexões em ambientes Docker.
- Os principais cuidados de segurança ao configurar conexões.

## 2. Como o Superset acessa os dados?

O Apache Superset é uma ferramenta de Business Intelligence (BI) que permite explorar dados, executar consultas SQL e construir visualizações.

Ele não precisa armazenar todos os dados utilizados nas análises. Em vez disso, conecta-se a bancos de dados externos, consulta as informações e utiliza os resultados para construir gráficos e dashboards.

Exemplo de fluxo:

```text
Banco de dados externo (MySQL)
          |
          v
      Conexão
   (Driver + SQLAlchemy)
          |
          v
   Apache Superset
          |
          v
 Consultas, gráficos
    e dashboards
```

O Superset atua como uma camada de análise e visualização, permitindo trabalhar com informações armazenadas em diferentes bancos de dados.

## 3. Banco de metadados e banco de origem

Uma distinção fundamental no Apache Superset é compreender a diferença entre o banco de metadados e os bancos de origem.

### 3.1. Banco de metadados

É utilizado pelo próprio Superset para armazenar informações necessárias ao funcionamento da aplicação.

Entre essas informações estão:

- Usuários e configurações.
- Dashboards e gráficos.
- Datasets e consultas salvas.
- Configurações de conexões.
- Outros objetos internos da aplicação.

### 3.2. Banco de origem

É o banco de dados que fornece as informações utilizadas nas análises.

Pode conter, por exemplo:

- Dados de funcionários.
- Informações financeiras.
- Registros de programas sociais.
- Dados de atendimento.
- Informações operacionais.

### 3.3. Exemplo do nosso ambiente

No ambiente de estudos, temos a seguinte organização:

| Banco de dados | Função |
|---|---|
| PostgreSQL | Banco de metadados do Superset. |
| MySQL | Fonte externa de dados que será utilizada nas análises. |

O PostgreSQL continua responsável pelas informações internas do Superset. O MySQL será conectado separadamente para fornecer dados às consultas e visualizações.

**Importante:** conectar um banco externo ao Superset não significa substituir o banco de metadados da aplicação.

## 4. Drivers de conexão

Um driver é um componente que permite que uma aplicação se comunique com determinado banco de dados.

O Superset utiliza o SQLAlchemy para gerenciar conexões com diferentes sistemas de bancos de dados. Para estabelecer essas conexões, é necessário disponibilizar um driver compatível.

Exemplos:

| Banco de dados | Drivers Python |
|---|---|
| MySQL | PyMySQL ou mysqlclient |
| PostgreSQL | psycopg2 ou psycopg |
| SQLite | sqlite3 (integrado ao Python) |

Por exemplo, para conectar o Superset a um banco MySQL, podemos utilizar o driver PyMySQL.

### 4.1. Importância da instalação do driver

Ter o banco de dados instalado e funcionando não garante que o Superset consiga acessá-lo.

O driver necessário também precisa estar instalado no ambiente Python em que o Superset executa.

Em instalações com Docker, isso normalmente exige disponibilizar a dependência na imagem ou utilizar um mecanismo de instalação de dependências compatível com a versão e a configuração do Superset.

**Observação:** a presença de um driver para PostgreSQL não significa que o driver para MySQL também esteja disponível.

## 5. SQLAlchemy

O SQLAlchemy é uma biblioteca Python utilizada para facilitar a comunicação com bancos de dados.

Ele oferece uma camada padronizada para trabalhar com diferentes sistemas de gerenciamento de bancos de dados.

No Apache Superset, o SQLAlchemy é utilizado para:

- Gerenciar conexões com bancos de dados.
- Executar consultas SQL.
- Interagir com diferentes mecanismos de armazenamento.
- Padronizar parte da comunicação com os bancos.

Dessa forma, o Superset consegue trabalhar com diferentes bancos por meio de uma estrutura comum, desde que exista suporte e um driver compatível.

## 6. URI de conexão

URI significa *Uniform Resource Identifier*.

No contexto do Superset, uma URI de conexão descreve as informações necessárias para estabelecer uma comunicação com um banco de dados.

### 6.1. Estrutura geral

Exemplo de URI para MySQL utilizando PyMySQL:

```text
mysql+pymysql://usuario:senha@host:porta/nome_do_banco
```

Cada parte representa uma informação:

| Elemento | Significado |
|---|---|
| `mysql` | Tipo de banco de dados. |
| `pymysql` | Driver utilizado. |
| `usuario` | Usuário de autenticação. |
| `senha` | Senha do usuário. |
| `host` | Endereço do servidor do banco. |
| `porta` | Porta de comunicação. |
| `nome_do_banco` | Banco de dados que será acessado. |

### 6.2. Exemplo fictício

```text
mysql+pymysql://analista:senha123@localhost:3306/empresa
```

Essa URI representa uma conexão com um banco MySQL chamado `empresa`.

O exemplo é apenas ilustrativo e não deve ser utilizado com credenciais reais.

### 6.3. Caracteres especiais

Quando a senha contém caracteres especiais, como `@`, `/`, `:` ou `#`, pode ser necessário realizar o *URL encoding* desses caracteres para que a URI seja interpretada corretamente.

Também é possível utilizar mecanismos de configuração que evitem inserir credenciais diretamente em arquivos ou comandos.

**Atenção:** URIs podem conter informações sensíveis. Não devem ser publicadas em repositórios Git ou compartilhadas sem proteção.

## 7. Conexões em ambientes Docker

Quando o Superset e o banco de dados estão em containers diferentes, é necessário compreender como funciona a comunicação pela rede Docker.

### 7.1. O significado de localhost

Dentro de um container, `localhost` representa o próprio container.

Portanto, quando o Superset tenta acessar `localhost`, ele procura um serviço dentro do próprio container, e não necessariamente no computador host ou em outro container.

### 7.2. Acesso ao computador host

No Docker Desktop para Windows, podemos utilizar:

```text
host.docker.internal
```

Esse endereço permite que um container acesse serviços disponibilizados no computador host.

No nosso ambiente, o MySQL está publicado na porta `3307` do computador, redirecionada para a porta `3306` do container MySQL.

Assim, uma possibilidade de conexão a partir do container do Superset é utilizar:

```text
mysql+pymysql://usuario:senha@host.docker.internal:3307/estudos_mysql
```

O exemplo utiliza credenciais fictícias.

### 7.3. Comunicação entre containers

Outra possibilidade é utilizar uma rede Docker compartilhada entre os serviços.

Quando os containers estão conectados à mesma rede Docker, um serviço pode acessar outro utilizando o nome do serviço ou um nome de rede válido como endereço, além da porta interna do serviço.

Por exemplo:

```text
mysql+pymysql://usuario:senha@mysql:3306/estudos_mysql
```

Nesse exemplo, `mysql` representa o nome do serviço ou endereço resolvível na rede Docker.

A escolha do endereço depende de como os containers e suas redes foram configurados.

**Importante:** a porta publicada no computador host e a porta utilizada na comunicação interna entre containers podem ser diferentes.

## 8. Cuidados de segurança

A configuração de conexões envolve credenciais e permissões de acesso aos dados. Por isso, alguns cuidados são fundamentais:

- Não compartilhar senhas ou credenciais.
- Não publicar URIs com informações sensíveis no GitHub.
- Evitar armazenar senhas diretamente em arquivos versionados.
- Utilizar usuários com permissões adequadas à finalidade da conexão.
- Evitar conceder privilégios administrativos desnecessários.
- Utilizar conexões criptografadas quando disponíveis e necessárias.
- Proteger arquivos de configuração e variáveis de ambiente.

Em ambientes de produção, esses cuidados são ainda mais importantes, especialmente quando existem dados pessoais ou informações institucionais.

## 9. Resumo dos conceitos

| Conceito | Descrição |
|---|---|
| Banco de metadados | Armazena informações internas do Superset. |
| Banco de origem | Fornece os dados utilizados nas análises. |
| Driver | Permite a comunicação entre a aplicação e o banco. |
| SQLAlchemy | Biblioteca utilizada para gerenciar conexões e interações com bancos. |
| URI | Identifica os parâmetros necessários para estabelecer uma conexão. |
| localhost | Dentro de um container, representa o próprio container. |
| host.docker.internal | Permite acessar serviços do computador host pelo Docker Desktop. |

## 10. Aplicação no ambiente de estudos

Durante esta etapa, identificamos como os componentes do nosso ambiente se relacionam:

- O PostgreSQL permanece como banco de metadados do Superset.
- O MySQL será utilizado como fonte externa de dados.
- O driver compatível deverá estar disponível no ambiente do Superset.
- A conexão deverá considerar a rede Docker e as portas configuradas.
- As credenciais deverão ser protegidas e não publicadas no GitHub.

Na próxima etapa prática, vamos configurar a conexão entre o Apache Superset e o MySQL utilizado nas aulas anteriores, verificando se a aplicação consegue acessar o banco `estudos_mysql`.

---
