# 🛡️₊˚⊹ Prática 03 - Simulação de Secrets no Kubernetes

> 🌷 Criando Secrets, disponibilizando credenciais como variáveis de ambiente em um Pod e verificando seu funcionamento no Kubernetes local.

---

## 1. Objetivo da prática

O objetivo desta atividade foi criar um Secret no Kubernetes, armazenar credenciais fictícias e disponibilizá-las para um container por meio de variáveis de ambiente.

A prática foi realizada em um cluster Kubernetes local disponibilizado pelo Docker Desktop.

Durante a atividade, trabalhamos com:

- Verificação do contexto e dos Nodes do cluster.
- Criação de um Secret com credenciais fictícias.
- Consulta das informações armazenadas.
- Visualização e decodificação dos valores em Base64.
- Criação de um Pod que utiliza o Secret.
- Disponibilização das credenciais por meio de `secretKeyRef`.
- Verificação das variáveis de ambiente dentro do container.
- Remoção dos recursos criados.

## 2. Verificando o ambiente

Antes de criar os recursos, verificamos se o Kubernetes estava disponível e se o `kubectl` estava conectado ao cluster correto.

### 2.1. Verificando o contexto atual

Executamos:

```powershell
kubectl config current-context
```

Resultado:

```text
docker-desktop
```

O resultado confirmou que o contexto ativo era `docker-desktop`, indicando que os comandos do `kubectl` seriam direcionados ao cluster Kubernetes do Docker Desktop.

O contexto define qual cluster, usuário e Namespace padrão serão utilizados nas operações do `kubectl`.

### 2.2. Consultando os Nodes

Em seguida, verificamos os Nodes disponíveis:

```powershell
kubectl get nodes
```

Resultado:

```text
NAME                    STATUS   ROLES           AGE   VERSION
desktop-control-plane   Ready    control-plane   ...   v1.36.1
```

O resultado apresentou um Node chamado `desktop-control-plane`.

O status `Ready` confirmou que o Node estava disponível para receber e executar cargas de trabalho.

**Conceito importante:** um Node é uma máquina física ou virtual responsável por executar os Pods de um cluster Kubernetes. Em um cluster local, como o Docker Desktop, o ambiente pode utilizar um único Node.

## 3. Criando o Secret

Criamos um Secret chamado `mysql-credentials`, contendo um usuário e uma senha fictícios para representar as credenciais de acesso a um banco de dados.

Para isso, executamos:

```powershell
kubectl create secret generic mysql-credentials --from-literal=username=app_user --from-literal=password=senha-ficticia
```

Resultado:

```text
secret/mysql-credentials created
```

### 3.1. Entendendo o comando

| Parte do comando | Finalidade |
|---|---|
| `kubectl create secret` | Cria um recurso do tipo Secret. |
| `generic` | Define o tipo genérico de Secret, identificado como `Opaque`. |
| `mysql-credentials` | Define o nome do Secret. |
| `--from-literal=username=app_user` | Cria uma chave chamada `username` com o valor `app_user`. |
| `--from-literal=password=senha-ficticia` | Cria uma chave chamada `password` com o valor `senha-ficticia`. |

O comando criou um Secret do tipo `Opaque`, contendo duas chaves:

- `username`: representa o usuário de acesso ao banco.
- `password`: representa a senha de acesso ao banco.

O tipo `Opaque` é utilizado para armazenar dados arbitrários definidos pelo usuário, como credenciais e outras informações de configuração.

**Observação:** os valores utilizados são fictícios e servem exclusivamente para demonstrar o funcionamento dos Secrets.

## 4. Verificando o Secret

Depois de criar o recurso, verificamos se ele estava disponível no Namespace padrão.

### 4.1. Listando os Secrets

Executamos:

```powershell
kubectl get secrets
```

Resultado:

```text
NAME                TYPE     DATA   AGE
mysql-credentials   Opaque   2      ...
```

O resultado apresentou o Secret `mysql-credentials`.

A coluna `DATA` indicou que ele possuía duas chaves armazenadas.

### 4.2. Consultando os detalhes

Em seguida, utilizamos:

```powershell
kubectl describe secret mysql-credentials
```

O resultado apresentou:

```text
Type:  Opaque

Data
====
password:  14 bytes
username:  8 bytes
```

O comando mostrou:

- O tipo do Secret.
- Os nomes das chaves armazenadas.
- O tamanho dos valores em bytes.

Uma característica importante é que `kubectl describe secret` não apresenta diretamente o conteúdo das credenciais.

Isso facilita a consulta de informações sobre o recurso sem exibir seus valores durante uma inspeção comum.

## 5. Visualizando os valores em Base64

Para observar como o Kubernetes representava os valores armazenados no Secret, executamos:

```powershell
kubectl get secret mysql-credentials -o yaml
```

Trecho do resultado:

```yaml
apiVersion: v1
data:
  password: c2VuaGEtZmljdGljaWE=
  username: YXBwX3VzZXI=
kind: Secret
type: Opaque
```

Os valores apareceram codificados em Base64.

