# 🛡️₊˚⊹ Aula 02 - Variáveis de ambiente e configurações

> 🌷 Aprendendo a configurar aplicações por ambiente, utilizar arquivos `.env` e compreender como PHP e Kubernetes recebem configurações externas.

---

## 1. O que são variáveis de ambiente?

Variáveis de ambiente são valores disponibilizados para uma aplicação durante sua execução. Elas permitem definir configurações sem precisar inserir esses valores diretamente no código-fonte.

Essas variáveis são formadas por um nome e um valor, geralmente representados no formato:

```env
NOME_DA_VARIAVEL=valor
```

Uma aplicação pode utilizar variáveis de ambiente para definir:

- Endereço do servidor;
- Porta de conexão;
- Nome do banco de dados;
- Usuário utilizado na conexão;
- Modo de execução da aplicação;
- Configurações específicas do ambiente;
- Caminhos de arquivos e serviços externos.

Essa abordagem permite separar a lógica da aplicação das configurações necessárias para sua execução.

## 2. Por que utilizar variáveis de ambiente?

Uma aplicação pode precisar de configurações diferentes dependendo do ambiente em que está sendo executada.

Por exemplo, o sistema Vale Renda pode utilizar bancos de dados separados para desenvolvimento, homologação e produção.

| Configuração | DEV | HML | PRD |
| :--- | :--- | :--- | :--- |
| `DB_HOST` | localhost | mysql-hml | mysql-prd |
| `DB_DATABASE` | vale_renda_dev | vale_renda_hml | vale_renda_prod |
| `DB_USERNAME` | usuario_dev | usuario_hml | usuario_prd |

Os valores apresentados são fictícios e utilizados apenas para fins didáticos.

Nesse cenário, o código da aplicação pode permanecer igual nos três ambientes. O que muda são as configurações disponibilizadas durante sua execução.

### 2.1. Benefícios dessa abordagem

A utilização de variáveis de ambiente oferece algumas vantagens:

- **Flexibilidade:** permite modificar configurações sem alterar o código-fonte.
- **Reutilização:** o mesmo código pode ser executado em diferentes ambientes.
- **Organização:** mantém as configurações separadas da lógica da aplicação.
- **Manutenção:** facilita a atualização de endereços, portas e outros parâmetros.
- **Segurança:** permite evitar que credenciais sejam escritas diretamente no código, desde que sejam utilizadas medidas adequadas de proteção.

## 3. O que é um arquivo .env?

O arquivo `.env` é um arquivo de texto utilizado para organizar pares de chave e valor que podem ser carregados como variáveis de ambiente por uma aplicação ou ferramenta.

É bastante utilizado em projetos de desenvolvimento, especialmente em aplicações que precisam de diferentes configurações.

**Exemplo de arquivo `.env`:**

```env
APP_ENV=development
APP_DEBUG=true

DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=vale_renda_dev
DB_USERNAME=usuario_dev
DB_PASSWORD=senha_ficticia
```

### 3.1. Entendendo as variáveis

| Variável | Função |
| :--- | :--- |
| `APP_ENV` | Identifica o ambiente em que a aplicação está sendo executada. |
| `APP_DEBUG` | Controla a exibição de informações de depuração. |
| `DB_HOST` | Define o endereço do servidor do banco de dados. |
| `DB_PORT` | Define a porta utilizada na conexão. |
| `DB_DATABASE` | Identifica o banco de dados utilizado. |
| `DB_USERNAME` | Define o usuário da conexão. |
| `DB_PASSWORD` | Armazena a senha utilizada na conexão. |

Os nomes das variáveis são convenções comuns e podem variar de acordo com a aplicação.

### 3.2. O arquivo .env é carregado automaticamente?

Não necessariamente.

Criar um arquivo `.env` não significa que o sistema reconhecerá automaticamente seus valores.

É necessário que alguma ferramenta, biblioteca ou configuração do ambiente faça a leitura desse arquivo e disponibilize os valores para a aplicação.

Por exemplo, em projetos PHP, uma biblioteca como `phpdotenv` pode ser utilizada para carregar as configurações do arquivo `.env`.

Em outros cenários, as variáveis podem ser definidas diretamente no sistema operacional, no servidor de aplicação ou na configuração de um container.

### 3.3. Um arquivo .env para cada ambiente

Uma aplicação pode utilizar arquivos de configuração diferentes para cada ambiente.

Por exemplo:

- `.env.development`: configurações de desenvolvimento.
- `.env.testing`: configurações utilizadas em testes.
- `.env.production`: configurações de produção.

Essa organização depende da ferramenta utilizada pelo projeto.

O importante é garantir que a aplicação carregue as configurações correspondentes ao ambiente em que está sendo executada.

## 4. Como o PHP utiliza variáveis de ambiente?

O PHP oferece mecanismos para consultar valores disponibilizados como variáveis de ambiente.

Uma das funções utilizadas para isso é `getenv()`.

### 4.1. Utilizando getenv()

A função `getenv()` recebe o nome de uma variável e retorna seu valor, quando disponível.

**Exemplo:**

