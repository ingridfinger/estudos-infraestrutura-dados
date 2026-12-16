# 📊₊˚⊹ Prática 09 - Usuários, Permissões e Segurança

## 🎯 Objetivo

Explorar as configurações de gerenciamento de usuários, papéis, grupos e segurança do Apache Superset, identificando como o sistema organiza os acessos e registra as atividades realizadas.

A prática foi realizada no Apache Superset 6.1.0, utilizando o ambiente local já configurado.

## 1. List Users — Gerenciamento de Usuários

Na seção **Settings → List Users**, foi explorada a listagem de usuários cadastrados no sistema.

Durante a consulta, foram identificados os seguintes campos:

| Campo | Descrição |
|---|---|
| First Name | Primeiro nome do usuário. |
| Last Name | Sobrenome do usuário. |
| Username | Nome de usuário utilizado para acesso. |
| Email | Endereço de e-mail cadastrado. |
| Is Active | Indica se a conta está ativa. |
| Role | Papel que define as permissões do usuário. |
| Groups | Grupos aos quais o usuário está associado. |

A listagem permite consultar as contas existentes e verificar seus respectivos papéis e status.

**Observação:** foram registrados apenas os nomes e as descrições dos campos, sem expor valores específicos das contas.

## 2. List Roles — Papéis e Permissões

Na seção **Settings → List Roles**, foram identificadas cinco Roles disponíveis:

- `Admin`
- `Alpha`
- `Gamma`
- `Public`
- `sql_lab`

Durante a exploração, foram abertas as configurações das Roles Gamma e Admin, sem realizar alterações.

### Role Gamma

Na edição da Role Gamma, foram observados os campos:

- Role Name;
- Permissions;
- Users;
- Groups.

A lista de usuários associados estava vazia, indicando que nenhum usuário estava vinculado diretamente a essa Role naquele momento.

Também foram identificadas permissões relacionadas à visualização de dashboards e à consulta de datasets.

### Role Admin

Na edição da Role Admin, foi observado um conjunto amplo de permissões, incluindo permissões relacionadas ao gerenciamento de usuários (`can manage users`).

Essa observação demonstra que a Role Admin possui privilégios administrativos mais abrangentes.

**Observação:** as permissões foram apenas consultadas. Nenhuma foi adicionada ou removida.

## 3. List Groups — Gerenciamento de Grupos

Na seção **Settings → List Groups**, foi identificada a ausência de grupos cadastrados.

A tela apresentou a mensagem:

`No groups yet`

Os grupos permitem organizar usuários e associar papéis (Roles), facilitando o gerenciamento de acessos no ambiente.

Nenhum grupo foi criado durante a prática.

## 4. Action Log — Registro de Atividades

Na seção **Settings → Action Log**, foram observados registros das atividades realizadas no Apache Superset.

Entre as informações disponíveis estavam:

| Campo | Descrição |
|---|---|
| User | Usuário responsável pela atividade. |
| Action | Ação registrada no sistema. |
| Duration Ms | Duração da operação em milissegundos. |
| Dashboard ID | Identificador do dashboard relacionado, quando aplicável. |
| Slice ID | Identificador do gráfico relacionado, quando aplicável. |
| JSON | Informações adicionais sobre a atividade. |
| Referrer | Página de origem da ação. |
| Dttm | Data e horário do registro. |

Foram identificadas atividades como `welcome`, `get_list` e `DashboardRestApi.get_list`.

A tela apresentava **1.585 registros** no momento da consulta.

O Action Log é útil para auditoria e monitoramento, pois permite acompanhar atividades realizadas no sistema.

## 5. Row Level Security — Segurança em Nível de Linha

Na seção **Settings → Row Level Security**, foi identificada a ausência de regras cadastradas.

A tela apresentou a mensagem:

`No Rules yet`

O Row Level Security (RLS) permite restringir os registros que determinados usuários podem visualizar, de acordo com condições definidas.

Por exemplo, em um cenário hipotético, seria possível configurar uma regra para que um usuário visualizasse somente os funcionários de determinado setor.

Nenhuma regra foi criada ou modificada durante a exploração.

## 6. Resultado da Prática

A exploração permitiu identificar a configuração atual de usuários, papéis, grupos e recursos de segurança do ambiente.

| Recurso | Resultado observado |
|---|---|
| Usuários | Listagem e campos de cadastro identificados. |
| Roles | 5 Roles cadastradas. |
| Grupos | Nenhum grupo cadastrado. |
| Action Log | 1.585 registros de atividades. |
| Row Level Security | Nenhuma regra cadastrada. |

Durante toda a prática, as configurações foram apenas consultadas, sem alterações nos usuários, nas permissões, nos grupos ou nas regras de segurança.

## 7. Conclusão

A prática permitiu conhecer os principais recursos de gerenciamento de acessos e segurança do Apache Superset.

Foi possível observar como as Roles organizam permissões, como os grupos podem facilitar a administração de usuários, como o Action Log registra atividades e como o Row Level Security permite restringir a visualização de dados.

Esses recursos são importantes para garantir que cada usuário tenha acesso somente às funcionalidades e informações necessárias para suas atividades, contribuindo para a segurança e o controle do ambiente.