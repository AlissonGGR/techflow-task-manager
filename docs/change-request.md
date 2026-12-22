# Registro de mudança de escopo

**Solicitação simulada:** adicionar filtro dinâmico para exibir apenas tarefas com prioridade **Crítica**.

**Motivação:** em uma operação logística, tarefas críticas podem envolver atrasos de expedição, falhas de roteirização ou ocorrências com impacto imediato. A visualização dedicada reduz o tempo de identificação e facilita a priorização operacional.

**Impacto:** alteração de baixa complexidade na camada de apresentação e inclusão de regra de filtragem testável. O CRUD original permanece inalterado.

**Critério de aceite:** ao ativar o filtro, somente tarefas com prioridade Crítica são exibidas; ao desativá-lo, a lista completa volta a ser apresentada. O comportamento deve ser coberto por teste automatizado.

**Rastreabilidade:** a implementação e o teste foram separados em commits próprios, permitindo identificar a solicitação, a entrega e sua validação.