O Kubernetes utiliza essa representação na propriedade `data` dos Secrets.

### 5.1. O que é Base64?

Base64 é um mecanismo de codificação utilizado para representar dados em um formato textual.

Ele não é um mecanismo de criptografia.

Isso significa que qualquer pessoa que tenha acesso aos valores codificados pode recuperar o conteúdo original utilizando uma ferramenta de decodificação.

Por isso, não devemos considerar um Secret automaticamente protegido apenas porque seus valores aparecem em Base64.

### 5.2. Decodificando os valores

Para recuperar o conteúdo original, utilizamos o PowerShell.

Primeiro, decodificamos o usuário:

```powershell
[System.Text.Encoding]::UTF8.GetString(
    [System.Convert]::FromBase64String("YXBwX3VzZXI=")
)
```

Resultado:

```text
app_user
```

Depois, decodificamos a senha:

```powershell
[System.Text.Encoding]::UTF8.GetString(
    [System.Convert]::FromBase64String("c2VuaGEtZmljdGljaWE=")
)
```

Resultado:

```text
senha-ficticia
```

Essa etapa demonstrou que os valores armazenados em Base64 podem ser facilmente recuperados.

**Ponto de atenção:** o comando `kubectl get secret -o yaml` pode exibir os valores codificados. Por isso, não devemos compartilhar sua saída indiscriminadamente, especialmente quando o Secret contém credenciais reais.

## 6. Criando um Pod que utiliza o Secret

Depois de criar e verificar o Secret, configuramos um Pod para utilizar suas informações.

Criamos o arquivo `pod-secret.yaml` com a seguinte estrutura:

```yaml
# Define a versão da API do Kubernetes utilizada
apiVersion: v1

# Informa que o recurso criado será um Pod
kind: Pod

# Informações de identificação do Pod
metadata:
  # Nome do Pod no cluster
  name: pod-secret

# Especificações de execução do Pod
spec:
  containers:
    # Configuração do container
    - name: app

      # Imagem utilizada para criar o container
      image: nginx:latest

      # Variáveis de ambiente disponibilizadas ao container
      env:
        # Variável que receberá o nome do usuário do banco
        - name: DB_USERNAME
          valueFrom:
            # Busca o valor em um Secret existente
            secretKeyRef:
              name: mysql-credentials
              key: username

        # Variável que receberá a senha do banco
        - name: DB_PASSWORD
          valueFrom:
            # Busca o valor em um Secret existente
            secretKeyRef:
              name: mysql-credentials
              key: password
```

O arquivo foi salvo em:

```text
ambientes-e-seguranca/
└── praticas/
    └── pratica-03-secrets/
        └── pod-secret.yaml
```

### 6.1. Entendendo a configuração

O manifesto YAML descreve como o Pod deve ser criado e quais configurações serão utilizadas pelo container.

| Propriedade | Finalidade |
|---|---|
| `apiVersion: v1` | Define a versão da API utilizada. |
| `kind: Pod` | Informa o tipo de recurso criado. |
| `metadata.name` | Define o nome do Pod. |
| `spec.containers` | Lista os containers que serão executados no Pod. |
| `name` | Define o nome do container. |
| `image` | Informa a imagem utilizada para criar o container. |
| `env` | Define as variáveis de ambiente disponibilizadas ao container. |
| `valueFrom` | Permite obter o valor de outra fonte, em vez de informar um valor diretamente. |
| `secretKeyRef` | Referencia uma chave específica de um Secret. |

### 6.2. Entendendo o secretKeyRef

O `secretKeyRef` permite utilizar uma chave armazenada em um Secret como valor de uma variável de ambiente.

Na nossa configuração:

```yaml
- name: DB_USERNAME
  valueFrom:
    secretKeyRef:
      name: mysql-credentials
      key: username
```

O Kubernetes interpreta a configuração da seguinte maneira:

1. Localiza o Secret chamado `mysql-credentials`.
2. Procura a chave `username`.
3. Recupera o valor armazenado nessa chave.
4. Disponibiliza o conteúdo na variável de ambiente `DB_USERNAME` do container.

O mesmo processo acontece com a variável `DB_PASSWORD`, que recebe o valor da chave `password`.

Dessa forma, as credenciais não precisam ser escritas diretamente no manifesto do Pod.

**Observação:** o Secret e o Pod precisam estar no mesmo Namespace para que essa referência funcione. Como não definimos um Namespace diferente no manifesto, ambos foram criados no Namespace `default`.

### 6.3. Aplicando o manifesto

Para criar o Pod com base no arquivo YAML, executamos:

```powershell
kubectl apply -f ambientes-e-seguranca/praticas/pratica-03-secrets/pod-secret.yaml
```

Resultado:

```text
pod/pod-secret created
```

O comando `kubectl apply -f` aplica as configurações descritas em um arquivo de manifesto, criando ou atualizando os recursos correspondentes.

## 7. Verificando o funcionamento do Pod

Depois de aplicar o manifesto, verificamos se o Pod havia sido criado corretamente.

### 7.1. Consultando o estado do Pod

