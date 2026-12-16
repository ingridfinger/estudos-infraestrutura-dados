# 🛡️₊˚⊹ Prática 02 - Simulando variáveis de ambiente

> 🌷 Criando configurações fictícias para diferentes ambientes e protegendo credenciais com Git.

---

## 1. Objetivo da prática

Nesta atividade, simulamos a organização de variáveis de ambiente para três ambientes de execução:

- **Desenvolvimento (DEV):** utilizado durante a implementação e os testes iniciais.
- **Homologação (HML):** utilizado para validar o sistema em condições próximas às de produção.
- **Produção (PRD):** ambiente em que o sistema fica disponível para utilização real.

Também configuramos o Git para permitir o compartilhamento de um arquivo de exemplo, sem publicar os arquivos locais que contêm configurações específicas e possíveis credenciais.

O objetivo é compreender como organizar configurações por ambiente e evitar a exposição de informações sensíveis em repositórios.

## 2. Estrutura do projeto

Criamos a pasta `pratica-02-variaveis-ambiente` com os seguintes arquivos:

```text
pratica-02-variaveis-ambiente/
├── .env.example
├── .gitignore
├── .env.dev
├── .env.hml
└── .env.prd
```

Cada arquivo possui uma finalidade:

| Arquivo | Finalidade |
|---|---|
| `.env.example` | Modelo compartilhável com as variáveis necessárias. |
| `.gitignore` | Define quais arquivos não devem ser versionados. |
| `.env.dev` | Configurações do ambiente de desenvolvimento. |
| `.env.hml` | Configurações do ambiente de homologação. |
| `.env.prd` | Configurações do ambiente de produção. |

Os arquivos `.env.dev`, `.env.hml` e `.env.prd` são mantidos localmente e não devem ser publicados no repositório.

## 3. Criando o modelo de configuração

Criamos o arquivo `.env.example` para documentar as variáveis necessárias para executar o projeto:

```env
APP_ENV=development
APP_DEBUG=true

DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=vale_renda_dev
DB_USERNAME=usuario_dev
DB_PASSWORD=NAO_CONFIGURADA
```

Esse arquivo funciona como um modelo para orientar a criação das configurações locais.

Ele permite que outras pessoas entendam quais variáveis precisam ser definidas, sem compartilhar senhas ou credenciais reais.

### 3.1. Entendendo as variáveis

| Variável | Finalidade |
|---|---|
| `APP_ENV` | Identifica o ambiente em que a aplicação está sendo executada. |
| `APP_DEBUG` | Controla a exibição de informações detalhadas de depuração. |
| `DB_HOST` | Informa o endereço do servidor do banco de dados. |
| `DB_PORT` | Define a porta utilizada na conexão. |
| `DB_DATABASE` | Identifica o banco de dados utilizado. |
| `DB_USERNAME` | Define o usuário de conexão. |
| `DB_PASSWORD` | Armazena a senha utilizada na autenticação. |

**Atenção:** o `.env.example` não configura automaticamente a aplicação. Ele apenas documenta as variáveis esperadas. Para utilizá-las, a aplicação precisa carregar os valores de um arquivo de configuração ou recebê-los pelo ambiente de execução.

## 4. Configurando o .gitignore

Criamos o arquivo `.gitignore` com as seguintes regras:

```gitignore
.env
.env.*
!.env.example
```

O `.gitignore` informa ao Git quais arquivos e diretórios devem ser ignorados durante o acompanhamento de alterações.

### 4.1. Entendendo as regras

| Regra | Função |
|---|---|
| `.env` | Ignora um arquivo chamado `.env`. |
| `.env.*` | Ignora arquivos que começam com `.env.`. |
| `!.env.example` | Cria uma exceção para permitir que `.env.example` seja versionado. |

O caractere `!` é utilizado para negar uma regra de exclusão, permitindo que um arquivo específico seja incluído mesmo quando corresponde a uma regra anterior.

Dessa forma, conseguimos ignorar os arquivos de configuração locais e manter o modelo disponível no GitHub.

### 4.2. Uma observação importante sobre o Git

O `.gitignore` funciona para arquivos que ainda não estão sendo rastreados pelo Git.

Se um arquivo já tiver sido adicionado ao repositório e estiver sendo versionado, incluí-lo no `.gitignore` não fará com que ele deixe de ser acompanhado automaticamente.

Nesse caso, é necessário removê-lo do índice do Git, preservando o arquivo local, utilizando:

```bash
git rm --cached nome-do-arquivo
```

Se uma credencial real já tiver sido publicada, também é necessário revogá-la ou substituí-la. Apenas remover o arquivo do repositório não garante que a informação tenha deixado de estar acessível.

## 5. Criando as configurações dos ambientes

Criamos três arquivos com valores fictícios para representar as configurações independentes de cada ambiente.

### 5.1. Desenvolvimento — `.env.dev`

```env
APP_ENV=development
APP_DEBUG=true

DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=vale_renda_dev
DB_USERNAME=usuario_dev
DB_PASSWORD=senha_ficticia_dev
```

No ambiente de desenvolvimento:

- A aplicação utiliza configurações locais.
- O modo de depuração está habilitado.
- A conexão aponta para o banco `vale_renda_dev`.

### 5.2. Homologação — `.env.hml`

