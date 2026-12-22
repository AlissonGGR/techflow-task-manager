# Modelagem UML

## Diagrama de Casos de Uso

```mermaid
flowchart LR
    U[Operador] --> C((Criar tarefa))
    U --> L((Listar tarefas))
    U --> S((Atualizar status))
    U --> E((Excluir tarefa))
    U --> F((Filtrar prioridade crítica))
```

## Diagrama de Classes

```mermaid
classDiagram
    class Task {
      +int id
      +str title
      +str description
      +str priority
      +str status
    }
    class TaskManager {
      +list tasks
      +create_task(data) Task
      +list_tasks() list
      +update_status(id, status) Task
      +delete_task(id) bool
      +filter_critical() list
    }
    TaskManager "1" o-- "*" Task : gerencia
```

A implementação acadêmica mantém a coleção em memória dentro da aplicação Flask. O modelo conceitual separa a entidade Tarefa das operações de gerenciamento para facilitar futura migração para persistência em banco de dados.
