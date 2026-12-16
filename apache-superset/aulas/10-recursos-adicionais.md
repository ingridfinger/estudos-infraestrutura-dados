# 📊₊˚⊹ Aula 10 - Recursos Adicionais

## 🎯 Objetivo

Conhecer recursos adicionais do Apache Superset que complementam a criação e o gerenciamento de consultas, gráficos e dashboards, facilitando a organização, a personalização e a reutilização de conteúdos.

## 1. SQL Lab — Recursos adicionais

O SQL Lab possui funcionalidades que ajudam a organizar, armazenar e reutilizar consultas SQL.

Além de executar comandos, podemos utilizar recursos que facilitam o trabalho com consultas frequentes.

### 1.1 Saved Queries (Consultas salvas)

Permite salvar consultas SQL para utilizá-las novamente quando necessário.

Por exemplo, imagine que frequentemente precisamos consultar a quantidade de funcionários por setor.

Em vez de escrever a consulta novamente todas as vezes, podemos salvá-la e recuperá-la posteriormente.

**Vantagens:**
- Reutilizar consultas SQL.
- Evitar escrever os mesmos comandos repetidamente.
- Organizar consultas utilizadas com frequência.
- Facilitar o trabalho em análises recorrentes.

### 1.2 Histórico de consultas

O histórico permite consultar as instruções SQL executadas anteriormente no SQL Lab, facilitando a localização e a recuperação de comandos.

**Vantagens:**
- Consultar comandos executados anteriormente.
- Recuperar consultas.
- Acompanhar atividades realizadas.
- Facilitar a identificação de consultas anteriores.

### 1.3 Diferença entre Saved Queries e Histórico

| Saved Queries | Histórico |
|---|---|
| Armazena consultas que foram salvas. | Registra consultas executadas. |
| Permite organizar consultas para reutilização. | Permite recuperar consultas anteriores. |
| Depende de salvar a consulta. | É baseado nas execuções registradas. |

## 2. Anotações (Annotations)

As **Annotations (Anotações)** são recursos utilizados para adicionar informações e observações relacionadas aos dados apresentados em gráficos.

Elas ajudam a contextualizar acontecimentos que podem influenciar a interpretação de uma análise.

### 2.1 Para que servem?

Imagine que temos um gráfico mostrando a quantidade de atendimentos realizados por mês.

Em determinado mês, ocorreu uma mudança em um programa social que aumentou a procura pelos serviços.

Podemos utilizar uma anotação para registrar esse acontecimento e facilitar a interpretação do gráfico.

### 2.2 Tipos de anotações

- **Event Annotations:** registram acontecimentos específicos em determinado momento.
- **Formula Annotations:** permitem representar informações calculadas por meio de expressões matemáticas.
- **Interval Annotations:** representam períodos ou intervalos de tempo.

A disponibilidade e a forma de utilização dependem da configuração e dos recursos da visualização.

### 2.3 Vantagens das anotações

- Adicionar contexto aos gráficos.
- Destacar acontecimentos importantes.
- Facilitar a interpretação dos dados.
- Relacionar eventos externos com mudanças nos indicadores.

## 3. CSS Templates — Personalização visual

O **CSS (Cascading Style Sheets)** é uma linguagem utilizada para definir a aparência de páginas e elementos de interfaces.

No Apache Superset, os CSS Templates permitem trabalhar com estilos personalizados para modificar a apresentação visual de determinados elementos.

### 3.1 Para que servem?

Podem ser utilizados para personalizar aspectos visuais, como:

- Cores;
- Fontes;
- Bordas;
- Espaçamentos;
- Aparência de elementos.

### 3.2 Exemplo de CSS

```css
body {
    background-color: #fdf2f8;
    font-family: Arial, sans-serif;
}
```

Nesse exemplo:

- `background-color` define a cor de fundo.
- `font-family` define a fonte utilizada.

### 3.3 Cuidados na personalização

- Evitar alterações que prejudiquem a leitura dos dados.
- Manter uma identidade visual consistente.
- Garantir contraste adequado entre texto e fundo.
- Testar as personalizações antes de utilizá-las em um ambiente compartilhado.

## 4. Temas (Themes)

Os **Themes (Temas)** permitem personalizar a aparência geral do Apache Superset, definindo características visuais que podem ser aplicadas à interface.

Enquanto o CSS permite criar estilos personalizados por meio de código, os temas trabalham com configurações visuais organizadas.

