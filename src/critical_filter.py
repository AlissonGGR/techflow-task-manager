"""Regra isolada para filtrar tarefas de prioridade crítica."""


def filter_critical_tasks(tasks):
    """Retorna somente tarefas cuja prioridade seja Crítica."""
    return [
        task for task in tasks
        if task.get("priority") == "Crítica"
    ]
