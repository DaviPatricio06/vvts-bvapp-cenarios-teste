# Rastreabilidade: critérios de aceitação x cenários de teste

Escopo: features 23838, 23842 e 23865 com 14 CAs. A feature 28874 (Epic 23763) não possui CA no backlog. Os identificadores e a intenção dos critérios foram mantidos; lacunas estão registradas sem presumir respostas.

| Feature | CA (ID) | Critério (resumo) | Coberto em |
|---|---|---|---|
| 23838 | 25101 | CA01 seleção de CSV ou Excel e geração com dados da consulta corrente | UC001 |
| 23838 | 25103 | CA02 arquivo com os mesmos dados filtrados e colunas timestamp, inversor, usina e valor | UC001 |
| 23838 | 25104 | CA03 download sem recarregar a página | UC001 |
| 23838 | 25105 | CA04 mensagem de erro se a exportação falhar | UC002 |
| 23842 | 25110 | CA01 métricas de geração atual, status dos inversores e indicadores da usina | UC003 |
| 23842 | 25111 | CA02 atualização automática a cada 15 minutos sem recarregar manualmente | UC004 |
| 23842 | 25112 | CA03 carregamento em até 2 segundos (RNF-03) | UC003 |
| 23842 | 25113 | CA04 destaque visual dos inversores offline | UC005 |
| 23842 | 25114 | CA05 acesso por Gestor, Operador de Usina e Técnico de Manutenção | UC006 |
| 23865 | 24952 | CA01 meses/usinas acima da tolerância | UC007 |
| 23865 | 24953 | CA02 campos exibidos em cada linha do relatório | UC007 |
| 23865 | 24956 | CA03 filtros por usina e período | UC008 |
| 23865 | 24958 | CA04 exportação em CSV ou Excel | UC009 |
| 23865 | 24959 | CA05 acesso somente por Gestor e Tesoureiro | UC010 |

## Cenários

| UC001 | Exportar medições da consulta corrente | `functional_tests/test_uc001_exportar_medicoes.py` |
| UC002 | Tratar falha na exportação de medições | `functional_tests/test_uc002_falha_exportacao_medicoes.py` |
| UC003 | Visualizar dashboard e tempo de carregamento | `functional_tests/test_uc003_visualizar_dashboard.py` |
| UC004 | Atualizar dashboard automaticamente | `functional_tests/test_uc004_atualizacao_dashboard.py` |
| UC005 | Identificar inversor offline no dashboard | `functional_tests/test_uc005_inversor_offline_dashboard.py` |
| UC006 | Controlar acesso ao dashboard por perfil | `functional_tests/test_uc006_acesso_dashboard.py` |
| UC007 | Consultar relatório de divergências por usina e período | `functional_tests/test_uc007_relatorio_divergencias.py` |
| UC008 | Filtrar relatório de divergências | `functional_tests/test_uc008_filtros_relatorio_divergencias.py` |
| UC009 | Exportar relatório de divergências | `functional_tests/test_uc009_exportar_relatorio_divergencias.py` |
| UC010 | Controlar acesso ao relatório por perfil | `functional_tests/test_uc010_acesso_relatorio.py` |
| UC011 | Exportar dados de geração por usina e período (pulado por decisão do usuário) | `functional_tests/test_uc011_exportar_geracao.py` — documentação, sem teste executável |
