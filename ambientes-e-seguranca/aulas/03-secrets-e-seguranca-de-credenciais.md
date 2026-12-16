# 🛡️₊˚⊹ Aula 03 - Secrets e segurança de credenciais no Kubernetes

> 🌷 Aprendendo a armazenar informações sensíveis e disponibilizá-las às aplicações de forma mais segura no Kubernetes.

---

## 🩷 1. O que são Secrets?

No Kubernetes, um **Secret** é um recurso utilizado para armazenar informações sensíveis necessárias para o funcionamento das aplicações.

Alguns exemplos são:

- Senhas de bancos de dados;
- Tokens de autenticação;
- Chaves de API;
- Certificados digitais;
- Credenciais de acesso.

O objetivo é evitar que essas informações sejam inseridas diretamente no código da aplicação ou em arquivos de configuração comuns.

## 🧩 2. ConfigMap x Secret

Embora ambos sejam recursos utilizados para disponibilizar configurações às aplicações, existe uma diferença importante:

| Recurso | Finalidade | Exemplos |
| :--- | :--- | :--- |
| **ConfigMap** | Armazenar configurações não sensíveis. | Ambiente, endereço do banco e porta. |
| **Secret** | Armazenar informações sensíveis. | Usuário, senha e tokens. |

Exemplo de configuração:

**ConfigMap:**
```yaml
APP_ENV: development
DB_HOST: mysql-service
DB_PORT: "3306"
```

**Secret:**
```yaml
username: app_user
password: senha-ficticia
```

Assim, podemos manter as configurações comuns separadas das credenciais de acesso.

## 🔐 3. Criando um Secret

Um Secret pode ser definido por meio de um manifesto YAML.

Exemplo:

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

### Entendendo a estrutura

| Campo | Função |
| :--- | :--- |
| `apiVersion` | Define a versão da API utilizada. |
| `kind` | Identifica o tipo de recurso. |
| `metadata.name` | Define o nome do Secret. |
| `type` | Define o tipo do Secret. |
| `stringData` | Permite informar valores em texto simples. |

O tipo `Opaque` é utilizado para armazenar dados arbitrários, como nomes de usuários e senhas.

## 🌸 4. Entendendo data e stringData

O Kubernetes permite definir os valores de um Secret utilizando os campos `data` e `stringData`.

### data

O campo `data` recebe valores codificados em Base64.

Exemplo:

```yaml
data:
  username: YXBwX3VzZXI=
```

### stringData

O campo `stringData` permite escrever os valores diretamente em texto simples.

Exemplo:

```yaml
stringData:
  username: app_user
```

O Kubernetes converte os valores de `stringData` para o formato utilizado internamente no campo `data` ao processar o manifesto.

### ⚠️ Base64 não é criptografia!

Base64 é um mecanismo de codificação, não de criptografia.

Isso significa que qualquer pessoa que tenha acesso ao valor codificado pode decodificá-lo.

Exemplo no PowerShell:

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

## 🐳 5. Utilizando um Secret em um Pod

Depois de criar um Secret, podemos disponibilizar seus valores para os containers de um Pod por meio de variáveis de ambiente.

Exemplo:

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

### Entendendo secretKeyRef

A configuração `secretKeyRef` permite selecionar uma chave específica de um Secret.

No exemplo:

- `name`: identifica o Secret que será utilizado.
- `key`: identifica a informação que será recuperada.
- `DB_USERNAME` e `DB_PASSWORD`: são os nomes das variáveis de ambiente disponibilizadas ao container.

Dessa maneira, a aplicação pode acessar as credenciais sem que elas precisem ser escritas diretamente no manifesto do Pod.

## 🔒 6. Boas práticas de segurança

Embora o Kubernetes ofereça o recurso Secret, sua utilização exige alguns cuidados.

| Boa prática | Motivo |
| :--- | :--- |
| Não inserir senhas diretamente no código. | Evita expor credenciais no código-fonte. |
| Não publicar arquivos com credenciais no GitHub. | Impede a divulgação de informações sensíveis. |
| Utilizar permissões RBAC. | Controla quem pode consultar e modificar Secrets. |
| Separar credenciais por ambiente. | Evita reutilizar acessos entre DEV, HML e PRD. |
| Evitar registrar credenciais em logs. | Reduz o risco de exposição acidental. |
| Avaliar a criptografia em repouso. | Protege os dados armazenados no cluster, quando configurada. |

**Atenção:** os valores de Secrets não são necessariamente criptografados em repouso por padrão. Isso depende da configuração do cluster. Além disso, o acesso aos Secrets deve ser controlado por permissões adequadas.

## 🖥️ 7. Aplicação em um cenário de desenvolvimento

Imagine uma aplicação PHP que precisa se conectar a um banco de dados MySQL.

Podemos separar as configurações de acordo com o ambiente:

| Ambiente | Banco de dados |
| :--- | :--- |
| DEV | `vale_renda_dev` |
| HML | `vale_renda_hml` |
| PRD | `vale_renda_prod` |

Nesse cenário fictício:

- Um ConfigMap pode armazenar o endereço do serviço e a porta do banco.
- Um Secret pode armazenar o usuário e a senha de cada ambiente.
- O Pod pode receber essas informações por meio de variáveis de ambiente.

Essa separação ajuda a organizar as configurações e reduz a exposição de credenciais no código da aplicação.

*Os nomes e valores apresentados são exemplos didáticos, não configurações reais de sistemas da SEAD.*

## 📝 8. Resumo da aula

- 🔐 Secrets são recursos do Kubernetes utilizados para armazenar informações sensíveis.
- 🧩 ConfigMaps armazenam configurações não sensíveis.
- 🔑 Secrets podem armazenar senhas, tokens e credenciais.
- 🔤 `data` utiliza valores codificados em Base64.
- 📝 `stringData` permite informar valores em texto simples.
- ⚠️ Base64 não é criptografia.
- 🐳 `secretKeyRef` permite disponibilizar valores de um Secret como variáveis de ambiente em um container.
- 🔒 RBAC e outras configurações de segurança ajudam a controlar o acesso aos Secrets.
- 🌷 As credenciais devem ser separadas entre os ambientes de desenvolvimento, homologação e produção.

---