Executamos:

```powershell
kubectl get pod pod-secret
```

Resultado:

```text
NAME         READY   STATUS    RESTARTS   AGE
pod-secret   1/1     Running   0          ...
```

O resultado apresentou:

- `READY 1/1`: indica que o container estava pronto.
- `STATUS Running`: indica que o Pod estava em execução.
- `RESTARTS 0`: indica que não havia ocorrido reinicialização do container.

O status `Running` e a condição `1/1` confirmaram que o Pod estava funcionando corretamente.

### 7.2. Consultando as variáveis de ambiente

Com o Pod em execução, verificamos se as credenciais haviam sido disponibilizadas ao container.

Primeiro, consultamos o usuário:

```powershell
kubectl exec pod-secret -- printenv DB_USERNAME
```

Resultado:

```text
app_user
```

Em seguida, consultamos a senha:

```powershell
kubectl exec pod-secret -- printenv DB_PASSWORD
```

Resultado:

```text
senha-ficticia
```

O comando `kubectl exec` permite executar comandos dentro de um container em execução.

Nesse caso:

- `kubectl exec pod-secret` identifica o Pod em que o comando será executado.
- `--` separa os argumentos do `kubectl` do comando executado dentro do container.
- `printenv` exibe o valor de uma variável de ambiente.
- `DB_USERNAME` e `DB_PASSWORD` identificam as variáveis consultadas.

### 7.3. Interpretando os resultados

As duas consultas retornaram os valores esperados:

| Variável | Valor retornado |
|---|---|
| `DB_USERNAME` | `app_user` |
| `DB_PASSWORD` | `senha-ficticia` |

Isso confirmou que:

1. O Secret foi criado corretamente.
2. O Pod conseguiu localizar o Secret.
3. O `secretKeyRef` recuperou as chaves correspondentes.
4. O container recebeu os valores como variáveis de ambiente.

**Ponto de atenção:** disponibilizar credenciais como variáveis de ambiente evita escrevê-las diretamente no manifesto do Pod, mas não as torna invisíveis. Processos com acesso ao container podem consultar essas variáveis. Por isso, o acesso aos Pods e aos Secrets também precisa ser controlado.

## 8. Removendo os recursos criados

Após concluir os testes, realizamos a limpeza do ambiente, removendo os recursos utilizados durante a prática.

### 8.1. Removendo o Pod

Executamos:

```powershell
kubectl delete pod pod-secret
```

Resultado:

```text
pod "pod-secret" deleted from default namespace
```

O comando removeu o Pod `pod-secret` do Namespace padrão.

### 8.2. Removendo o Secret

Em seguida, removemos o Secret:

```powershell
kubectl delete secret mysql-credentials
```

Resultado:

```text
secret "mysql-credentials" deleted from default namespace
```

O comando removeu o Secret `mysql-credentials`.

### 8.3. Conferindo a limpeza

Por fim, verificamos se os recursos haviam sido removidos:

```powershell
kubectl get pods
```

```powershell
kubectl get secrets
```

Ambos retornaram:

```text
No resources found in default namespace.
```

Isso confirmou que os recursos criados durante a prática foram removidos do Namespace `default`.

## 9. O que aprendemos?

Durante a prática, trabalhamos conceitos importantes sobre gerenciamento de credenciais no Kubernetes:

- Um Secret permite armazenar informações sensíveis, como usuários e senhas.
- `kubectl create secret generic` permite criar Secrets a partir de valores informados diretamente.
- `kubectl get secrets` lista os Secrets existentes.
- `kubectl describe secret` apresenta informações sobre o recurso sem exibir diretamente os valores armazenados.
- `kubectl get secret -o yaml` permite visualizar a estrutura do Secret e seus valores codificados em Base64.
- Base64 é uma codificação, não criptografia.
- `secretKeyRef` permite recuperar uma chave específica de um Secret.
- `kubectl apply -f` aplica configurações descritas em manifestos YAML.
- `kubectl exec` permite executar comandos dentro de containers em execução.
- As variáveis de ambiente permitem disponibilizar credenciais ao container sem escrevê-las diretamente no manifesto.
- O Secret e o Pod precisam estar no mesmo Namespace.
- O acesso aos Secrets e aos containers precisa ser controlado para evitar a exposição de credenciais.

## 10. Conclusão da prática

A prática permitiu compreender como criar e consultar Secrets no Kubernetes e como disponibilizar suas informações para containers utilizando `secretKeyRef`.

Também foi possível observar os valores codificados em Base64, recuperar seu conteúdo original e confirmar que essa codificação não representa um mecanismo de proteção criptográfica.

Por meio da criação do Pod, verificamos na prática que o Kubernetes conseguiu recuperar as informações armazenadas no Secret e disponibilizá-las ao container por meio das variáveis de ambiente.

Por fim, removemos os recursos utilizados, mantendo o ambiente local organizado.

Essa atividade complementa os estudos sobre variáveis de ambiente e segurança de credenciais, demonstrando como o Kubernetes permite separar informações sensíveis dos manifestos de configuração da aplicação.