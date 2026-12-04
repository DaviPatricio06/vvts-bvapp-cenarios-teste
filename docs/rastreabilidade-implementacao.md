# Rastreabilidade da implementação — UC001

| Requisito/cenário | Comportamento coberto | Código | Teste | Situação |
|---|---|---|---|---|
| Feature 23838, CA01 (25101), FP | Exporta a consulta em CSV | `paineis/servicos.py`, `paineis/views.py` | `test_uc001_fp_exportar_consulta_filtrada_em_csv`; testes unitários de CSV | Implementado; teste funcional precisa ser executado no ambiente local |
| Feature 23838, CA01 (25101), A1 | Exporta a consulta em XLSX | `paineis/servicos.py`, `paineis/views.py` | `test_uc001_a1_exportar_consulta_filtrada_em_excel`; teste unitário XLSX | Implementado; teste funcional precisa ser executado no ambiente local |
| Feature 23838, CA02 (25103), FP/A1 | Arquivo contém os mesmos registros exibidos e as quatro colunas exigidas | `paineis/servicos.py` | Testes de exportação CSV/XLSX | Implementado para os resultados carregados; a dúvida D01 continua registrada |
| Feature 23838, CA03 (25104), FP/A1 | Download não navega para outra página | `paineis/templates/paineis/medicoes.html` | Testes funcionais CSV/XLSX verificam URL e eventos de navegação | Implementado; teste funcional precisa ser executado no ambiente local |
| UC001, A2 | Alterar usina/inversor atualiza tabela e novo CSV | `paineis/servicos.py`, `paineis/views.py` | `test_uc001_a2_exportar_consulta_apos_alterar_filtros`; `test_filtrar_medicoes_reflete_a_consulta_alterada` | Implementado; teste funcional precisa ser executado no ambiente local |
| UC001, A3 | Consulta sem resultados | `paineis/templates/paineis/medicoes.html`, `paineis/views.py` | Observação manual via Django test client | Comportamento observado, não definido como critério: página informa ausência; CSV/XLSX baixam somente o cabeçalho. Aguardando decisão dos stakeholders |
| Feature 23838, CA04 (25105), UC002 FP/A1 | Em falha ao gerar CSV ou XLSX, mostra erro e não inicia download | `paineis/views.py`, `paineis/templates/paineis/medicoes.html` | `test_falha_no_exportador_mostra_erro_sem_anexar_arquivo`; `test_uc002_fp_e_a1_falha_na_exportacao_nao_entrega_arquivo` | Implementado; 2 testes unitários passaram. Testes funcionais Playwright precisam ser executados no ambiente local |

## Fonte dos dados

As medições são carregadas por `paineis/repositorio.py` a partir de `paineis/data/medicoes.json`. Para testes, `BVAPP_DATA_FILE` pode apontar para um JSON temporário. A aplicação apenas consulta esses dados neste UC; operações de escrita não fazem parte do escopo.

## Dúvidas em aberto

- **D01:** os cenários não esclarecem se, havendo paginação, o arquivo deve conter todas as medições filtradas ou somente a página atual. A tela atual não pagina os resultados e exporta todos os registros que exibe.
- **A3:** não há resultado esperado definido para uma consulta vazia. O comportamento acima foi registrado sem tratá-lo como regra aprovada.
- **D02 (UC002):** a mensagem implementada é “Não foi possível exportar as medições.”; sua redação exata, as situações que contam como falha e a existência de retentativa seguem para confirmação. O teste injeta a falha por `BVAPP_TEST_EXPORT_FAILURE_FORMAT`, uma variável usada apenas para simulação.

## Comandos de verificação

```bash
uv run pytest -q tests/test_uc001_medicoes.py
uv run pytest -q functional_tests/test_uc001_exportar_medicoes.py
uv run pytest -q tests/test_uc002_exportacao.py
uv run pytest -q functional_tests/test_uc002_falha_exportacao_medicoes.py
uv run python manage.py check
```

Na execução de desenvolvimento dos UCs 001 e 002, os sete testes unitários e `manage.py check` passaram. O ambiente de execução do agente bloqueia sockets locais, então os testes funcionais Playwright precisam ser executados no terminal do projeto.
