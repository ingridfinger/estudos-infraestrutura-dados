# 🛡️₊˚⊹ Aula 03 - Secrets e segurança de credenciais no Kubernetes

> 🌷 Aprendendo a armazenar informações sensíveis, controlar o acesso a credenciais e disponibilizá-las às aplicações de forma mais segura no Kubernetes.

---

## 1. O que são Secrets?

No Kubernetes, um **Secret** é um recurso utilizado para armazenar informações sensíveis necessárias para o funcionamento das aplicações.

Essas informações podem incluir:

- Senhas de bancos de dados;
- Tokens de autenticação;
- Chaves de API;
- Certificados digitais;
- Credenciais de acesso a serviços externos.

O objetivo é separar essas informações do código-fonte e das configurações comuns da aplicação, permitindo que sejam disponibilizadas aos containers quando necessário.

Por exemplo, uma aplicação PHP que precisa se conectar a um banco MySQL pode utilizar um Secret para receber o usuário e a senha da conexão.

Dessa maneira, as credenciais não precisam ser escritas diretamente no código da aplicação.

**Importante:** utilizar um Secret não significa que a informação está automaticamente protegida contra qualquer acesso. É necessário configurar adequadamente as permissões e os mecanismos de segurança do cluster.

## 2. ConfigMap x Secret

O Kubernetes possui dois recursos importantes para separar as configurações das aplicações:

- **ConfigMap:** utilizado para armazenar configurações não confidenciais.
- **Secret:** utilizado para armazenar informações sensíveis.

Embora tenham finalidades semelhantes, existe uma diferença importante entre eles.

| Recurso | Finalidade | Exemplos |
| :--- | :--- | :--- |
| ConfigMap | Armazenar configurações não sensíveis. | Ambiente, endereço do banco e porta. |
| Secret | Armazenar informações sensíveis. | Senhas, tokens e credenciais. |

**Exemplo de ConfigMap:**

```yaml
APP_ENV: development
DB_HOST: mysql-service
DB_PORT: "3306"
```

**Exemplo de Secret:**

```yaml
username: app_user
password: senha-ficticia
```

Assim, podemos manter as configurações comuns separadas das credenciais de acesso.

Essa organização também facilita a manutenção, pois cada recurso possui uma responsabilidade específica.

## 3. Criando um Secret

Um Secret pode ser criado por meio de um manifesto YAML, que descreve o recurso e os valores que serão armazenados.

**Exemplo:**

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysql-credentials
type: Opaque
stringData:
  username: app_user
  password: senha-ficticia
```

### 3.1. Entendendo a estrutura

| Campo | Função |
| :--- | :--- |
| `apiVersion` | Define a versão da API utilizada pelo recurso. |
| `kind` | Identifica o tipo de recurso como Secret. |
| `metadata.name` | Define o nome do Secret. |
| `type` | Define a categoria do Secret. |
| `stringData` | Permite informar os valores em texto simples no manifesto. |

O tipo `Opaque` é utilizado para armazenar dados arbitrários, como nomes de usuários, senhas e tokens.

Nesse exemplo, o Secret recebe o nome `mysql-credentials` e armazena duas informações: `username` e `password`.

### 3.2. Criando o recurso no cluster

Depois de preparar o manifesto, podemos utilizar o comando `kubectl apply` para criar o Secret no cluster Kubernetes.

```bash
kubectl apply -f mysql-credentials.yaml
```

O comando aplica a configuração descrita no arquivo YAML.

Para verificar se o recurso foi criado, podemos utilizar:

```bash
kubectl get secrets
```

Para consultar os detalhes de um Secret específico:

```bash
kubectl describe secret mysql-credentials
```

O comando `describe` apresenta informações sobre o recurso, mas não exibe diretamente os valores armazenados nas chaves do Secret.

**Atenção:** comandos como `kubectl get secret -o yaml` podem apresentar os valores codificados em Base64. Por isso, a consulta e a manipulação de Secrets também devem respeitar as permissões de acesso.

## 4. Entendendo data e stringData

O Kubernetes permite definir os valores de um Secret utilizando dois campos principais: `data` e `stringData`.

Embora tenham a mesma finalidade, eles recebem os valores de maneiras diferentes.

### 4.1. Campo data

O campo `data` recebe valores codificados em Base64.

**Exemplo:**

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysql-credentials
type: Opaque
data:
  username: YXBwX3VzZXI=
```

Nesse exemplo, o valor `YXBwX3VzZXI=` representa o texto `app_user` codificado em Base64.

### 4.2. Campo stringData

O campo `stringData` permite informar os valores diretamente em texto simples.

