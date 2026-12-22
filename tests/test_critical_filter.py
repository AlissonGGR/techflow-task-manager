"""Teste unitário da mudança de escopo: filtro de prioridade crítica."""
from src.critical_filter import filter_critical_tasks


def test_filter_returns_only_critical_tasks():
    tasks = [
        {"id": 1, "title": "A", "priority": "Baixa"},
        {"id": 2, "title": "B", "priority": "Crítica"},
        {"id": 3, "title": "C", "priority": "Alta"},
        {"id": 4, "title": "D", "priority": "Crítica"},
    ]
    result = filter_critical_tasks(tasks)
    assert [task["id"] for task in result] == [2, 4]


def test_filter_returns_empty_list_when_no_critical_tasks():
    assert filter_critical_tasks([{"priority": "Alta"}]) == []
