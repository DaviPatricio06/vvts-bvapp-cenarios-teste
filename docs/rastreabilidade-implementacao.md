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
| Feature 23842, CA02 (25111), UC004 FP/RN1 | Atualiza os dados do dashboard após 15 minutos sem recarga manual | `paineis/views.py`, `config/urls.py`, `paineis/templates/paineis/dashboard.html` | `test_endpoint_dashboard_serve_os_dados_mais_recentes_sem_cache`; `test_uc004_fp_atualiza_sem_recarregar_a_pagina` | Implementado; testes unitário e funcional passaram |
| UC004, A1 | Sem alteração no dado durante o ciclo | API e JavaScript do dashboard | Não automatizado; cenário pede observar e D05 deixa o resultado indefinido | A implementação reaplica os dados atuais; nenhuma mensagem ou valor substituto foi definido como regra |
| UC004, A2 | Falha na atualização automática | API e JavaScript do dashboard | Não automatizado; D05 deixa o resultado indefinido | Em resposta HTTP não bem-sucedida, os valores visíveis não são alterados nem há mensagem; comportamento técnico registrado, aguardando decisão |
| Feature 23842, CA04 (25113), UC005 FP | Destaca visualmente o status offline e identifica o inversor correspondente | `paineis/templates/paineis/dashboard.html`, `functional_tests/conftest.py` | `test_dashboard_destaca_status_offline_no_inversor_correto`; `test_uc005_fp_destaca_visualmente_o_inversor_offline` | Implementado para o status `Offline` no JSON; testes unitário e funcional passaram |
| UC005, A1 | Inversores online não recebem destaque offline | Template do dashboard | `test_dashboard_nao_marca_inversores_online_como_offline`; `test_uc005_a1_inversores_online_nao_recebem_destaque_offline` | Implementado; testes unitário e funcional passaram |
| UC005, A2 | Estado indefinido ou sem resposta | Não definido | Não automatizado | Regra de detecção segue em aberto em D06 |
| Feature 23842, CA05 (25114), UC006 FP/A1/A2 | Usuários nos três perfis listados entram e veem o dashboard e seus dados | `config/settings.py`, `config/urls.py`, `paineis/permissoes.py`, `paineis/templates/registration/login.html` | `test_perfis_previstos_podem_acessar_dashboard`; `test_uc006_fp_a1_a2_perfis_autorizados_acessam_dashboard` | Implementado; três testes unitários e três funcionais passaram |
| UC006, A3/A4 | Perfil não listado e usuário sem autenticação | `paineis/permissoes.py`, `config/settings.py` | Não automatizado como critério porque D07 está sem definição | Comportamento técnico provisório: HTTP 403 para perfil não listado e redirecionamento ao login para anônimo; confirmar com stakeholders |
| Feature 23865, CA01 (24952) e CA02 (24953), UC007 FP | Exibe linhas e os sete campos enumerados no CA02 | `paineis/repositorio_divergencias.py`, `paineis/views.py`, `paineis/templates/paineis/relatorio_divergencias.html` | `test_repositorio_carrega_linhas_do_relatorio_json`; `test_pagina_exibe_os_sete_campos_do_relatorio`; `test_uc007_fp_exibe_campos_do_relatorio_divergencias` | Implementado como exibição dos registros fornecidos no JSON; dois testes unitários e o Playwright passaram. Cálculo e seleção por tolerância permanecem em D08 |
| Feature 23865, CA03 (24956), UC008 FP | Filtra relatório pela combinação de usina e mês/ano | `paineis/servicos_relatorio.py`, `paineis/views.py`, `paineis/templates/paineis/relatorio_divergencias.html` | `test_filtrar_relatorio_combina_usina_e_mes_ano`; `test_pagina_aplica_filtros_selecionados`; `test_uc008_fp_filtra_relatorio_por_usina_e_mes_ano` | Implementado; dois testes unitários e os testes funcionais UC007/UC008 passaram. Formato oficial e filtros isolados continuam em D09 |
| Feature 23865, CA04 (24958), UC009 FP/A1 | Exporta o relatório em CSV ou Excel | `paineis/servicos.py`, `paineis/servicos_relatorio.py`, `paineis/views.py`, `paineis/templates/paineis/relatorio_divergencias.html` | `test_gerar_csv_relatorio_exporta_cabecalhos_e_registros`; `test_gerar_excel_relatorio_cria_planilha_com_sete_colunas`; `test_uc009_fp_exporta_relatorio_em_csv`; `test_uc009_a1_exporta_relatorio_em_excel` | Implementado; três testes unitários e três funcionais passaram |
| UC009, A2 | Exportação após aplicar filtros | Serviço e view do relatório | `test_exportacao_csv_respeita_filtros_da_consulta`; `test_uc009_a2_exporta_somente_o_relatorio_filtrado` | A implementação exporta o mesmo conjunto filtrado exibido na tela; decisão provisória a confirmar em D10 |
| Feature 23865, CA05 (24959), UC010 FP/A1 | Gestor e Tesoureiro acessam o relatório | `paineis/permissoes.py`, `paineis/views.py` | `test_perfis_autorizados_acessam_relatorio`; `test_uc010_fp_a1_a2_controla_acesso_conforme_perfil` | Implementado para os dois grupos; testes unitários e funcionais passaram |
| UC010, A2/A3 | Operador não acessa mesmo com URL direta nem exportação POST | `paineis/permissoes.py`, `paineis/views.py` | `test_operador_nao_acessa_relatorio_nem_exportacao`; teste funcional parametrizado para Operador | Implementado com HTTP 403; apresentação da negativa a confirmar em D11 |
| Feature 28874, US 28875, Tasks 28876–28877, UC011 | Exportação de geração por usina/período | Nenhum arquivo de implementação | Cenário documental em `functional_tests/test_uc011_exportar_geracao.py`; não há função de teste automatizada | Não implementado: a feature não tem critérios de aceitação e D12 deixa ator, dados, filtros, formato, colunas e resultados indefinidos |

