# 🛡️₊˚⊹ Aula 01 - Ambientes de desenvolvimento

> 🌷 Entendendo a separação entre desenvolvimento, homologação e produção e sua importância para a segurança, organização e estabilidade dos sistemas.

---

## 1. O que são ambientes?

Ambientes são espaços separados utilizados durante o ciclo de desenvolvimento, testes e disponibilização de um sistema.

Essa separação permite que alterações sejam desenvolvidas e avaliadas antes de chegarem aos usuários, reduzindo o risco de falhas na aplicação, indisponibilidade de serviços e alterações indevidas nos dados utilizados na operação real.

Em projetos de software, os três ambientes mais comuns são:

| Ambiente | Sigla | Finalidade |
| :--- | :--- | :--- |
| Desenvolvimento | DEV | Implementar funcionalidades, corrigir erros e realizar testes iniciais. |
| Homologação | HML | Validar alterações antes de disponibilizá-las aos usuários. |
| Produção | PRD | Executar o sistema em sua versão oficial, utilizada pelos usuários. |

Cada ambiente possui uma finalidade específica e deve ser utilizado de acordo com a etapa do desenvolvimento.

## 2. Ambiente de Desenvolvimento (DEV)

O ambiente de desenvolvimento é utilizado pelos desenvolvedores durante a implementação e manutenção de um sistema.

É nesse espaço que são realizadas atividades como:

- Criação de novas funcionalidades;
- Correção de erros;
- Alterações no código-fonte;
- Testes iniciais;
- Experimentação de novas configurações.

Nesse ambiente, os desenvolvedores podem realizar alterações com maior liberdade, sem interferir diretamente no sistema utilizado pelos usuários.

**Exemplo:**

Imagine que um desenvolvedor precise adicionar uma nova funcionalidade para cadastrar funcionários em um sistema.

A implementação dessa funcionalidade acontece inicialmente em DEV, onde o código pode ser alterado e testado antes de ser encaminhado para as próximas etapas.

## 3. Ambiente de Homologação (HML)

O ambiente de homologação é utilizado para validar as alterações realizadas durante o desenvolvimento.

Seu objetivo é verificar se o sistema está funcionando conforme o esperado antes que as mudanças sejam disponibilizadas em produção.

Nessa etapa, podem ser realizados:

- Testes funcionais;
- Verificação de novas funcionalidades;
- Identificação de possíveis erros;
- Testes de integração com outros serviços;
- Validação de configurações;
- Verificação de possíveis impactos em funcionalidades existentes.

O ambiente de homologação deve ser configurado de maneira semelhante ao ambiente de produção sempre que possível, permitindo que os testes representem melhor as condições reais de utilização.

**Exemplo:**

Depois de implementar a funcionalidade de cadastro de funcionários em DEV, o desenvolvedor encaminha a alteração para HML.

Nesse ambiente, a equipe verifica se os cadastros estão sendo realizados corretamente, se os dados são armazenados como esperado e se outras funcionalidades continuam funcionando.

Se forem encontrados problemas, as correções devem ser realizadas antes da publicação.

## 4. Ambiente de Produção (PRD)

O ambiente de produção é aquele em que o sistema está efetivamente disponível para utilização.

Ele pode atender usuários reais, executar processos importantes e armazenar informações utilizadas diariamente pela organização.

Por esse motivo, exige cuidados especiais, principalmente em relação à segurança, disponibilidade e integridade dos dados.

Algumas medidas importantes incluem:

- Controlar quem pode acessar e modificar o ambiente;
- Realizar backups periódicos;
- Monitorar o funcionamento do sistema;
- Validar alterações antes da publicação;
- Manter procedimentos de recuperação em caso de falhas;
- Registrar e acompanhar alterações importantes.

Alterações em produção devem seguir os procedimentos de aprovação e publicação definidos pela equipe responsável.

**Exemplo:**

Após a implementação e validação da funcionalidade de cadastro de funcionários, a alteração é aprovada e disponibilizada em PRD.

A partir desse momento, os usuários autorizados podem utilizar a nova funcionalidade no sistema oficial.

## 5. Fluxo entre os ambientes

Um fluxo comum de desenvolvimento e disponibilização de alterações segue esta sequência:

**DEV → HML → PRD**