### 4.1 O que pode ser personalizado?

Dependendo da configuração do tema, podemos trabalhar com:

- Cores principais da interface;
- Cores de fundo;
- Cores de textos;
- Aparência de componentes;
- Elementos visuais da aplicação.

### 4.2 Por que utilizar temas?

Imagine uma organização que utiliza uma identidade visual baseada em azul e branco.

Com a personalização de temas, é possível adaptar a aparência do Superset para se aproximar dessa identidade visual.

### 4.3 Diferença entre Themes e CSS Templates

| Themes | CSS Templates |
|---|---|
| Personalizam a aparência por meio de configurações de tema. | Permitem criar estilos personalizados com código CSS. |
| Trabalham com propriedades visuais organizadas. | Oferecem maior controle sobre elementos estilizados. |
| Podem padronizar a aparência da interface. | Permitem personalizações específicas. |

## 5. Favoritos (Favorites)

Os **Favoritos** permitem marcar gráficos e dashboards importantes para facilitar o acesso posteriormente.

Em vez de procurar um conteúdo entre vários gráficos e dashboards, podemos marcá-lo como favorito e encontrá-lo mais facilmente.

### 5.1 Como funcionam?

Imagine que você utiliza frequentemente o dashboard `Indicadores de Funcionários`.

Ao marcá-lo como favorito, ele passa a fazer parte da sua lista de conteúdos favoritos.

O mesmo pode ser feito com gráficos individuais.

### 5.2 Vantagens dos favoritos

- Facilitar o acesso aos conteúdos mais utilizados.
- Encontrar rapidamente gráficos e dashboards importantes.
- Organizar os recursos utilizados com frequência.
- Economizar tempo durante as análises.

## 6. Exportação e Importação

O Apache Superset permite exportar e importar recursos, facilitando o compartilhamento e a transferência de configurações entre ambientes.

Esses recursos são especialmente úteis quando trabalhamos com diferentes instalações, como desenvolvimento, testes e produção.

### 6.1 Exportação (Export)

A exportação permite gerar arquivos com recursos e configurações do Superset.

Dependendo do recurso e da funcionalidade utilizada, podemos exportar elementos como:

- Dashboards;
- Charts (gráficos);
- Datasets;
- Configurações relacionadas aos recursos.

### 6.2 Importação (Import)

A importação permite carregar recursos exportados anteriormente para outra instalação do Superset.

Isso facilita a reutilização de dashboards e gráficos sem precisar reconstruir tudo manualmente.

### 6.3 Cuidados durante a importação

- Verificar se os bancos de dados necessários estão disponíveis no ambiente de destino.
- Conferir se os datasets e suas dependências estão configurados corretamente.
- Verificar possíveis conflitos com recursos já existentes.
- Avaliar as permissões necessárias para realizar a importação.

## 7. Boas práticas e recursos complementares

Ao utilizar os recursos adicionais do Apache Superset, é importante seguir algumas boas práticas para manter o ambiente organizado, seguro e fácil de utilizar.

### 7.1 Organização dos recursos

- Utilizar nomes claros e descritivos.
- Salvar consultas que possam ser reutilizadas.
- Marcar gráficos e dashboards importantes como favoritos.
- Manter os recursos relacionados organizados.

### 7.2 Padronização visual

- Utilizar cores consistentes.
- Manter fontes e estilos legíveis.
- Evitar excesso de elementos visuais.
- Utilizar temas e personalizações com equilíbrio.

### 7.3 Compartilhamento e reutilização

A exportação e importação facilitam o compartilhamento de recursos entre diferentes ambientes.

Antes de importar ou compartilhar configurações, devemos verificar as dependências e os acessos necessários.

### 7.4 Manutenção do ambiente

- Revisar consultas e recursos armazenados.
- Evitar duplicação desnecessária.
- Manter configurações documentadas.
- Verificar se os recursos continuam funcionando corretamente.

## 8. Conclusão

Os recursos adicionais do Apache Superset complementam as funcionalidades de consultas, visualizações e dashboards.

Com eles, é possível reutilizar consultas, contextualizar gráficos com anotações, personalizar a aparência da plataforma, organizar conteúdos favoritos e compartilhar recursos entre ambientes.

A utilização desses recursos, juntamente com boas práticas de organização e manutenção, contribui para um ambiente mais eficiente e organizado.