## Fonte dos dados

As medições são carregadas por `paineis/repositorio.py` a partir de `paineis/data/medicoes.json`. Para testes, `BVAPP_DATA_FILE` pode apontar para um JSON temporário. A aplicação apenas consulta esses dados neste UC; operações de escrita não fazem parte do escopo.

## Dúvidas em aberto

- **D01:** os cenários não esclarecem se, havendo paginação, o arquivo deve conter todas as medições filtradas ou somente a página atual. A tela atual não pagina os resultados e exporta todos os registros que exibe.
- **A3:** não há resultado esperado definido para uma consulta vazia. O comportamento acima foi registrado sem tratá-lo como regra aprovada.
- **D02 (UC002):** a mensagem implementada é “Não foi possível exportar as medições.”; sua redação exata, as situações que contam como falha e a existência de retentativa seguem para confirmação. O teste injeta a falha por `BVAPP_TEST_EXPORT_FAILURE_FORMAT`, uma variável usada apenas para simulação.
- **D03 (UC003):** o JSON fornece `geracao_atual`, status de inversores e uma lista genérica de indicadores. A massa usa valores sintéticos (`Indicador A`, `93.2%`) para demonstrar a renderização; não calcula métricas nem define o significado de geração atual.
- **D04 (UC003):** o teste mede o clique no link até a navegação completa no navegador local e aplica o limite de 2 segundos. Carga, ambiente oficial e número de usuários não estão especificados.
- **D05 (UC004):** a atualização ocorre a cada 15 minutos. Hoje, uma resposta HTTP não bem-sucedida não altera os valores já renderizados e não mostra mensagem; falhas de rede não têm tratamento visual. Esse comportamento observado não substitui a decisão sobre tolerância e comunicação ao usuário.
- **D06 (UC005):** a implementação destaca o status explícito `Offline` (sem diferenciar maiúsculas/minúsculas) com etiqueta vermelha e texto. Não calcula offline por tempo sem comunicação. A regra de detecção e a aparência final precisam de confirmação dos stakeholders.
- **D07 (UC006):** os três grupos do CA05 podem acessar a página e a API de dados. A implementação atual retorna 403 para usuário autenticado sem um desses grupos e redireciona visitantes ao login; essas respostas são decisões provisórias até confirmação.
- **D08 (UC007):** a tela exibe as linhas recebidas no JSON, incluindo os valores e status já preparados. Não calcula diferenças nem determina quais linhas excedem tolerância; confirmar se a fonte deve enviar apenas divergências ou todas as faturas e definir a fórmula, a base e a tolerância.
- **D09 (UC008):** a tela usa o texto `MM/AAAA` dos dados e permite combinar os filtros. Campos vazios permanecem opcionais na implementação, então cada filtro pode ser usado isoladamente; confirmar se esse formato e comportamento correspondem à regra de negócio.
- **D10 (UC009):** CSV e XLSX usam os sete campos mostrados na interface e exportam os resultados filtrados atuais. Confirmar se esse é o escopo esperado, quais colunas devem compor o arquivo e qual mensagem/tratamento deve ocorrer diante de falha.
- **D11 (UC010):** Gestor e Tesoureiro acessam o relatório. Operador autenticado recebe 403 e visitante é redirecionado ao login; confirmar se essas respostas são adequadas e como a negativa deve ser apresentada.
- **D12 (UC011):** não iniciar implementação funcional nem TDD sem decisões que permitam escrever expectativas verificáveis. A referência a um endpoint GET e a um modal não especifica dados, contrato, arquivo nem mensagens.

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
uv run pytest -q tests/test_uc005_dashboard.py
uv run pytest -q functional_tests/test_uc005_inversor_offline_dashboard.py
uv run pytest -q tests/test_uc006_acesso_dashboard.py
uv run pytest -q functional_tests/test_uc006_acesso_dashboard.py
uv run pytest -q tests/test_uc007_relatorio_divergencias.py
uv run pytest -q functional_tests/test_uc007_relatorio_divergencias.py
uv run pytest -q tests/test_uc008_filtros_relatorio_divergencias.py
uv run pytest -q functional_tests/test_uc008_filtros_relatorio_divergencias.py
uv run pytest -q tests/test_uc009_exportar_relatorio_divergencias.py
uv run pytest -q functional_tests/test_uc009_exportar_relatorio_divergencias.py
uv run pytest -q tests/test_uc010_acesso_relatorio.py
uv run pytest -q functional_tests/test_uc010_acesso_relatorio.py
uv run python manage.py check
```

Na validação local, UCs 001 a 010 foram aprovados pelo usuário; UC010 passou junto a UC007–UC009 com oito testes funcionais. A suíte tem 24 testes unitários aprovados e o Django check passou. UC011 permanece sem implementação até esclarecer D12.
