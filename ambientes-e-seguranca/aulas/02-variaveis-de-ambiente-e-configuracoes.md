# 🛡️₊˚⊹ Aula 02 - Variáveis de ambiente e configurações

> 🌷 Aprendendo a configurar aplicações por ambiente, utilizar arquivos `.env` e compreender como PHP e Kubernetes recebem configurações externas.

---

## 🩷 1. O que são variáveis de ambiente?

Variáveis de ambiente são valores disponibilizados para uma aplicação durante sua execução.

Elas permitem configurar o comportamento de um sistema sem precisar escrever essas configurações diretamente no código-fonte.

Uma aplicação pode utilizar variáveis para definir:

- Endereço do servidor;
- Porta de conexão;
- Nome do banco de dados;
- Usuário utilizado na conexão;
- Configurações específicas do ambiente.

## 🧩 2. Por que utilizar variáveis de ambiente?

Uma aplicação pode possuir diferentes configurações dependendo do ambiente em que está executando.

Por exemplo, o sistema Vale Renda pode utilizar bancos de dados separados para desenvolvimento, homologação e produção.

| Configuração | DEV | HML | PRD |
| :--- | :--- | :--- | :--- |
| `DB_HOST` | localhost | mysql-hml | mysql-prd |
| `DB_DATABASE` | vale_renda_dev | vale_renda_hml | vale_renda_prod |
| `DB_USERNAME` | usuario_dev | usuario_hml | usuario_prd |

Os valores apresentados são fictícios.

Essa separação permite utilizar o mesmo código da aplicação com configurações diferentes, evitando alterações desnecessárias no código durante a mudança de ambiente.

## 🌸 3. O que é um arquivo .env?

O arquivo `.env` é um arquivo de texto utilizado para organizar configurações que podem ser carregadas como variáveis de ambiente.

**Exemplo:**

```env
APP_ENV=development
APP_DEBUG=true

DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=vale_renda_dev
DB_USERNAME=usuario_dev
DB_PASSWORD=senha_ficticia
```

### 🔍 Entendendo as variáveis

| Variável | Função |
| :--- | :--- |
| `APP_ENV` | Identifica o ambiente da aplicação. |
| `APP_DEBUG` | Controla a configuração de depuração. |
| `DB_HOST` | Endereço do servidor do banco. |
| `DB_PORT` | Porta utilizada na conexão. |
| `DB_DATABASE` | Nome do banco de dados. |
| `DB_USERNAME` | Usuário utilizado na conexão. |
| `DB_PASSWORD` | Senha utilizada na conexão. |

O formato `.env` não é exclusivo do PHP e pode ser utilizado em diferentes linguagens e ferramentas.

**Importante:** criar um arquivo `.env` não significa que a aplicação reconhecerá automaticamente suas variáveis. É necessário que o ambiente ou a aplicação carregue esse arquivo.

## 💻 4. Como o PHP utiliza variáveis de ambiente?

O PHP oferece a função `getenv()` para consultar valores disponibilizados como variáveis de ambiente.

**Exemplo:**

```php
<?php

$ambiente = getenv('APP_ENV');
$banco = getenv('DB_DATABASE');

echo "Ambiente: " . $ambiente;
echo "Banco: " . $banco;

?>
```

Também podemos encontrar o acesso por meio de:

```php
$_ENV['DB_DATABASE']
```

A disponibilidade dessa forma depende da configuração do PHP e de como as variáveis são carregadas.

### Por que isso é importante?

Em vez de escrever diretamente no código o nome do banco, usuário e senha, a aplicação pode consultar as configurações disponibilizadas pelo ambiente.

Isso facilita a utilização do mesmo código em DEV, HML e PRD.

## 🔐 5. Variáveis de ambiente x Secrets

Embora estejam relacionados, os conceitos possuem finalidades diferentes.

| Variáveis de ambiente | Secrets |
| :--- | :--- |
| Disponibilizam configurações para aplicações. | Armazenam e gerenciam informações sensíveis. |
| Podem conter valores comuns ou sensíveis. | São destinados a dados como senhas, tokens e chaves. |
| Podem ser disponibilizadas por diferentes mecanismos. | Podem fornecer credenciais às aplicações. |

Por exemplo:

- `APP_ENV=development`: configuração comum.
- `DB_PASSWORD`: informação sensível que precisa ser protegida.

Um Secret do Kubernetes pode disponibilizar uma credencial para a aplicação por meio de uma variável de ambiente ou de um arquivo montado no container.

**Atenção:** variáveis de ambiente não são automaticamente seguras. É necessário controlar seu acesso e evitar a exposição de valores sensíveis em logs e diagnósticos.

## ⚙️ 6. ConfigMaps e Secrets no Kubernetes

O Kubernetes possui recursos que permitem separar as configurações do código da aplicação.

### ConfigMap

Armazena configurações não confidenciais, como:

- Nome do ambiente;
- Parâmetros da aplicação;
- Endereços de serviços.

### Secret

É destinado ao armazenamento de informações sensíveis, como:

- Senhas;
- Tokens;
- Chaves de acesso.

**Exemplo ilustrativo de configuração:**

```yaml
env:
  - name: APP_ENV
    valueFrom:
      configMapKeyRef:
        name: app-config
        key: APP_ENV

  - name: DB_PASSWORD
    valueFrom:
      secretKeyRef:
        name: db-credentials
        key: DB_PASSWORD
```

Nesse exemplo:

- `APP_ENV` recebe seu valor de um ConfigMap.
- `DB_PASSWORD` recebe seu valor de um Secret.

O Secret precisa de permissões e configurações adequadas de segurança. Sua existência, por si só, não garante proteção completa.

## 🛡️ 7. Boas práticas de segurança

- Não publicar senhas ou tokens no GitHub.
- Não colocar credenciais diretamente no código-fonte.
- Adicionar arquivos `.env` com informações sensíveis ao `.gitignore`.
- Não compartilhar arquivos de configuração internos.
- Utilizar credenciais diferentes para cada ambiente.
- Controlar quem pode acessar configurações e Secrets.
- Evitar que informações sensíveis apareçam em logs e mensagens de erro.

**Observação:** um arquivo `.env` é um recurso de configuração, não um cofre de senhas.

## 📝 8. Resumo da aula

- Variáveis de ambiente disponibilizam configurações para aplicações.
- Elas permitem utilizar configurações diferentes em DEV, HML e PRD.
- Arquivos `.env` podem organizar essas configurações.
- O PHP pode consultar variáveis utilizando `getenv()`.
- ConfigMaps armazenam configurações não confidenciais.
- Secrets são destinados a informações sensíveis.
- Secrets podem disponibilizar credenciais às aplicações.
- Credenciais não devem ser expostas no código ou em repositórios públicos.

---
