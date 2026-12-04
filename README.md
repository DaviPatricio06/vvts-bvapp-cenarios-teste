# BVapp didático: cenários de teste

Projeto individual de organização de cenários de teste do BVapp, elaborado a partir do backlog e do walkthrough de requisitos fornecidos. O escopo contém somente as quatro features indicadas:

- 23838 — Exportação de medições (Epic 23761)
- 23842 — Dashboard de indicadores (Epic 23761)
- 23865 — Relatório de divergências (Epic 23763)
- 28874 — Exportação de geração de Energia (Epic 23763)

**Autor informado no projeto:** Davi Patricio de Lima.

## Estado atual

O projeto está sendo desenvolvido por caso de uso. **UC001 — Exportar medições**, **UC002 — Tratar falha na exportação**, **UC003 — Visualizar dashboard**, **UC004 — Atualizar dashboard** e **UC005 — Identificar inversor offline** possuem implementação em Django. Os testes funcionais dos UCs 001 a 003 passaram no ambiente local do usuário; UC004 e UC005 aguardam validação funcional. UC006 a UC011 permanecem como especificações.

Os fluxos definidos do UC001 são FP (CSV), A1 (Excel) e A2 (alteração de filtros). O resultado de A3 (consulta sem dados) segue indefinido nos requisitos: nesta versão, a interface informa que não há medições e os arquivos contêm somente o cabeçalho. Essa observação não substitui uma decisão dos stakeholders.

## Estrutura atual

```
bvapp-cenarios-teste-main/
├── config/                           # configuração e rotas Django
├── paineis/
│   ├── data/medicoes.json             # dados locais de demonstração
│   ├── data/dashboard.json            # dados locais do dashboard
│   ├── armazenamento_json.py          # leitura JSON compartilhada
│   ├── repositorio.py                 # leitura de medições em JSON
│   ├── repositorio_dashboard.py       # leitura de dados do dashboard
│   ├── servicos.py                    # filtros e exportadores CSV/XLSX
│   ├── views.py                       # consulta e download dos arquivos
│   └── templates/                     # interface da consulta
├── tests/                             # testes unitários dos UCs implementados
├── functional_tests/
│   ├── conftest.py                    # servidor e dados JSON isolados
│   ├── helpers.py                     # ações compartilhadas do navegador
│   └── test_ucNNN_*.py                # cenários funcionais/documentais
└── docs/
    ├── rastreabilidade.md             # critérios de aceitação x casos de uso
    ├── rastreabilidade-implementacao.md
    ├── evidencias-tdd.md
    └── duvidas_stakeholders.md        # lacunas sem regras inventadas
```

Os arquivos `test_ucNNN_*.py` preservam os cenários recebidos. UC001 a UC005 possuem verificações executáveis; os cenários UC006 a UC011 ainda são documentação e não devem ser considerados automação concluída.

As quatro features somam 14 critérios de aceitação. A feature 28874 não possui CAs no backlog; o cenário registra essa lacuna sem criar requisitos.

## Casos de uso

| UC | Título | Situação |
|---|---|---|
| UC001 | Exportar medições da consulta corrente | Implementação inicial; aprovação funcional pendente |
| UC002 | Tratar falha na exportação de medições | Implementação; aprovação funcional pendente |
| UC003 | Visualizar dashboard e tempo de carregamento | Implementação; testes locais passaram, aguardando aprovação do usuário |
| UC004 | Atualizar dashboard automaticamente | Implementação; teste funcional pendente |
| UC005 | Identificar inversor offline no dashboard | Implementação; teste funcional pendente |
| UC006 | Controlar acesso ao dashboard por perfil | Especificação |
| UC007 | Consultar relatório de divergências por usina e período | Especificação |
| UC008 | Filtrar relatório de divergências | Especificação |
| UC009 | Exportar relatório de divergências | Especificação |
| UC010 | Controlar acesso ao relatório por perfil | Especificação |
| UC011 | Exportar dados de geração por usina e período (requisitos incompletos) | Especificação |

## Executar UC001

```bash
uv sync
uv run python manage.py runserver
```

Abra `http://127.0.0.1:8000/medicoes/`. Os dados são lidos de `paineis/data/medicoes.json`; para apontar a aplicação a outro arquivo JSON, defina `BVAPP_DATA_FILE`.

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
uv run python manage.py check
```

O histórico TDD é descrito em `docs/evidencias-tdd.md`. Ele distingue os commits do trabalho atual do código que já existia antes do ciclo TDD.
