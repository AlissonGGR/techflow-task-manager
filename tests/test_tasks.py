"""Testes das rotas e validações principais."""


def test_create_task_and_list(client):
    response = client.post("/tasks", json={
        "title": "Separar pedido 10",
        "description": "Centro de distribuição",
        "priority": "Alta",
    })
    assert response.status_code == 201
    assert response.json["priority"] == "Alta"
    listing = client.get("/api/tasks")
    assert len(listing.json) == 1



def test_title_is_required(client):
    response = client.post("/tasks", json={"title": " ", "priority": "Baixa"})
    assert response.status_code == 400
    assert "obrigatório" in response.json["error"]



def test_invalid_priority_is_rejected(client):
    response = client.post("/tasks", json={
        "title": "Tarefa inválida",
        "priority": "Urgente",
    })
    assert response.status_code == 400



def test_update_status(client):
    created = client.post("/tasks", json={"title": "Rota 1"})
    task_id = created.json["id"]
    response = client.patch(
        f"/tasks/{task_id}/status",
        json={"status": "Em Progresso"},
    )
    assert response.status_code == 200
    assert response.json["status"] == "Em Progresso"



def test_update_rejects_unknown_status_and_missing_task(client):
    invalid = client.post("/tasks/99/status", json={"status": "Pausada"})
    assert invalid.status_code == 404
    created = client.post("/tasks", json={"title": "Conferir estoque"})
    bad_status = client.patch(
        f"/tasks/{created.json['id']}/status",
        json={"status": "Pausada"},
    )
    assert bad_status.status_code == 400



def test_delete_task(client):
    created = client.post("/tasks", json={"title": "Excluir depois"})
    response = client.delete(f"/api/tasks/{created.json['id']}")
    assert response.status_code == 200
    assert client.get("/api/tasks").json == []
