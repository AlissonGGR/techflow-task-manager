# Modelagem UML

## Diagrama de Casos de Uso

~~~mermaid
flowchart LR
    OP@{ shape: actor, label: "Operador Logístico" }
    GO@{ shape: actor, label: "Gestor de Operações" }

    UC1(["Cadastrar Tarefa"])
    UC2(["Listar Tarefas"])
    UC3(["Atualizar Status no Fluxo"])
    UC4(["Excluir Tarefa"])
    UC5(["Filtrar Tarefas Críticas"])

    OP --> UC1
    OP --> UC2
    OP --> UC3
    OP --> UC4
    OP --> UC5

    GO --> UC2
    GO --> UC3
    GO --> UC4
    GO --> UC5
~~~

## Diagrama de Classes

~~~mermaid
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
~~~

A implementação acadêmica mantém a coleção em memória dentro da aplicação Flask. O modelo conceitual separa a entidade Tarefa das operações de gerenciamento para facilitar futura migração para persistência em banco de dados.