```env
APP_ENV=homologation
APP_DEBUG=false

DB_HOST=servidor-hml
DB_PORT=3306
DB_DATABASE=vale_renda_hml
DB_USERNAME=usuario_hml
DB_PASSWORD=senha_ficticia_hml
```

No ambiente de homologação:

- A aplicação utiliza um servidor destinado à validação.
- O modo de depuração está desabilitado.
- A conexão aponta para o banco `vale_renda_hml`.

### 5.3. Produção — `.env.prd`

```env
APP_ENV=production
APP_DEBUG=false

DB_HOST=servidor-prd
DB_PORT=3306
DB_DATABASE=vale_renda_prod
DB_USERNAME=usuario_prd
DB_PASSWORD=senha_ficticia_prd
```

No ambiente de produção:

- A aplicação utiliza o servidor destinado à execução real.
- O modo de depuração permanece desabilitado.
- A conexão aponta para o banco `vale_renda_prod`.

### 5.4. Comparando os ambientes

| Configuração | DEV | HML | PRD |
|---|---|---|---|
| `APP_ENV` | development | homologation | production |
| `APP_DEBUG` | true | false | false |
| `DB_HOST` | localhost | servidor-hml | servidor-prd |
| `DB_DATABASE` | vale_renda_dev | vale_renda_hml | vale_renda_prod |
| `DB_USERNAME` | usuario_dev | usuario_hml | usuario_prd |

A separação evita que um ambiente utilize acidentalmente os recursos de outro.

Por exemplo, durante um teste, a aplicação de desenvolvimento não deve realizar alterações diretamente no banco de produção.

**Observação:** os nomes dos arquivos e os valores utilizados são fictícios. A aplicação precisa ser configurada para carregar o arquivo correspondente ao ambiente desejado. A simples criação dos arquivos não faz com que o PHP selecione automaticamente um deles.

## 6. Verificando os arquivos ignorados

Depois de criar os arquivos, verificamos se o Git estava reconhecendo corretamente as regras do `.gitignore`.

Para isso, executamos:

```powershell
git status --short --ignored --untracked-files=all
```

Esse comando permite visualizar o estado dos arquivos, incluindo aqueles que estão sendo ignorados.

O resultado confirmou que:

- `.env.example` estava disponível para versionamento.
- `.gitignore` estava disponível para versionamento.
- `.env.dev`, `.env.hml` e `.env.prd` estavam sendo ignorados.

### 6.1. Identificando a regra responsável

Depois, utilizamos o comando:

```powershell
git check-ignore -v `
  ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.env.dev `
  ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.env.hml `
  ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.env.prd
```

O comando `git check-ignore -v` permite identificar qual regra do `.gitignore` está fazendo determinado arquivo ser ignorado.

A opção `-v` significa *verbose* (detalhado), exibindo informações como:

- O arquivo `.gitignore` responsável.
- A linha em que a regra está localizada.
- A regra que corresponde ao arquivo analisado.

Na nossa prática, o comando identificou a regra `.env.*`, localizada na segunda linha do `.gitignore`, como responsável por ignorar os três arquivos.

## 7. Versionando os arquivos

Depois de confirmar que as regras estavam funcionando, adicionamos somente os arquivos que poderiam ser compartilhados.

Utilizamos:

```powershell
git add ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.env.example
git add ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.gitignore
```

Dessa forma, apenas o modelo de configuração e as regras de exclusão foram adicionados à área de preparação (*staging area*).

Em seguida, realizamos o commit:

```powershell
git commit -m "docs: inicia prática de variáveis de ambiente"
```

Por fim, enviamos as alterações ao GitHub:

```powershell
git push
```

A publicação foi concluída com sucesso, mantendo os arquivos de configuração locais fora do repositório.

## 8. O que aprendemos?

Durante a prática, trabalhamos conceitos importantes sobre organização de configurações e segurança no Git:

- Cada ambiente pode possuir configurações próprias.
- `APP_ENV` identifica o ambiente de execução.
- `APP_DEBUG` deve permanecer desabilitado em produção.
- `DB_HOST` e `DB_DATABASE` indicam a conexão com o banco correspondente.
- `.env.example` documenta as variáveis necessárias sem armazenar credenciais reais.
- `.gitignore` define quais arquivos locais não devem ser acompanhados pelo Git.
- O caractere `!` permite criar exceções nas regras de exclusão.
- `git status --short --ignored --untracked-files=all` permite verificar os arquivos ignorados.
- `git check-ignore -v` identifica qual regra está ignorando determinado arquivo.
- Arquivos de configuração com credenciais não devem ser publicados no GitHub.
- O `.gitignore` não deixa de rastrear arquivos que já foram adicionados ao repositório.

## 9. Conclusão da prática

A prática demonstrou como organizar variáveis de ambiente para diferentes etapas de execução de uma aplicação, mantendo as configurações separadas e evitando o compartilhamento de credenciais.

Também aprendemos a utilizar o `.gitignore` para proteger arquivos locais e o `.env.example` para documentar as configurações necessárias para outras pessoas que trabalham no projeto.

Essa organização é importante para manter a segurança, facilitar a colaboração entre desenvolvedores e reduzir o risco de utilizar configurações incorretas em ambientes como homologação e produção.