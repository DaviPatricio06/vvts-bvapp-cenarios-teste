# Rastreabilidade da implementação — UC001

| Requisito/cenário | Comportamento coberto | Código | Teste | Situação |
|---|---|---|---|---|
| Feature 23838, CA01 (25101), FP | Exporta a consulta em CSV | `paineis/servicos.py`, `paineis/views.py` | `test_uc001_fp_exportar_consulta_filtrada_em_csv`; testes unitários de CSV | Implementado; teste funcional passou na validação local |
| Feature 23838, CA01 (25101), A1 | Exporta a consulta em XLSX | `paineis/servicos.py`, `paineis/views.py` | `test_uc001_a1_exportar_consulta_filtrada_em_excel`; teste unitário XLSX | Implementado; teste funcional passou na validação local |
| Feature 23838, CA02 (25103), FP/A1 | Arquivo contém os mesmos registros exibidos e as quatro colunas exigidas | `paineis/servicos.py` | Testes de exportação CSV/XLSX | Implementado para os resultados carregados; a dúvida D01 continua registrada |
| Feature 23838, CA03 (25104), FP/A1 | Download não navega para outra página | `paineis/templates/paineis/medicoes.html` | Testes funcionais CSV/XLSX verificam URL e eventos de navegação | Implementado; teste funcional passou na validação local |
| UC001, A2 | Alterar usina/inversor atualiza tabela e novo CSV | `paineis/servicos.py`, `paineis/views.py` | `test_uc001_a2_exportar_consulta_apos_alterar_filtros`; `test_filtrar_medicoes_reflete_a_consulta_alterada` | Implementado; teste funcional passou na validação local |
| UC001, A3 | Consulta sem resultados | `paineis/templates/paineis/medicoes.html`, `paineis/views.py` | Observação manual via Django test client | Comportamento observado, não definido como critério: página informa ausência; CSV/XLSX baixam somente o cabeçalho. Aguardando decisão dos stakeholders |
| Feature 23838, CA04 (25105), UC002 FP/A1 | Em falha ao gerar CSV ou XLSX, mostra erro e não inicia download | `paineis/views.py`, `paineis/templates/paineis/medicoes.html` | `test_falha_no_exportador_mostra_erro_sem_anexar_arquivo`; `test_uc002_fp_e_a1_falha_na_exportacao_nao_entrega_arquivo` | Implementado; 2 testes unitários e 2 testes funcionais passaram na validação local |
| Feature 23842, CA01 (25110), UC003 FP | Exibe geração atual, status de cada inversor e indicadores carregados do JSON | `paineis/repositorio_dashboard.py`, `paineis/views.py`, `paineis/templates/paineis/dashboard.html` | `test_carregar_dashboard_le_dados_da_usina_e_inversores`; `test_uc003_fp_exibe_dashboard_e_carrega_em_ate_dois_segundos` | Implementado com dados configuráveis; testes unitário e funcional passaram na validação local |
| Feature 23842, CA03 (25112), UC003 RN1 | Mede o tempo da navegação completa local e verifica limite de 2 segundos | `functional_tests/test_uc003_visualizar_dashboard.py` | `test_uc003_fp_exibe_dashboard_e_carrega_em_ate_dois_segundos` | Automatizado no ambiente de teste local; ambiente/carga oficiais continuam em aberto em D04 |
| UC003, A1 | Fonte sem algum indicador | `paineis/repositorio_dashboard.py`, `paineis/templates/paineis/dashboard.html` | Não automatizado porque o resultado esperado está indefinido em D03 | Sem regra presumida; confirmar exibição de dados ausentes com stakeholders |
| Feature 23842, CA02 (25111), UC004 FP/RN1 | Atualiza os dados do dashboard após 15 minutos sem recarga manual | `paineis/views.py`, `config/urls.py`, `paineis/templates/paineis/dashboard.html` | `test_endpoint_dashboard_serve_os_dados_mais_recentes_sem_cache`; `test_uc004_fp_atualiza_sem_recarregar_a_pagina` | Implementado; teste unitário passou. Teste funcional Playwright pendente de execução local |
| UC004, A1 | Sem alteração no dado durante o ciclo | API e JavaScript do dashboard | Não automatizado; cenário pede observar e D05 deixa o resultado indefinido | A implementação reaplica os dados atuais; nenhuma mensagem ou valor substituto foi definido como regra |
| UC004, A2 | Falha na atualização automática | API e JavaScript do dashboard | Não automatizado; D05 deixa o resultado indefinido | Em resposta HTTP não bem-sucedida, os valores visíveis não são alterados nem há mensagem; comportamento técnico registrado, aguardando decisão |

## Fonte dos dados

As medições são carregadas por `paineis/repositorio.py` a partir de `paineis/data/medicoes.json`. Para testes, `BVAPP_DATA_FILE` pode apontar para um JSON temporário. A aplicação apenas consulta esses dados neste UC; operações de escrita não fazem parte do escopo.

## Dúvidas em aberto

- **D01:** os cenários não esclarecem se, havendo paginação, o arquivo deve conter todas as medições filtradas ou somente a página atual. A tela atual não pagina os resultados e exporta todos os registros que exibe.
- **A3:** não há resultado esperado definido para uma consulta vazia. O comportamento acima foi registrado sem tratá-lo como regra aprovada.
- **D02 (UC002):** a mensagem implementada é “Não foi possível exportar as medições.”; sua redação exata, as situações que contam como falha e a existência de retentativa seguem para confirmação. O teste injeta a falha por `BVAPP_TEST_EXPORT_FAILURE_FORMAT`, uma variável usada apenas para simulação.
- **D03 (UC003):** o JSON fornece `geracao_atual`, status de inversores e uma lista genérica de indicadores. A massa usa valores sintéticos (`Indicador A`, `93.2%`) para demonstrar a renderização; não calcula métricas nem define o significado de geração atual.
- **D04 (UC003):** o teste mede o clique no link até a navegação completa no navegador local e aplica o limite de 2 segundos. Carga, ambiente oficial e número de usuários não estão especificados.
- **D05 (UC004):** a atualização ocorre a cada 15 minutos. Hoje, uma resposta HTTP não bem-sucedida não altera os valores já renderizados e não mostra mensagem; falhas de rede não têm tratamento visual. Esse comportamento observado não substitui a decisão sobre tolerância e comunicação ao usuário.

## Comandos de verificação

```bash
uv run pytest -q tests/test_uc001_medicoes.py
uv run pytest -q functional_tests/test_uc001_exportar_medicoes.py
uv run pytest -q tests/test_uc002_exportacao.py
uv run pytest -q functional_tests/test_uc002_falha_exportacao_medicoes.py
uv run pytest -q tests/test_uc003_dashboard.py
uv run pytest -q functional_tests/test_uc003_visualizar_dashboard.py
uv run pytest -q tests/test_uc004_dashboard.py
uv run pytest -q functional_tests/test_uc004_atualizacao_dashboard.py
uv run python manage.py check
```

Na validação local dos UCs 001 a 003, passaram oito testes unitários, seis testes funcionais Playwright e o Django check. Para UC004, passaram nove testes unitários e o Django check; o teste funcional aguarda execução local.
