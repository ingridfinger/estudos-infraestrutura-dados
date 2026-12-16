# 🛡️₊˚⊹ Aula 01 - Ambientes de desenvolvimento

> 🌷 Entendendo a separação entre desenvolvimento, homologação e produção e sua importância na segurança e estabilidade dos sistemas.

---

## 🩷 1. O que são ambientes?

Ambientes são espaços separados utilizados durante o ciclo de desenvolvimento e disponibilização de um sistema.

Essa separação permite que alterações sejam desenvolvidas e testadas antes de chegarem aos usuários, reduzindo o risco de erros na aplicação e nos dados utilizados na operação real.

Os três ambientes mais comuns são:

| Ambiente | Sigla | Finalidade |
| :--- | :--- | :--- |
| Desenvolvimento | DEV | Implementar e testar alterações. |
| Homologação | HML | Validar alterações antes da publicação. |
| Produção | PRD | Executar o sistema utilizado pelos usuários. |

## 🧩 2. Ambiente de Desenvolvimento (DEV)

É o ambiente utilizado pelos desenvolvedores para implementar funcionalidades, corrigir erros e realizar testes iniciais.

Nesse ambiente, a equipe pode experimentar alterações sem interferir diretamente na versão utilizada pelos usuários.

## 🔍 3. Ambiente de Homologação (HML)

É utilizado para validar as alterações desenvolvidas antes de sua disponibilização em produção.

Nessa etapa, são realizados testes para verificar se as funcionalidades estão funcionando corretamente e se as mudanças não prejudicaram outras partes do sistema.

## 🚀 4. Ambiente de Produção (PRD)

É o ambiente no qual o sistema está efetivamente disponível para utilização.

Ele exige cuidados especiais, pois pode trabalhar com dados reais e atender diretamente aos usuários.

Alterações nesse ambiente devem seguir os procedimentos de aprovação e publicação definidos pela equipe.

## 🔄 5. Fluxo entre os ambientes

Um fluxo comum de disponibilização de alterações é:

**DEV → HML → PRD**

1. A alteração é desenvolvida e testada em DEV.
2. Depois, é encaminhada para HML, onde passa por validações.
3. Após a aprovação, pode ser disponibilizada em PRD.

## 💾 6. Bancos de dados e ambientes

Cada ambiente pode utilizar uma base de dados separada.

- **DEV:** banco utilizado durante o desenvolvimento.
- **HML:** banco utilizado durante os testes de homologação.
- **PRD:** banco utilizado na operação real.

Uma cópia do banco de produção pode ser utilizada para preparar outros ambientes, mas precisa seguir as políticas de segurança e proteção de dados do setor.

Quando houver informações pessoais, podem ser necessários dados fictícios ou processos de mascaramento adequados.

## 🔐 7. Cuidados com produção

Testar diretamente em produção pode provocar problemas como:

- Alteração ou exclusão acidental de dados;
- Falhas em funcionalidades utilizadas pelos usuários;
- Indisponibilidade do sistema;
- Necessidade de recuperação de dados;
- Maior dificuldade para investigar e corrigir problemas.

Por isso, a separação dos ambientes é uma medida importante para reduzir riscos.

## 🩷 8. Backup x Ambiente de teste

Embora estejam relacionados à segurança, possuem finalidades diferentes.

| Conceito | Finalidade |
| :--- | :--- |
| Backup | Permitir a recuperação de dados. |
| Ambiente de teste | Permitir experimentar alterações sem afetar a operação real. |

O backup é uma proteção adicional e não substitui a utilização de ambientes separados.

## 📝 9. Resumo da aula

- DEV é utilizado para desenvolver e testar alterações.
- HML é utilizado para validar alterações antes da publicação.
- PRD é o ambiente utilizado pelos usuários.
- O fluxo comum é DEV → HML → PRD.
- Bancos separados ajudam a evitar interferências nos dados de produção.
- Backups permitem recuperar dados, mas não substituem ambientes de teste.
- Alterações em produção exigem cuidados e procedimentos de segurança.

---
