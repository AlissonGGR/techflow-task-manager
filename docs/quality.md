# Estratégia de qualidade

O Pytest valida as rotas essenciais: criação, listagem, atualização de status e exclusão. Também verifica entradas inválidas, como título vazio, prioridade desconhecida e status não permitido. O filtro crítico tem teste dedicado em `tests/test_critical_filter.py`.

O Flake8 verifica estilo e problemas estáticos antes dos testes no workflow de CI. O GitHub Actions automatiza essas verificações em pushes e pull requests, fornecendo feedback reproduzível e reduzindo o risco de regressões.
