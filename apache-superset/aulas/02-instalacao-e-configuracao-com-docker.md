# 📊₊˚⊹ Aula 02 - Instalação e configuração com Docker

## 1. Introdução

O Docker é uma plataforma que permite executar aplicações em ambientes isolados chamados containers. Ele facilita a instalação, configuração e execução de aplicações, evitando a necessidade de instalar manualmente todas as dependências diretamente no sistema operacional.

Nesta aula, foram estudados os conceitos fundamentais do Docker e sua importância para executar o Apache Superset.

## 2. Conceitos fundamentais do Docker

### 2.1 Docker

O Docker é uma plataforma utilizada para criar, executar e gerenciar containers.

Ele permite que aplicações sejam executadas em ambientes padronizados e isolados, facilitando sua utilização em diferentes computadores e ambientes.

### 2.2 Imagens

Uma imagem Docker é um pacote que contém a aplicação e os elementos necessários para sua execução.

As imagens servem como base para a criação dos containers.

### 2.3 Containers

Um container é um ambiente isolado criado a partir de uma imagem Docker, no qual uma aplicação é executada.

Diferentemente de uma imagem, que funciona como um modelo, o container representa a aplicação em execução.

### 2.4 Portas

As portas permitem a comunicação entre aplicações e serviços.

No Docker, é possível mapear uma porta do container para uma porta do computador, permitindo acessar a aplicação externamente.

Por exemplo:

`http://localhost:8088`

Nesse endereço, a porta 8088 poderá ser utilizada para acessar a interface do Apache Superset, conforme a configuração do ambiente.

### 2.5 Volumes

Os volumes permitem armazenar dados de maneira persistente, independentemente do ciclo de vida dos containers.

Isso significa que os dados podem continuar disponíveis mesmo quando um container é removido e criado novamente, desde que o volume seja preservado e reutilizado corretamente.

## 3. Docker Compose

O Docker Compose é uma ferramenta que permite definir e gerenciar aplicações compostas por um ou vários containers.

Sua configuração normalmente é realizada por meio de arquivos como:

- `compose.yaml`
- `docker-compose.yml`

Esses arquivos permitem definir serviços, imagens, portas, volumes, redes e outras configurações necessárias para executar uma aplicação.

Com o Docker Compose, é possível iniciar e gerenciar vários serviços de maneira organizada.

## 4. Utilização do Docker com Apache Superset

O Apache Superset pode ser executado utilizando Docker, facilitando sua instalação e configuração.

Um ambiente pode possuir diferentes serviços, como:

- **Apache Superset:** aplicação responsável pela análise e visualização dos dados.
- **Banco de metadados:** armazena informações internas do Superset, como usuários, conexões, configurações e dashboards.

O Docker Compose permite organizar esses serviços em uma configuração conjunta.

## 5. Relação com o MySQL

O Apache Superset pode se conectar a bancos de dados externos, como o MySQL, para consultar e visualizar informações.

Neste ambiente de estudos, já existe um container MySQL chamado `mysql-aula04`, que utiliza a imagem `mysql:8.4`.

O banco de dados utilizado é o `estudos_mysql`.

Esse container será preservado durante a instalação do Apache Superset, pois já contém as estruturas e os dados desenvolvidos nas aulas anteriores.

Para que o Superset consiga acessar o MySQL, será necessário configurar adequadamente a comunicação entre os containers.

## 6. Importância do Docker no ambiente profissional

O Docker oferece benefícios importantes para o desenvolvimento e a manutenção de aplicações:

- **Padronização:** permite utilizar configurações semelhantes em diferentes ambientes.
- **Isolamento:** mantém aplicações e suas dependências separadas.
- **Portabilidade:** facilita a reprodução de ambientes em diferentes computadores.
- **Organização:** permite gerenciar aplicações e serviços por meio de containers.
- **Persistência:** possibilita preservar dados utilizando volumes.

No contexto da SEAD, essas características podem facilitar a implantação, manutenção e experimentação de ferramentas de análise de dados, como o Apache Superset.

## 7. Conclusão

O Docker é uma ferramenta importante para executar e gerenciar aplicações em ambientes isolados.

Compreender conceitos como imagens, containers, portas, volumes e Docker Compose é fundamental para realizar a instalação do Apache Superset e preparar sua integração com o MySQL.

Nas próximas etapas, esses conhecimentos serão aplicados na configuração prática do ambiente.

## 8. Referências

- [Documentação oficial do Docker](https://docs.docker.com/)
- [Documentação do Docker Compose](https://docs.docker.com/compose/)
- [Documentação oficial do Apache Superset](https://superset.apache.org/docs/intro)