**Exemplo:**

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysql-credentials
type: Opaque
stringData:
  username: app_user
```

O Kubernetes converte os valores de `stringData` para o formato utilizado internamente no campo `data` ao processar o manifesto.

Esse recurso facilita a criação de Secrets, pois não exige que os valores sejam codificados manualmente antes de serem informados.

### 4.3. Base64 não é criptografia!

Base64 é um mecanismo de codificação utilizado para representar dados em outro formato. Ele não protege as informações contra acesso não autorizado.

Isso significa que qualquer pessoa que tenha acesso ao valor codificado pode decodificá-lo.

**Exemplo no PowerShell:**

```powershell
[System.Text.Encoding]::UTF8.GetString(
    [System.Convert]::FromBase64String("YXBwX3VzZXI=")
)
```

Resultado:

```text
app_user
```

Portanto, não devemos considerar um valor seguro apenas porque está codificado em Base64.

O uso de Base64 no campo `data` não substitui mecanismos de criptografia e controle de acesso.

## 5. Utilizando um Secret em um Pod

Depois de criar um Secret, podemos disponibilizar seus valores para os containers de um Pod.

Uma das maneiras de fazer isso é utilizando variáveis de ambiente, por meio da configuração `secretKeyRef`.

**Exemplo:**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: aplicacao-teste
spec:
  containers:
    - name: app
      image: nginx:latest
      env:
        - name: DB_USERNAME
          valueFrom:
            secretKeyRef:
              name: mysql-credentials
              key: username
        - name: DB_PASSWORD
          valueFrom:
            secretKeyRef:
              name: mysql-credentials
              key: password
```

Nesse exemplo, o container recebe duas variáveis de ambiente:

- `DB_USERNAME`: recebe o valor da chave `username`.
- `DB_PASSWORD`: recebe o valor da chave `password`.

### 5.1. Entendendo secretKeyRef

A configuração `secretKeyRef` permite selecionar uma chave específica de um Secret para disponibilizá-la ao container.

| Campo | Função |
| :--- | :--- |
| `name` | Identifica o Secret que será utilizado. |
| `key` | Identifica a chave que contém o valor desejado. |
| `DB_USERNAME` | Nome da variável de ambiente disponibilizada ao container. |
| `DB_PASSWORD` | Nome da variável de ambiente disponibilizada ao container. |

Para que a configuração funcione, o Secret precisa existir no mesmo namespace utilizado pelo Pod, e as chaves referenciadas precisam estar disponíveis.

### 5.2. Como a aplicação utiliza essas informações?

Depois que as variáveis são disponibilizadas ao container, a aplicação pode consultá-las durante sua execução.

Por exemplo, uma aplicação PHP pode utilizar `getenv()`:

```php
<?php

$usuario = getenv('DB_USERNAME');
$senha = getenv('DB_PASSWORD');

?>
```

Dessa maneira, o PHP recebe as credenciais disponibilizadas pelo Kubernetes sem precisar armazená-las diretamente no código-fonte.

**Observação:** quando um Secret é disponibilizado como variável de ambiente, alterações posteriores no recurso não atualizam automaticamente o valor dentro de um container já em execução. Normalmente, é necessário recriar os Pods para que recebam os novos valores.

## 6. Outras formas de disponibilizar Secrets

Além das variáveis de ambiente, o Kubernetes permite disponibilizar os valores de um Secret por meio de arquivos montados em volumes.

Nesse modelo, os valores são apresentados ao container como arquivos dentro de um diretório específico.

**Exemplo ilustrativo:**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: aplicacao-teste
spec:
  containers:
    - name: app
      image: nginx:latest
      volumeMounts:
        - name: credenciais
          mountPath: "/etc/credentials"
          readOnly: true
  volumes:
    - name: credenciais
      secret:
        secretName: mysql-credentials