```php
<?php

$ambiente = getenv('APP_ENV');
$banco = getenv('DB_DATABASE');

echo "Ambiente: " . $ambiente . PHP_EOL;
echo "Banco: " . $banco . PHP_EOL;

?>
```

Se as variáveis estiverem configuradas corretamente, a saída poderá ser:

```text
Ambiente: development
Banco: vale_renda_dev
```

### 4.2. Utilizando $_ENV

Outra possibilidade é consultar variáveis por meio da superglobal `$_ENV`.

**Exemplo:**

```php
<?php

$ambiente = $_ENV['APP_ENV'] ?? 'não definido';
$banco = $_ENV['DB_DATABASE'] ?? 'não definido';

echo "Ambiente: " . $ambiente . PHP_EOL;
echo "Banco: " . $banco . PHP_EOL;

?>
```

O operador `??` permite definir um valor alternativo caso a variável não esteja disponível no array.

**Atenção:** a disponibilidade de `$_ENV` depende da configuração do PHP e da forma como as variáveis são carregadas. Já `getenv()` consulta o ambiente disponibilizado ao processo PHP.

### 4.3. Utilizando configurações em uma conexão com MySQL

Um exemplo prático é utilizar variáveis de ambiente para configurar uma conexão com um banco de dados.

```php
<?php

$host = getenv('DB_HOST');
$banco = getenv('DB_DATABASE');
$usuario = getenv('DB_USERNAME');
$senha = getenv('DB_PASSWORD');

$conexao = new PDO(
    "mysql:host=$host;dbname=$banco;charset=utf8mb4",
    $usuario,
    $senha
);

echo "Conexão realizada com sucesso!";

?>
```

Nesse exemplo, os dados necessários para a conexão não estão escritos diretamente no código.

A aplicação consulta as configurações disponibilizadas pelo ambiente e utiliza esses valores para estabelecer a conexão.

Em uma aplicação real, também é necessário tratar possíveis erros de conexão e evitar que informações sensíveis sejam exibidas em mensagens de erro.

### 4.4. Por que isso é importante?

Imagine que a aplicação precise utilizar um banco diferente ao passar de DEV para HML.

Sem variáveis de ambiente, seria necessário modificar os valores diretamente no código ou manter versões diferentes da aplicação.

Com as configurações externas, o mesmo código pode utilizar os valores correspondentes a cada ambiente.

Isso facilita a manutenção e reduz o risco de publicar configurações incorretas.

## 5. Variáveis de ambiente x Secrets

Embora estejam relacionados, variáveis de ambiente e Secrets não representam exatamente a mesma coisa.

Variáveis de ambiente são um mecanismo para disponibilizar configurações a uma aplicação. Secrets são recursos destinados ao armazenamento e gerenciamento de informações sensíveis.

| Variáveis de ambiente | Secrets |
| :--- | :--- |
| Disponibilizam configurações para aplicações. | Armazenam informações sensíveis. |
| Podem conter valores comuns ou confidenciais. | São destinados a dados como senhas, tokens e chaves. |
| Podem ser definidas por diferentes mecanismos. | Podem fornecer credenciais às aplicações. |
| Não oferecem proteção automática aos valores. | Possuem mecanismos específicos de gerenciamento e controle de acesso, dependendo da plataforma. |

Por exemplo:

- `APP_ENV=development`: configuração comum.
- `DB_PASSWORD`: informação sensível que precisa ser protegida.

Um Secret do Kubernetes pode disponibilizar uma credencial para uma aplicação por meio de uma variável de ambiente ou de um arquivo montado no container.

**Importante:** uma variável de ambiente não é automaticamente segura só porque está fora do código-fonte. Valores sensíveis precisam de proteção, controle de acesso e cuidados para evitar exposição em logs, diagnósticos ou processos.

## 6. ConfigMaps e Secrets no Kubernetes

O Kubernetes possui recursos próprios para separar as configurações do código das aplicações.

Os principais recursos utilizados para essa finalidade são:

- **ConfigMap:** armazena configurações não confidenciais.
- **Secret:** armazena informações sensíveis.

Essa separação permite que os containers recebam as configurações necessárias sem que todos os valores precisem ser definidos diretamente no arquivo de configuração da aplicação.

### 6.1. ConfigMap

O ConfigMap é utilizado para armazenar configurações que não precisam ser tratadas como informações confidenciais.

Alguns exemplos são:

- Nome do ambiente;
- Parâmetros da aplicação;
- Endereços de serviços;
- Configurações de funcionamento;
- Identificadores e opções de execução.

**Exemplo de ConfigMap:**

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  APP_ENV: "development"
  APP_DEBUG: "true"
  DB_HOST: "mysql"
  DB_DATABASE: "vale_renda_dev"
