# 📊₊˚⊹ Aula 09 - Usuários, Permissões e Segurança

## 1. Gerenciamento de usuários

O gerenciamento de usuários consiste em administrar as pessoas que podem acessar o Apache Superset.

Em um ambiente de trabalho, diferentes pessoas podem precisar utilizar o sistema, mas nem todas devem ter os mesmos acessos.

Exemplos:
- **Administrador:** pode configurar o sistema e gerenciar usuários.
- **Analista:** pode criar gráficos e dashboards.
- **Gestor:** pode precisar apenas visualizar dashboards e indicadores.

Cada pessoa possui sua própria conta, permitindo controlar seu acesso individualmente.

O gerenciamento de usuários é importante para evitar acessos irrestritos e proteger informações e configurações do sistema.

## 2. Autenticação

A autenticação é o processo de verificar a identidade de uma pessoa antes de permitir que ela acesse o Apache Superset.

Normalmente, o acesso acontece por meio de uma tela de login, na qual o usuário informa suas credenciais.

**Exemplo:**

Imagine que três pessoas trabalham com os dados de uma organização. Cada uma possui sua própria conta e utiliza suas credenciais para acessar o sistema.

Dessa forma, o Superset consegue identificar quem está acessando.

A autenticação é importante porque:
- Identifica quem está acessando o sistema.
- Evita acessos sem autorização.
- Permite associar permissões específicas a cada usuário.
- Ajuda a proteger os dados e recursos disponíveis.

### Autenticação x Autorização

- **Autenticação:** verifica quem você é.
- **Autorização:** determina o que você pode acessar ou fazer.

## 3. Roles (papéis)

Uma Role é um conjunto de permissões atribuído a um usuário.

Em vez de configurar individualmente tudo o que cada pessoa pode fazer, podemos utilizar papéis que agrupam permissões.

O Apache Superset possui algumas Roles predefinidas:

- **Admin:** possui amplos privilégios de administração.
- **Alpha:** possui permissões para trabalhar com recursos de dados e visualizações.
- **Gamma:** possui acesso mais restrito, geralmente voltado à consulta de conteúdos disponibilizados.

As permissões efetivas dependem das permissões associadas a cada papel e das configurações do ambiente.

Um usuário pode possuir mais de uma Role, e suas permissões efetivas dependem da combinação dos papéis atribuídos.

### Vantagens das Roles

- Facilitam o gerenciamento de usuários.
- Evitam configurar permissões repetidamente.
- Ajudam a organizar os níveis de acesso.
- Permitem aplicar regras de acesso de maneira mais consistente.

## 4. Permissões

As permissões determinam quais ações um usuário pode realizar dentro do Apache Superset.

Enquanto as Roles agrupam permissões, são as permissões que definem efetivamente o que cada usuário pode fazer.

Exemplos de permissões:
- Visualizar dashboards.
- Criar gráficos e visualizações.
- Acessar o SQL Lab.
- Consultar datasets.
- Criar ou editar datasets.
- Gerenciar usuários e configurações.

**Exemplo:**

Um analista pode precisar criar gráficos e dashboards, mas não precisa administrar contas de outros usuários.

Nesse caso, podemos conceder as permissões necessárias para seu trabalho sem fornecer acesso administrativo completo.

### Princípio do menor privilégio

Uma boa prática de segurança é conceder a cada usuário somente as permissões necessárias para realizar suas atividades.

Isso reduz os riscos de alterações indevidas e acessos desnecessários.

## 5. Acesso a dashboards e datasets

O Apache Superset permite controlar o acesso aos conteúdos e dados disponíveis no sistema.

Nem todos os usuários precisam visualizar os mesmos dashboards ou acessar os mesmos datasets.

### Diferença entre dashboards e datasets

- **Dashboards:** painéis que reúnem gráficos e indicadores para facilitar a análise dos dados.
- **Datasets:** estruturas de dados utilizadas pelo Superset para criar gráficos e visualizações.

**Exemplo:**

Uma organização possui dashboards de Recursos Humanos, Financeiro e Indicadores Sociais.

Um funcionário de Recursos Humanos pode precisar acessar apenas os indicadores relacionados à sua área, enquanto um gestor financeiro precisa consultar informações financeiras.

O controle de acesso ajuda a evitar que usuários visualizem informações que não fazem parte de suas responsabilidades.

É importante lembrar que restringir o acesso a um dashboard não substitui a proteção dos próprios dados. Também é necessário considerar as permissões dos datasets e das fontes de dados.

## 6. Segurança dos dados

A segurança dos dados envolve proteger as informações utilizadas no Apache Superset contra acessos, alterações ou exposições não autorizadas.

Alguns cuidados importantes:

- **Credenciais seguras:** utilizar senhas fortes e proteger informações de conexão com os bancos de dados.
- **Controle de acesso:** conceder somente as permissões necessárias para cada usuário.
- **Proteção das conexões:** utilizar conexões seguras quando aplicável.
- **Dados sensíveis:** evitar expor informações pessoais ou confidenciais em dashboards.
- **Atualizações:** manter o Superset e suas dependências atualizados para reduzir vulnerabilidades.

### Exemplo prático

Imagine que um dashboard apresenta informações de beneficiários de programas sociais.

Se ele exibir nomes, documentos e outros dados pessoais sem necessidade, poderá expor informações que deveriam ser protegidas.

Uma alternativa seria apresentar indicadores agregados, como a quantidade de beneficiários por município, sem identificar individualmente cada pessoa.

No contexto de órgãos públicos, também é importante considerar a **LGPD (Lei Geral de Proteção de Dados Pessoais)**.

## 7. Boas práticas de gerenciamento de acessos

O gerenciamento de acessos deve ser realizado de maneira organizada para garantir que cada usuário tenha apenas os acessos necessários.

Algumas boas práticas são:

1. **Princípio do menor privilégio:** conceder somente as permissões necessárias para cada atividade.
2. **Utilizar Roles:** agrupar permissões em papéis para facilitar a administração.
3. **Revisar acessos regularmente:** verificar se os usuários ainda precisam das permissões que possuem.
4. **Remover acessos desnecessários:** desativar ou remover contas de pessoas que não precisam mais utilizar o sistema.
5. **Proteger credenciais:** nunca compartilhar senhas ou informações de acesso.
6. **Evitar permissões administrativas desnecessárias:** reservar o acesso Admin para quem realmente precisa administrar o sistema.

### Exemplo prático

Imagine que uma pessoa muda de setor dentro da organização.

Antes, ela trabalhava com dados financeiros. Agora, passou a trabalhar com indicadores de Recursos Humanos.

Nesse caso, seus acessos devem ser revisados para refletir suas novas responsabilidades.

## Resumo da aula

| Conceito | Significado |
|---|---|
| Usuários | Pessoas que possuem acesso ao Superset. |
| Autenticação | Verifica a identidade do usuário. |
| Autorização | Define o que o usuário pode fazer. |
| Roles | Agrupam permissões em papéis. |
| Permissões | Determinam as ações permitidas. |
| Controle de acesso | Define quais conteúdos e dados podem ser acessados. |
| Segurança dos dados | Protege informações contra acessos e exposições indevidas. |
| Menor privilégio | Concede somente os acessos necessários. |

## Conclusão

O gerenciamento de usuários, permissões e segurança é fundamental para utilizar o Apache Superset de maneira organizada e segura.

Com o controle adequado de acessos, é possível garantir que cada pessoa utilize somente os recursos necessários para suas atividades, reduzindo riscos e protegendo as informações da organização.