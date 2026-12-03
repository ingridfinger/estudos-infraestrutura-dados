# Aula 01 — Prática: Simulação de ambientes 🎀

> 🌷 Simulando a separação entre desenvolvimento, homologação e produção, identificando riscos de configuração e cuidados com credenciais.

---

## 🩷 1. Objetivo da prática

Esta prática teve como objetivo reforçar os conceitos de ambientes de desenvolvimento, homologação e produção, compreendendo a importância de manter aplicações, bancos de dados e credenciais separados.

Para isso, utilizamos um cenário fictício inspirado em um sistema que possui diferentes ambientes de execução.

## 🧩 2. Simulando os ambientes

Imagine que estamos trabalhando em um sistema chamado Vale Renda e precisamos configurar os bancos de dados utilizados em cada ambiente.

A configuração esperada é:

| Ambiente | Banco de dados |
| :--- | :--- |
| DEV | `vale_renda_dev` |
| HML | `vale_renda_hml` |
| PRD | `vale_renda_prod` |

Cada banco possui uma finalidade específica:

- **DEV:** utilizado durante o desenvolvimento e os testes iniciais.
- **HML:** utilizado para validar as alterações antes da publicação.
- **PRD:** utilizado na operação real do sistema.

## 💻 3. Identificando o ambiente correto

**Situação:** uma desenvolvedora está criando uma nova funcionalidade para a tela de cadastro.

O ambiente escolhido deve ser o DEV, pois permite desenvolver e testar alterações sem interferir diretamente na aplicação utilizada pelos usuários.

Depois de concluída, a funcionalidade pode ser encaminhada para homologação e, após a validação e aprovação, disponibilizada em produção.

## ⚠️ 4. Identificando riscos de configuração

**Situação:** uma aplicação executada em DEV está configurada incorretamente e utiliza o banco `vale_renda_prod`.

Essa configuração representa um risco porque operações realizadas durante os testes podem afetar os dados reais utilizados pelo sistema.

Por exemplo, uma exclusão de registros realizada durante um teste poderia atingir informações de produção.

### Como evitar esse problema?

- Separar os bancos de dados utilizados por cada ambiente;
- Corrigir as configurações de conexão;
- Controlar as permissões de acesso;
- Utilizar credenciais específicas para cada ambiente;
- Manter backups para possibilitar a recuperação de dados.

Uma aplicação em DEV deve utilizar o banco `vale_renda_dev`, evitando conexões indevidas com a base de produção.

## 🔐 5. Controle de permissões

Outro ponto importante é limitar os acessos aos recursos do sistema.

Cada usuário deve possuir somente as permissões necessárias para realizar suas atividades.

Esse conceito é conhecido como **Princípio do Menor Privilégio (Principle of Least Privilege)**.

Por exemplo, um desenvolvedor que trabalha no ambiente DEV não precisa ter acesso irrestrito ao banco de produção.

O controle de permissões ajuda a reduzir os riscos de alterações indevidas e exposição de informações.

## 🔑 6. Protegendo credenciais com Secrets

Durante a prática, também discutimos onde devem ser armazenadas as credenciais utilizadas pela aplicação para acessar o banco de dados.

As senhas não devem ser escritas diretamente no código PHP nem armazenadas em arquivos públicos no GitHub.

Uma alternativa é utilizar mecanismos seguros de gerenciamento de segredos, como os **Secrets do Kubernetes**.

Exemplo de organização:

| Ambiente | Secret |
| :--- | :--- |
| DEV | `db-credentials-dev` |
| HML | `db-credentials-hml` |
| PRD | `db-credentials-prd` |

Dessa forma, cada ambiente pode utilizar suas próprias credenciais.

**Observação:** Secrets também precisam de controle de acesso e configurações adequadas de segurança. Sua existência, por si só, não garante proteção completa das informações.

## 💾 7. Backup x Ambiente de teste

Durante a discussão, reforçamos que backup e ambiente de teste possuem finalidades diferentes.

| Conceito | Finalidade |
| :--- | :--- |
| Backup | Permitir a recuperação de dados em caso de perda ou problema. |
| Ambiente de teste | Permitir experimentar alterações sem afetar a operação real. |

O backup é uma proteção adicional, mas não substitui a separação dos ambientes.

Também é importante lembrar que cópias de bancos de produção podem conter dados pessoais e precisam seguir as políticas de segurança do setor.

## 📝 8. Conclusão da prática

A simulação permitiu compreender que a separação dos ambientes envolve mais do que utilizar diferentes versões da aplicação.

Também é necessário garantir que cada ambiente possua suas próprias configurações, conexões com bancos de dados e credenciais.

Os principais aprendizados foram:

- DEV é utilizado para desenvolver e realizar testes iniciais.
- HML é utilizado para validar alterações.
- PRD é utilizado na operação real do sistema.
- Cada ambiente deve utilizar o banco de dados correspondente.
- Configurações incorretas podem provocar alterações em dados reais.
- O princípio do menor privilégio limita os acessos aos recursos.
- Secrets permitem gerenciar credenciais de maneira mais segura.
- Backups ajudam na recuperação de dados, mas não substituem ambientes separados.

---