Cada etapa representa uma fase de validação antes que a alteração chegue ao ambiente utilizado pelos usuários.

### 5.1. Etapas do fluxo

1. **Desenvolvimento (DEV):** a funcionalidade é implementada e passa pelos primeiros testes.
2. **Homologação (HML):** a alteração é encaminhada para validação e testes mais abrangentes.
3. **Produção (PRD):** após a aprovação, a alteração é publicada e disponibilizada aos usuários.

Esse fluxo ajuda a identificar problemas antecipadamente e diminui a possibilidade de que alterações não validadas afetem a operação real.

É importante destacar que o processo pode variar conforme a organização. Algumas equipes utilizam etapas adicionais, como testes automatizados, revisão de código e aprovação formal antes da publicação.

## 6. Bancos de dados e ambientes

Além de separar os ambientes da aplicação, também é importante considerar os bancos de dados utilizados em cada etapa.

Cada ambiente pode possuir uma base de dados própria, evitando que testes e alterações interfiram diretamente nas informações utilizadas em produção.

| Ambiente | Banco de dados | Finalidade |
| :--- | :--- | :--- |
| DEV | Banco de desenvolvimento | Utilizado durante a implementação e os testes iniciais. |
| HML | Banco de homologação | Utilizado para validar funcionalidades e alterações. |
| PRD | Banco de produção | Armazena os dados utilizados na operação real. |

Essa separação ajuda a preservar a integridade das informações e permite que os desenvolvedores realizem testes sem colocar os dados de produção em risco.

### 6.1. Utilização de dados em ambientes de teste

Em algumas situações, uma cópia dos dados de produção pode ser utilizada para preparar os ambientes de desenvolvimento e homologação.

Entretanto, essa prática exige cuidados com a segurança e a proteção de dados.

Quando houver informações pessoais ou confidenciais, podem ser necessários procedimentos como:

- **Anonimização:** remoção da possibilidade de identificar as pessoas relacionadas aos dados.
- **Mascaramento:** substituição ou ocultação de informações sensíveis, preservando características necessárias para os testes.
- **Dados fictícios:** utilização de informações criadas especificamente para simular situações reais.

A escolha depende da finalidade dos testes e das políticas de segurança da organização.

## 7. Cuidados com o ambiente de produção

Realizar testes ou alterações diretamente em produção pode provocar problemas que afetam o funcionamento do sistema e seus usuários.

Entre os principais riscos estão:

- Alteração ou exclusão acidental de dados;
- Falhas em funcionalidades utilizadas pelos usuários;
- Indisponibilidade do sistema;
- Exposição de informações sensíveis;
- Interrupção de processos importantes;
- Maior dificuldade para investigar e corrigir problemas.

Por isso, é importante que as alterações sejam desenvolvidas e validadas previamente, seguindo um processo controlado de publicação.

O acesso ao ambiente de produção também deve ser restrito às pessoas que realmente precisam realizar atividades nesse espaço.

## 8. Backup x Ambiente de teste

Backup e ambiente de teste são conceitos relacionados à segurança e à continuidade dos sistemas, mas possuem finalidades diferentes.

| Conceito | Finalidade |
| :--- | :--- |
| Backup | Criar cópias de segurança para permitir a recuperação de dados em caso de perda ou corrupção. |
| Ambiente de teste | Permitir desenvolver, experimentar e validar alterações sem interferir diretamente na operação real. |

O backup protege os dados contra possíveis perdas, enquanto os ambientes separados ajudam a reduzir os riscos durante o desenvolvimento e a manutenção do sistema.

Portanto, um não substitui o outro. Ambos são importantes para uma estratégia adequada de segurança e continuidade.

## 9. Conclusão

A separação entre desenvolvimento, homologação e produção é uma prática importante na organização do ciclo de vida de um sistema.

Cada ambiente possui uma responsabilidade específica:

- **DEV:** desenvolver e realizar testes iniciais.
- **HML:** validar alterações antes da publicação.
- **PRD:** disponibilizar o sistema para utilização real.

Além disso, manter bancos de dados separados, controlar acessos e utilizar backups são medidas que ajudam a proteger as informações e preservar a estabilidade dos sistemas.

Compreender essa divisão é fundamental para desenvolver e manter aplicações de maneira mais organizada e segura.