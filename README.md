# TechFlow Task Manager

Sistema web de gerenciamento de tarefas operacionais desenvolvido pela **TechFlow Solutions** para uma startup de logística, como projeto prático da disciplina de Engenharia de Software da UniFECAF.

## Objetivo
Centralizar tarefas da operação, permitindo criar, consultar, atualizar status e excluir atividades, com prioridade **Baixa, Média, Alta ou Crítica**. A interface também oferece filtro dinâmico para destacar tarefas críticas.

## Escopo inicial
- Cadastro de tarefas com título, descrição e prioridade.
- Listagem das tarefas cadastradas.
- Atualização de status (A Fazer, Em Progresso e Concluída).
- Exclusão de tarefas.
- Validação dos campos e prioridades.

## Gestão ágil — Kanban
O trabalho utiliza Kanban para visualizar o fluxo, limitar trabalho em andamento e acompanhar a entrega. As colunas propostas são **A Fazer (To Do)**, **Em Progresso (In Progress)** e **Concluído (Done)**. As atividades são acompanhadas pelas GitHub Issues e pelo GitHub Projects.

## Tecnologias
Python 3.11, Flask, HTML/CSS, Pytest e Flake8. O GitHub Actions executa testes e análise estática a cada push e pull request.

## Executar localmente
1. Instale Python 3.11 ou superior.
2. Clone o repositório e entre na pasta:
   ```bash
   git clone https://github.com/AlissonGGR/techflow-task-manager.git
   cd techflow-task-manager
   ```
3. Crie e ative um ambiente virtual:
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # Linux/macOS
   source .venv/bin/activate
   ```
4. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```
5. Inicie a aplicação:
   ```bash
   python -m src.app
   ```
6. Acesse http://127.0.0.1:5000.

## Testes e qualidade
Execute:
```bash
pytest -q
flake8 src tests
```

## Gestão de mudanças — solicitação adicional
Durante a execução simulou-se uma solicitação do cliente: **disponibilizar um filtro dinâmico para visualizar somente tarefas de prioridade Crítica**. A mudança foi incorporada após o escopo inicial porque a operação logística precisa identificar rapidamente atividades com maior impacto, reduzindo o risco de itens urgentes passarem despercebidos. A implementação possui teste automatizado específico e foi isolada em commits próprios para manter rastreabilidade.

## Estrutura
- `src/`: aplicação Flask e interface.
- `tests/`: testes automatizados.
- `docs/`: documentação e diagramas.
- `.github/workflows/`: integração contínua.

## Modelagem
Os diagramas de casos de uso e de classes estão em [docs/uml.md](docs/uml.md).

## Limitações e evolução
A versão acadêmica armazena tarefas em memória; reiniciar o servidor limpa os dados. Para produção, recomenda-se persistência em banco de dados, autenticação, autorização, auditoria e implantação com servidor WSGI.

---
Projeto acadêmico — UniFECAF | TechFlow Solutions (empresa fictícia).