```

Nesse exemplo:

- `apiVersion` identifica a versão da API do Kubernetes.
- `kind` define o tipo de recurso.
- `metadata.name` define o nome do ConfigMap.
- `data` contém as configurações armazenadas.

### 6.2. Secret

O Secret é um recurso utilizado para armazenar informações sensíveis, como:

- Senhas;
- Tokens de autenticação;
- Chaves de acesso;
- Credenciais de serviços;
- Informações utilizadas em conexões protegidas.

**Exemplo ilustrativo de Secret:**

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: db-credentials
type: Opaque
stringData:
  DB_USERNAME: "usuario_dev"
  DB_PASSWORD: "senha_ficticia"
```

Nesse exemplo:

- `kind: Secret` identifica o recurso como um Secret.
- `metadata.name` define seu nome.
- `type: Opaque` indica um Secret de uso genérico.
- `stringData` permite informar os valores como texto, que o Kubernetes converte para o formato utilizado internamente.

**Atenção:** os valores de um Secret não ficam automaticamente criptografados apenas por serem armazenados nesse recurso. O Kubernetes utiliza codificação Base64 na representação de determinados dados, mas Base64 não é criptografia.

Por isso, é importante configurar adequadamente o controle de acesso (RBAC), a criptografia em repouso no armazenamento do cluster e os demais mecanismos de proteção.

### 6.3. Como disponibilizar configurações aos containers?

Um ConfigMap ou Secret pode disponibilizar seus valores para os containers de diferentes maneiras.

Uma delas é utilizar variáveis de ambiente na definição de um Pod ou Deployment.

**Exemplo:**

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

- `APP_ENV` recebe seu valor da chave `APP_ENV` do ConfigMap chamado `app-config`.
- `DB_PASSWORD` recebe seu valor da chave `DB_PASSWORD` do Secret chamado `db-credentials`.

Para que essa configuração funcione, os recursos referenciados precisam existir no namespace utilizado pelo Pod.

### 6.4. Outras formas de disponibilização

Além das variáveis de ambiente, o Kubernetes também permite disponibilizar configurações por meio de arquivos montados nos containers.

Isso pode ser útil quando uma aplicação espera encontrar arquivos de configuração ou credenciais em um diretório específico.

Portanto, ConfigMaps e Secrets podem fornecer informações às aplicações de diferentes maneiras, dependendo da necessidade do sistema.

## 7. Boas práticas de segurança

A utilização de variáveis de ambiente e arquivos de configuração exige alguns cuidados para evitar a exposição de informações sensíveis.

Entre as principais práticas estão:

- Não publicar senhas ou tokens no GitHub.
- Não colocar credenciais diretamente no código-fonte.
- Adicionar arquivos `.env` com informações sensíveis ao `.gitignore`.
- Não compartilhar arquivos de configuração internos sem autorização.
- Utilizar credenciais diferentes para cada ambiente.
- Controlar quem pode acessar configurações e Secrets.
- Evitar que informações sensíveis apareçam em logs e mensagens de erro.
- Não utilizar credenciais de produção em ambientes de desenvolvimento sem autorização e proteção adequada.
- Revogar ou substituir credenciais quando houver suspeita de exposição.

### 7.1. Protegendo arquivos .env no Git

Em projetos que utilizam Git, é importante impedir que arquivos contendo credenciais sejam enviados ao repositório.

Para isso, podemos adicionar a seguinte regra ao arquivo `.gitignore`:

```gitignore
.env
.env.*
!.env.example
```

Nesse exemplo:

- `.env` impede o envio do arquivo principal.
- `.env.*` impede o envio de arquivos específicos de ambientes.
- `!.env.example` permite manter um arquivo de exemplo no repositório.

O arquivo `.env.example` pode apresentar os nomes das variáveis necessárias, sem incluir senhas ou credenciais reais.

**Exemplo:**

```env
APP_ENV=
APP_DEBUG=

DB_HOST=
DB_PORT=
DB_DATABASE=
DB_USERNAME=
DB_PASSWORD=
```

Assim, outras pessoas podem compreender quais configurações precisam ser preenchidas sem ter acesso aos valores utilizados no ambiente real.

**Observação:** adicionar um arquivo ao `.gitignore` não remove versões que já foram enviadas ao repositório. Caso uma credencial tenha sido publicada, é necessário considerar sua substituição ou revogação.

### 7.2. Uma observação importante sobre produção

Em produção, configurações de depuração normalmente devem permanecer desativadas.

Por exemplo:

```env
APP_ENV=production
APP_DEBUG=false
```

Isso ajuda a evitar que mensagens de erro detalhadas exponham informações internas, caminhos de arquivos, consultas ou outros detalhes da aplicação.

## 8. Conclusão

Variáveis de ambiente permitem configurar aplicações sem precisar modificar o código-fonte a cada mudança de ambiente.

Arquivos `.env` podem organizar essas configurações em projetos que utilizam esse mecanismo, enquanto aplicações PHP podem consultar os valores disponibilizados por meio de recursos como `getenv()` e `$_ENV`.

No Kubernetes, ConfigMaps e Secrets ajudam a separar configurações comuns de informações sensíveis e permitem disponibilizá-las aos containers.

Compreender esses recursos é importante para desenvolver aplicações mais flexíveis, organizadas e seguras, principalmente quando o mesmo sistema precisa funcionar em ambientes de desenvolvimento, homologação e produção.