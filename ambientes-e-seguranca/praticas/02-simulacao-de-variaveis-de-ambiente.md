# 🛡️₊˚⊹ Prática 02 — Simulando variáveis de ambiente

> 🌷 Criando configurações fictícias para diferentes ambientes e protegendo credenciais com Git.

---

## 🩷 1. Objetivo da prática

Nesta atividade, simulamos a organização de variáveis de ambiente para três ambientes de execução:

- Desenvolvimento (DEV);
- Homologação (HML);
- Produção (PRD).

Também configuramos o Git para permitir o compartilhamento de um arquivo de exemplo, sem publicar os arquivos locais de configuração.

## 📂 2. Estrutura do projeto

Criamos a pasta `pratica-02-variaveis-ambiente` com os seguintes arquivos:

```text
pratica-02-variaveis-ambiente/
├── .env.example
├── .gitignore
├── .env.dev
├── .env.hml
└── .env.prd
```

## 🧩 3. Criando o modelo de configuração

Criamos o arquivo `.env.example` para documentar as variáveis necessárias:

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

## ⚙️ 4. Configurando o .gitignore

Criamos o arquivo `.gitignore` com as seguintes regras:

```gitignore
.env
.env.*
!.env.example
```

As regras têm as seguintes funções:

- `.env`: ignora um arquivo chamado `.env`;
- `.env.*`: ignora arquivos que começam com `.env.`;
- `!.env.example`: cria uma exceção para permitir que o modelo seja versionado.

## 🌸 5. Criando as configurações dos ambientes

Criamos três arquivos com valores fictícios.

### Desenvolvimento — .env.dev

```env
APP_ENV=development
APP_DEBUG=true

DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=vale_renda_dev
DB_USERNAME=usuario_dev
DB_PASSWORD=senha_ficticia_dev
```

### Homologação — .env.hml

```env
APP_ENV=homologation
APP_DEBUG=false

DB_HOST=servidor-hml
DB_PORT=3306
DB_DATABASE=vale_renda_hml
DB_USERNAME=usuario_hml
DB_PASSWORD=senha_ficticia_hml
```

### Produção — .env.prd

```env
APP_ENV=production
APP_DEBUG=false

DB_HOST=servidor-prd
DB_PORT=3306
DB_DATABASE=vale_renda_prod
DB_USERNAME=usuario_prd
DB_PASSWORD=senha_ficticia_prd
```

Os arquivos representam configurações independentes para cada ambiente. Os valores utilizados são apenas exemplos e não correspondem a credenciais reais.

## 🔎 6. Verificando os arquivos ignorados

Para conferir quais arquivos estavam sendo ignorados pelo Git, executamos:

```powershell
git status --short --ignored --untracked-files=all
```

O resultado confirmou que:

- `.env.example` estava disponível para versionamento;
- `.gitignore` estava disponível para versionamento;
- `.env.dev`, `.env.hml` e `.env.prd` estavam sendo ignorados.

Depois, utilizamos:

```powershell
git check-ignore -v `
  ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.env.dev `
  ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.env.hml `
  ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.env.prd
```

O comando identificou a regra `.env.*`, localizada na segunda linha do `.gitignore`, como responsável por ignorar os três arquivos.

## 📤 7. Versionando os arquivos

Adicionamos somente os arquivos que poderiam ser compartilhados:

```powershell
git add ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.env.example
git add ambientes-e-seguranca/praticas/pratica-02-variaveis-ambiente/.gitignore
```

Em seguida, realizamos o commit:

```powershell
git commit -m "docs: inicia prática de variáveis de ambiente"
```

Por fim, enviamos as alterações ao GitHub:

```powershell
git push
```

A publicação foi concluída com sucesso.

## 📝 8. O que aprendemos?

- Cada ambiente pode possuir configurações próprias.
- `APP_ENV` identifica o ambiente de execução.
- `DB_HOST` e `DB_DATABASE` indicam a conexão com o banco correspondente.
- `.env.example` documenta as variáveis necessárias sem armazenar credenciais reais.
- `.gitignore` impede que arquivos locais sejam adicionados ao repositório.
- O caractere `!` permite criar exceções nas regras de exclusão.
- `git check-ignore -v` identifica qual regra está ignorando um arquivo.
- Arquivos de configuração com credenciais não devem ser publicados no GitHub.

---