```

Nesse exemplo:

- `volumes` define um volume associado ao Secret.
- `secretName` identifica o Secret utilizado.
- `volumeMounts` disponibiliza o volume dentro do container.
- `mountPath` define o diretório em que os arquivos serão encontrados.
- `readOnly: true` indica que o volume será montado para leitura.

Cada chave do Secret é disponibilizada como um arquivo dentro do diretório montado.

Essa abordagem pode ser útil quando a aplicação espera receber credenciais por meio de arquivos, como certificados e chaves.

**Atenção:** a atualização de Secrets montados como volumes pode ser refletida nos arquivos após um intervalo, mas não ocorre da mesma maneira em todos os tipos de montagem. Montagens realizadas por meio de `subPath`, por exemplo, não recebem atualizações automáticas.

## 7. Boas práticas de segurança

Embora o Kubernetes ofereça o recurso Secret, sua utilização exige cuidados adicionais.

A proteção das credenciais depende tanto dos recursos disponíveis quanto das configurações de segurança aplicadas ao cluster.

| Boa prática | Motivo |
| :--- | :--- |
| Não inserir senhas diretamente no código. | Evita expor credenciais no código-fonte. |
| Não publicar arquivos com credenciais no GitHub. | Impede a divulgação de informações sensíveis. |
| Utilizar permissões RBAC. | Controla quem pode consultar e modificar Secrets. |
| Separar credenciais por ambiente. | Evita reutilizar acessos entre DEV, HML e PRD. |
| Evitar registrar credenciais em logs. | Reduz o risco de exposição acidental. |
| Configurar criptografia em repouso. | Protege os dados armazenados no cluster. |
| Conceder somente as permissões necessárias. | Reduz o número de usuários e serviços com acesso às credenciais. |

### 7.1. Controle de acesso com RBAC

RBAC (*Role-Based Access Control*) é o mecanismo de controle de acesso baseado em funções utilizado pelo Kubernetes.

Ele permite definir quais usuários, grupos e contas de serviço podem executar determinadas ações sobre os recursos do cluster.

No caso dos Secrets, é importante limitar quem pode:

- Consultar os valores armazenados;
- Criar novos Secrets;
- Modificar credenciais existentes;
- Excluir informações sensíveis.

O acesso deve seguir o princípio do menor privilégio, ou seja, cada usuário ou serviço deve receber somente as permissões necessárias para executar suas atividades.

### 7.2. Criptografia em repouso

Os Secrets podem ser armazenados no banco de dados interno do Kubernetes, chamado etcd.

Dependendo da configuração do cluster, esses dados podem não estar criptografados em repouso.

Por isso, é importante avaliar e configurar mecanismos de criptografia para proteger as informações armazenadas.

Essa proteção é especialmente importante porque o acesso ao armazenamento interno do cluster pode representar um risco para as credenciais.

### 7.3. Cuidados com arquivos YAML e Git

Um erro comum é criar um Secret utilizando `stringData` e depois publicar o manifesto YAML em um repositório Git.

Embora o recurso seja um Secret do Kubernetes, os valores escritos em `stringData` aparecem em texto simples no arquivo.

Por isso:

- Não publicar manifestos contendo credenciais reais.
- Não armazenar senhas em arquivos versionados.
- Utilizar mecanismos seguros para fornecer os valores ao cluster.
- Manter arquivos de exemplo sem credenciais reais.
- Substituir credenciais imediatamente caso sejam expostas.

**Importante:** mesmo quando um valor é informado por meio de `data`, sua codificação em Base64 não torna seguro publicar o manifesto.

## 8. Aplicação em um cenário de desenvolvimento

Imagine uma aplicação PHP que precisa se conectar a um banco de dados MySQL.

O sistema possui três ambientes:

| Ambiente | Banco de dados |
| :--- | :--- |
| DEV | `vale_renda_dev` |
| HML | `vale_renda_hml` |
| PRD | `vale_renda_prod` |

Nesse cenário fictício, podemos organizar as configurações da seguinte maneira:

- **ConfigMap:** armazena o endereço do serviço, a porta e outras configurações não confidenciais.
- **Secret:** armazena o usuário e a senha utilizados na conexão.
- **Pod:** recebe as configurações e credenciais necessárias para executar a aplicação.
- **Aplicação PHP:** consulta os valores disponibilizados para estabelecer a conexão com o banco de dados.

Essa separação permite utilizar credenciais diferentes em cada ambiente, evitando que informações de produção sejam reutilizadas indevidamente durante o desenvolvimento e os testes.

*Os nomes e valores apresentados são exemplos didáticos, não configurações reais de sistemas da SEAD.*

## 9. Conclusão

Secrets são recursos importantes do Kubernetes para armazenar e disponibilizar informações sensíveis às aplicações.

Eles permitem separar credenciais do código-fonte e das configurações comuns, além de oferecer diferentes formas de disponibilização aos containers.

Entretanto, a utilização de Secrets precisa estar acompanhada de medidas de segurança adequadas, como:

- Controle de acesso por RBAC;
- Criptografia em repouso;
- Separação de credenciais por ambiente;
- Proteção dos arquivos de configuração;
- Restrição de acesso às informações sensíveis.

Compreender esses recursos é fundamental para trabalhar com aplicações que dependem de senhas, tokens e outras credenciais, principalmente em ambientes conteinerizados e clusters Kubernetes.