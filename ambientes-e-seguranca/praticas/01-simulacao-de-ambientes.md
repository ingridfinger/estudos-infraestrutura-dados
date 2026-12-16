# 🛡️₊˚⊹ Prática 01 - Simulação de ambientes

> 🌷 Simulando a separação entre desenvolvimento, homologação e produção, identificando riscos de configuração e cuidados com credenciais.

---

## 1. Objetivo da prática

Esta prática teve como objetivo reforçar os conceitos de ambientes de desenvolvimento, homologação e produção, compreendendo a importância de manter aplicações, bancos de dados e credenciais separados.

Por meio de um cenário fictício, foram analisadas situações relacionadas à configuração dos ambientes, aos riscos de acesso indevido e às medidas que ajudam a preservar a segurança e a integridade dos dados.

## 2. Cenário utilizado

Imagine que estamos trabalhando em um sistema chamado **Vale Renda**, que possui diferentes ambientes de execução.

Cada ambiente utiliza um banco de dados próprio, de acordo com sua finalidade.

| Ambiente | Banco de dados | Finalidade |
| :--- | :--- | :--- |
| DEV | `vale_renda_dev` | Desenvolvimento e testes iniciais. |
| HML | `vale_renda_hml` | Validação das alterações. |
| PRD | `vale_renda_prod` | Operação real do sistema. |

Essa separação permite que alterações sejam desenvolvidas e testadas sem interferir diretamente nos dados utilizados pelos usuários.

## 3. Identificando o ambiente correto

**Situação:** uma desenvolvedora está criando uma nova funcionalidade para a tela de cadastro do sistema Vale Renda.

Antes de iniciar o desenvolvimento, é necessário identificar qual ambiente deve ser utilizado.

O ambiente adequado é o **DEV**, pois permite implementar funcionalidades, corrigir erros e realizar testes iniciais sem interferir diretamente na aplicação em produção.

Depois de concluída, a alteração pode seguir o fluxo:

**DEV → HML → PRD**

1. **DEV:** a funcionalidade é desenvolvida e passa pelos testes iniciais.
2. **HML:** a equipe valida o funcionamento da alteração.
3. **PRD:** após a aprovação, a funcionalidade é disponibilizada aos usuários.

Esse processo ajuda a identificar problemas antes que as alterações cheguem ao ambiente real.

## 4. Identificando riscos de configuração

**Situação:** uma aplicação executada em DEV está configurada incorretamente e utiliza o banco de dados `vale_renda_prod`.

Essa configuração representa um risco porque operações realizadas durante os testes podem afetar os dados reais utilizados pelo sistema.

Por exemplo, uma exclusão de registros realizada durante um teste poderia atingir informações de produção.

### 4.1. Quais são os possíveis riscos?

- Alteração indevida de informações reais;
- Exclusão acidental de registros;
- Interrupção de processos importantes;
- Comprometimento da integridade dos dados;
- Necessidade de recuperação de informações por meio de backups.

### 4.2. Como evitar esse problema?

Algumas medidas ajudam a prevenir esse tipo de situação:

- Separar os bancos de dados utilizados por cada ambiente;
- Conferir as configurações de conexão da aplicação;
- Utilizar credenciais específicas para cada ambiente;
- Controlar as permissões de acesso;
- Evitar conexões desnecessárias entre DEV e PRD;
- Manter backups para possibilitar a recuperação de dados.

Uma aplicação em DEV deve utilizar o banco `vale_renda_dev`, evitando conexões indevidas com a base de produção.

## 5. Controle de permissões

Outro ponto importante é limitar o acesso aos recursos do sistema.

Cada usuário deve possuir somente as permissões necessárias para realizar suas atividades.

Esse conceito é conhecido como **Princípio do Menor Privilégio (Principle of Least Privilege)**.

**Exemplo:**

Um desenvolvedor que trabalha no ambiente DEV precisa acessar os recursos necessários para desenvolver e testar a aplicação.

Entretanto, isso não significa que ele precise ter acesso irrestrito ao banco de produção.

O controle de permissões ajuda a reduzir os riscos de:

- Alterações indevidas;
- Exclusão acidental de informações;
- Acesso não autorizado;
- Exposição de dados sensíveis.

## 6. Protegendo credenciais com Secrets

Durante a prática, também foi analisada a importância de proteger as credenciais utilizadas pela aplicação para acessar os bancos de dados.

As senhas não devem ser escritas diretamente no código PHP nem armazenadas em arquivos públicos no GitHub.

Uma alternativa é utilizar mecanismos de gerenciamento de segredos, como os **Secrets do Kubernetes**.

### 6.1. Separação de credenciais por ambiente

Uma possível organização seria:

| Ambiente | Secret |
| :--- | :--- |
| DEV | `db-credentials-dev` |
| HML | `db-credentials-hml` |
| PRD | `db-credentials-prd` |

Dessa forma, cada ambiente pode utilizar suas próprias credenciais, evitando o compartilhamento desnecessário de acessos.

### 6.2. Cuidados com os Secrets

Embora os Secrets sejam recursos destinados ao gerenciamento de informações sensíveis, sua utilização também exige medidas de segurança.

É importante:

- Controlar quem pode consultar e modificar os Secrets;
- Utilizar permissões adequadas;
- Evitar publicar credenciais em manifestos YAML;
- Configurar mecanismos de proteção para os dados armazenados;
- Não expor senhas em logs ou mensagens de erro.

A existência de um Secret, por si só, não garante proteção completa das informações.

## 7. Backup x Ambiente de teste

Durante a discussão, reforçamos que backup e ambiente de teste possuem finalidades diferentes.

| Conceito | Finalidade |
| :--- | :--- |
| Backup | Permitir a recuperação de dados em caso de perda ou corrupção. |
| Ambiente de teste | Permitir experimentar alterações sem afetar a operação real. |

O backup é uma proteção adicional, mas não substitui a separação dos ambientes.

Também é importante lembrar que cópias de bancos de produção podem conter dados pessoais e precisam seguir as políticas de segurança e proteção de dados do setor.

Quando necessário, devem ser utilizados dados fictícios ou processos adequados de anonimização e mascaramento.

## 8. Conclusão da prática

A simulação permitiu compreender que a separação dos ambientes envolve mais do que utilizar diferentes versões da aplicação.

Também é necessário garantir que cada ambiente possua suas próprias configurações, conexões com bancos de dados e credenciais.

Os principais aprendizados foram:

- DEV é utilizado para desenvolver e realizar testes iniciais.
- HML é utilizado para validar alterações.
- PRD é utilizado na operação real do sistema.
- Cada ambiente deve utilizar o banco de dados correspondente.
- Configurações incorretas podem provocar alterações em dados reais.
- O princípio do menor privilégio limita os acessos aos recursos.
- Secrets permitem gerenciar credenciais, mas precisam de proteção adicional.
- Backups ajudam na recuperação de dados, mas não substituem ambientes separados.