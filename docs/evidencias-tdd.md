# Evidências de TDD — UC001

O commit inicial `63c067f` contém código de UC001 escrito antes deste ciclo de TDD e não é evidência das etapas RED/GREEN/REFACTOR. Os ciclos abaixo registram a extração testada das regras e do repositório JSON; eles não atribuem retroativamente TDD à implementação inicial.

## Regras de filtragem e exportação

1. **RED — `2b4de8a`** (`test: cobrir regras de exportacao do UC001 - RED`): `uv run pytest -q tests/test_uc001_medicoes.py` falhou na coleta porque `paineis.servicos` ainda não existia.
2. **GREEN — `38b9605`** (`feat: implementar filtros e exportadores do UC001 - GREEN`): criados os serviços de filtragem, CSV e XLSX. O comando passou com `4 passed`.
3. **REFACTOR — `a1cfc97`:** ações repetidas do navegador foram extraídas para `functional_tests/helpers.py`; foi incluída a automação do cenário A2 e atualizadas a rastreabilidade e a observação de A3. Após a refatoração, `uv run pytest -q tests` passou com `5 passed` e `uv run python manage.py check` passou. O ambiente do agente não permite abrir o socket exigido pelo fixture Playwright, então os três testes funcionais precisam ser executados no terminal local.

## Leitura de medições JSON

1. **RED — `85b2a46`** (`test: cobrir leitura JSON do UC001 - RED`): o mesmo comando falhou na coleta porque `paineis.repositorio` ainda não existia.
2. **GREEN — `d09b115`** (`feat: ler medicoes de repositorio JSON - GREEN`): criado o repositório, arquivo de dados de demonstração e integração com a view. O comando passou com `5 passed`.
3. **REFACTOR — `a1cfc97`:** o teste de leitura JSON e a separação entre repositório e view foram mantidos; a refatoração compartilhada dos testes e da documentação concluiu o ciclo do UC. A verificação unitária passou com `5 passed`, e o Django check não apontou problemas. O teste de navegador precisa ser executado no terminal local por causa do bloqueio de socket neste ambiente.

Os dois REDs registram a criação das abstrações cobertas pelos testes, não uma falha das telas que já estavam no commit inicial. Os testes funcionais Playwright devem ser executados no ambiente local para validar os fluxos de navegador.

## Falha de exportação — UC002

1. **RED — `2b47994`** (`test: automatizar falhas de exportacao do UC002 - RED`): os testes unitários falharam nos dois formatos porque a view deixava a exceção do exportador propagar; o teste funcional também não encontrou ainda a fixture de falha simulada.
2. **GREEN — `de638a8`** (`feat: informar falhas de exportacao do UC002 - GREEN`): a view passou a renderizar uma mensagem de erro sem cabeçalho de download, e a fixture parametrizada simula falha em CSV e Excel.
3. **REFACTOR — `8ffe9e1`** (`refactor: organizar tratamento de falha do UC002`): a montagem da resposta de download foi extraída para `_resposta_exportacao`; a mensagem foi mantida genérica para não definir política de retentativa enquanto D02 segue em aberto.

Após GREEN e REFACTOR, `uv run pytest -q tests` passou com **7 testes** e `uv run python manage.py check` não apontou problemas. O ambiente do agente bloqueia a abertura do socket pelo fixture funcional; os dois casos Playwright de UC002 devem ser executados no terminal local.
