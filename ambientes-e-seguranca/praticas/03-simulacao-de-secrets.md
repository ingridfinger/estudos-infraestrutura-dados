# 🛡️₊˚⊹ Prática 03 — Simulação de Secrets no Kubernetes

> 🌷 Criando Secrets, utilizando credenciais como variáveis de ambiente em um Pod e verificando seu funcionamento no Kubernetes local.

---

## 🩷 1. Objetivo da prática

O objetivo foi criar um Secret no Kubernetes, armazenar credenciais fictícias e disponibilizá-las para um container por meio de variáveis de ambiente.

A prática foi realizada no cluster local do Docker Desktop.

## 🖥️ 2. Verificando o ambiente

Primeiro, verificamos o contexto utilizado pelo kubectl:

```powershell
kubectl config current-context
```

Resultado:

```text
docker-desktop
```

Em seguida, consultamos os Nodes:

```powershell
kubectl get nodes
```

Resultado:

```text
NAME                    STATUS   ROLES           AGE   VERSION
desktop-control-plane   Ready    control-plane   ...   v1.36.1
```

O status `Ready` confirmou que o Node estava disponível.

## 🔐 3. Criando o Secret

Criamos um Secret chamado `mysql-credentials`, contendo um usuário e uma senha fictícios.

Comando utilizado:

```powershell
kubectl create secret generic mysql-credentials --from-literal=username=app_user --from-literal=password=senha-ficticia
```

Resultado:

```text
secret/mysql-credentials created
```

O comando criou um Secret do tipo `Opaque`, com duas chaves:

- `username`: `app_user`
- `password`: `senha-ficticia`

## 🔎 4. Verificando o Secret

Para listar os Secrets existentes no Namespace padrão, executamos:

```powershell
kubectl get secrets
```

Resultado:

```text
NAME                TYPE     DATA   AGE
mysql-credentials   Opaque   2      ...
```

A coluna `DATA` indicou que o Secret possuía duas chaves.

Depois, consultamos seus detalhes:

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

O comando mostrou os nomes das chaves e o tamanho dos valores, sem exibir o conteúdo das credenciais.

## 🌸 5. Visualizando os valores em Base64

Para observar como o Kubernetes representava os valores do Secret, executamos:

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

Os valores estavam codificados em Base64.

### Decodificando os valores

Utilizamos o PowerShell para recuperar o conteúdo original:

```powershell
[System.Text.Encoding]::UTF8.GetString(
    [System.Convert]::FromBase64String("YXBwX3VzZXI=")
)
```

Resultado:

```text
app_user
```

Para a senha:

```powershell
[System.Text.Encoding]::UTF8.GetString(
    [System.Convert]::FromBase64String("c2VuaGEtZmljdGljaWE=")
)
```

Resultado:

```text
senha-ficticia
```

Essa etapa demonstrou que Base64 é uma codificação, não um mecanismo de criptografia.

## 🐳 6. Criando um Pod que utiliza o Secret

Criamos o arquivo `pod-secret.yaml` com a configuração de um Pod que utiliza o Secret por meio de `secretKeyRef`.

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

### Aplicando o manifesto

Para criar o Pod, executamos:

```powershell
kubectl apply -f ambientes-e-seguranca/praticas/pratica-03-secrets/pod-secret.yaml
```

Resultado:

```text
pod/pod-secret created
```

## ⚙️ 7. Verificando o funcionamento do Pod

Consultamos o estado do Pod:

```powershell
kubectl get pod pod-secret
```

Resultado:

```text
NAME         READY   STATUS    RESTARTS   AGE
pod-secret   1/1     Running   0          ...
```

O status `Running` indicou que o Pod estava em execução, enquanto `1/1` confirmou que o container estava pronto.

### Consultando as variáveis de ambiente

Para verificar se o usuário havia sido disponibilizado corretamente, executamos:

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

As duas consultas retornaram os valores esperados.

Isso confirmou que o Kubernetes conseguiu recuperar as informações do Secret e disponibilizá-las ao container por meio das variáveis de ambiente.

## 🧹 8. Removendo os recursos criados

Após concluir os testes, realizamos a limpeza do ambiente.

### Removendo o Pod

```powershell
kubectl delete pod pod-secret
```

Resultado:

```text
pod "pod-secret" deleted from default namespace
```

### Removendo o Secret

```powershell
kubectl delete secret mysql-credentials
```

Resultado:

```text
secret "mysql-credentials" deleted from default namespace
```

### Conferindo a limpeza

Por fim, executamos:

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

Isso confirmou que os recursos criados durante a prática foram removidos.

## 📝 9. Conclusão

A prática permitiu compreender como criar e consultar Secrets no Kubernetes e como disponibilizar suas informações para containers utilizando `secretKeyRef`.

Também foi possível observar os valores codificados em Base64 e confirmar que essa codificação não representa criptografia.

Ao final, verificamos que o Pod recebeu corretamente as variáveis de ambiente e removemos os recursos utilizados nos testes.

---
