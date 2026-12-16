# 📊₊˚⊹ Aula 02 - Prática: Instalação e configuração com Docker

## 1. Objetivo

Instalar e executar o Apache Superset utilizando Docker Compose, configurando seus serviços e verificando a comunicação entre a aplicação, o worker, o Redis e o banco de metadados PostgreSQL.

O MySQL já existente foi preservado para ser utilizado futuramente como fonte externa de dados.

## 2. Ambiente utilizado

- Sistema operacional: Windows.
- Terminal: PowerShell.
- Docker: versão 29.9.3.
- Docker Compose: versão 5.7.1.
- Apache Superset: versão 6.1.0.
- Imagem: `apachesuperset.docker.scarf.sh/apache/superset:latest`.
- PostgreSQL: imagem `postgres:17`.
- Redis: imagem `redis:7`.
- MySQL existente: container `mysql-aula04`, imagem `mysql:8.4`.

## 3. Organização do projeto

A estrutura utilizada foi:

```text
estudos-infraestrutura-dados/
└── apache-superset/
    ├── aulas/
    ├── praticas/
    └── instalacao/
        ├── docker-compose-image-tag.yml
        └── docker/
            ├── .env
            ├── requirements-local.txt
            └── superset_config.py
```

O repositório oficial do Apache Superset foi clonado com:

```powershell
git clone --depth 1 https://github.com/apache/superset.git instalacao
```

Foi escolhido o arquivo `docker-compose-image-tag.yml`, que utiliza uma imagem pronta do Superset.

## 4. Verificação do Docker

Foram verificadas as versões instaladas:

```powershell
docker --version
docker compose version
```

Também foi verificado se a porta 8088 estava disponível:

```powershell
Test-NetConnection localhost -Port 8088
```

A porta estava livre antes da instalação.

## 5. Preparação das configurações

O arquivo `docker/.env` foi utilizado para configurar as variáveis de ambiente.

Foram geradas credenciais aleatórias e exclusivas para os serviços, sem reutilizar senhas pessoais.

As variáveis de senha e a chave secreta foram configuradas sem compartilhar seus valores.

Também foram removidas as variáveis `PYTHONPATH` e `SUPERSET_ENV` que apontavam para configurações de desenvolvimento incompatíveis com a imagem pronta utilizada.

A validação inicial do Compose foi realizada com:

```powershell
docker compose -f docker-compose-image-tag.yml config --quiet
```

## 6. Inicialização dos serviços

O ambiente foi iniciado com:

```powershell
docker compose -f docker-compose-image-tag.yml up -d
```

Foram inicializados os serviços:

- `superset_app`: aplicação web.
- `superset_init`: inicialização e preparação do ambiente.
- `superset_worker`: execução de tarefas assíncronas.
- `superset_worker_beat`: agendamento de tarefas.
- `superset_db`: banco PostgreSQL utilizado para metadados.
- `superset_cache`: serviço Redis.

O MySQL existente permaneceu em execução, sem ser recriado ou utilizado como banco de metadados.

## 7. Ajustes realizados durante a instalação

### 7.1. Dependência do PostgreSQL nos workers

Inicialmente, os workers apresentaram o erro:

```text
ModuleNotFoundError: No module named 'psycopg2'
```

Foi criado o arquivo `docker/requirements-local.txt` com a dependência necessária:

```text
psycopg2-binary==2.9.9
```

O mecanismo de instalação de dependências locais do Superset foi utilizado para disponibilizar essa dependência aos workers.

### 7.2. Configuração do Redis no Celery

Foi identificado que a configuração padrão do Celery utilizava SQLite:

```text
Broker: sqla+sqlite:///celerydb.sqlite
Backend: db+sqlite:///celery_results.sqlite
```

Essa configuração impedia que o healthcheck do worker obtivesse a resposta esperada pelo comando `inspect ping`.

Para corrigir o problema, foi criado o arquivo `docker/superset_config.py`.

A configuração personalizada manteve as tarefas, importações, agenda e parâmetros padrão do worker, alterando o broker e o backend para Redis:

```python
from celery.schedules import crontab

class CeleryConfig:
    broker_url = "redis://redis:6379/0"

    imports = (
        "superset.sql_lab",
        "superset.tasks.scheduler",
        "superset.tasks.thumbnails",
        "superset.tasks.cache",
        "superset.tasks.slack",
    )

    result_backend = "redis://redis:6379/1"

    worker_prefetch_multiplier = 1
    task_acks_late = False

    task_annotations = {
        "sql_lab.get_sql_results": {
            "rate_limit": "100/s",
        },
    }

    beat_schedule = {
        "reports.scheduler": {
            "task": "reports.scheduler",
            "schedule": crontab(minute="*", hour="*"),
            "options": {"expires": 604800},
        },
        "reports.prune_log": {
            "task": "reports.prune_log",
            "schedule": crontab(minute=0, hour=0),
        },
    }

CELERY_CONFIG = CeleryConfig
```

Foram utilizados dois bancos lógicos do Redis:

- Banco 0: mensagens do Celery.
- Banco 1: resultados das tarefas.

No arquivo `docker/.env`, foi adicionada a variável:

```text
SUPERSET_CONFIG_PATH=/app/docker/superset_config.py
```

Assim, os containers puderam carregar a configuração personalizada.

## 8. Aplicação das alterações

A sintaxe do arquivo Python foi verificada com:

```powershell
docker exec superset_worker python -m py_compile /app/docker/superset_config.py
```

O Compose também foi validado:

```powershell
docker compose -f docker-compose-image-tag.yml config --quiet
```

Após a validação, os serviços foram recriados:

```powershell
docker compose -f docker-compose-image-tag.yml up -d --force-recreate superset superset-worker superset-worker-beat
```

## 9. Verificação dos serviços

O estado dos containers foi conferido com:

```powershell
docker compose -f docker-compose-image-tag.yml ps
```

A aplicação e o worker apresentaram o estado `healthy`.

Também foi confirmado que a configuração personalizada estava carregada:

```text
Loaded your LOCAL configuration at [/app/docker/superset_config.py]
```

A configuração efetiva do Celery foi verificada com:

```powershell
docker exec superset_worker python -c "from superset.tasks.celery_app import app; print('Broker:', app.conf.broker_url); print('Backend:', app.conf.result_backend)"
```

Resultados:

```text
Broker: redis://redis:6379/0
Backend: redis://redis:6379/1
```

## 10. Testes finais

### Teste 1 — Comunicação do worker

```powershell
docker exec superset_worker celery -A superset.tasks.celery_app:app inspect ping
```

Resultado:

```text
-> celery@<identificador-do-container>: OK
    pong

1 node online.
```

### Teste 2 — Comunicação com Redis

```powershell
docker exec superset_cache redis-cli ping
```

Resultado:

```text
PONG
```

Os dois testes foram concluídos com sucesso.

## 11. Resultado

O Apache Superset foi instalado e iniciado com Docker Compose.

A aplicação web está acessível em:

```text
http://localhost:8088
```

O acesso à interface foi testado com sucesso.

A comunicação entre o worker e o Redis também foi confirmada. O PostgreSQL permanece responsável pelos metadados do Superset, enquanto o Redis atende às necessidades de mensageria e armazenamento de resultados do Celery.

O container MySQL `mysql-aula04` foi preservado e continuará sendo utilizado como fonte externa de dados nas próximas aulas.

**Prática concluída com sucesso.** 🎀