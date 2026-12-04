# BVapp didático: cenários de teste

Projeto individual de organização de cenários de teste do BVapp, elaborado a partir do backlog e do walkthrough de requisitos fornecidos. O escopo contém somente as quatro features indicadas:

- 23838 — Exportação de medições (Epic 23761)
- 23842 — Dashboard de indicadores (Epic 23761)
- 23865 — Relatório de divergências (Epic 23763)
- 28874 — Exportação de geração de Energia (Epic 23763)

**Autor informado no projeto:** Davi Patricio de Lima.

## Estado atual

O projeto está sendo desenvolvido por caso de uso. UC001 a UC010 possuem implementação em Django e seus testes funcionais passaram no ambiente local do usuário. UC011 permanece sem implementação porque a feature 28874 não tem critérios de aceitação e o cenário deixa indefinido o comportamento funcional necessário.

Os fluxos definidos do UC001 são FP (CSV), A1 (Excel) e A2 (alteração de filtros). O resultado de A3 (consulta sem dados) segue indefinido nos requisitos: nesta versão, a interface informa que não há medições e os arquivos contêm somente o cabeçalho. Essa observação não substitui uma decisão dos stakeholders.

## Estrutura atual

```
bvapp-cenarios-teste-main/
├── config/                           # configuração e rotas Django
├── paineis/
│   ├── data/medicoes.json             # dados locais de demonstração
│   ├── data/dashboard.json            # dados locais do dashboard
│   ├── data/relatorio_divergencias.json # exemplos sintéticos do relatório
│   ├── armazenamento_json.py          # leitura JSON compartilhada
│   ├── repositorio.py                 # leitura de medições em JSON
│   ├── repositorio_dashboard.py       # leitura de dados do dashboard
│   ├── repositorio_divergencias.py    # leitura das linhas do relatório
│   ├── servicos_relatorio.py         # filtros por usina e mês/ano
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

Os arquivos `test_ucNNN_*.py` preservam os cenários recebidos. UC001 a UC010 possuem verificações executáveis; UC011 ainda é documentação e não deve ser considerado automação concluída.

As quatro features somam 14 critérios de aceitação. A feature 28874 não possui CAs no backlog; o cenário registra essa lacuna sem criar requisitos.

## Casos de uso

| UC | Título | Situação |
|---|---|---|
| UC001 | Exportar medições da consulta corrente | Implementação; testes funcionais passaram |
| UC002 | Tratar falha na exportação de medições | Implementação; testes funcionais passaram |
| UC003 | Visualizar dashboard e tempo de carregamento | Implementação; testes locais passaram |
| UC004 | Atualizar dashboard automaticamente | Implementação; teste funcional passou |
| UC005 | Identificar inversor offline no dashboard | Implementação; testes funcionais passaram |
| UC006 | Controlar acesso ao dashboard por perfil | Implementação; três testes funcionais passaram |
| UC007 | Consultar relatório de divergências por usina e período | Implementação; testes unitários e funcional passaram |
| UC008 | Filtrar relatório de divergências | Implementação; testes funcionais passaram |
| UC009 | Exportar relatório de divergências | Implementação; testes funcionais passaram |
| UC010 | Controlar acesso ao relatório por perfil | Implementação; testes funcionais passaram |
| UC011 | Exportar dados de geração por usina e período (requisitos incompletos) | Aguardando critérios de aceitação e decisões de D12 |

## Executar UC001

```bash
uv sync
uv run python manage.py runserver
```

Abra `http://127.0.0.1:8000/medicoes/`. Os dados são lidos de `paineis/data/medicoes.json`; para apontar a aplicação a outro arquivo JSON, defina `BVAPP_DATA_FILE`.

O dashboard exige uma conta associada a um grupo chamado `Gestor`, `Operador de Usina` ou `Técnico de Manutenção`. A autenticação usa as tabelas padrão do Django; os dados do módulo continuam em arquivos JSON. Para criar uma conta local, aplique as migrações de autenticação e use o shell do Django:

```bash
uv run python manage.py migrate
uv run python manage.py shell
```

No shell interativo, crie o grupo e associe uma conta existente ou nova:

```python
from django.contrib.auth.models import Group, User
grupo, _ = Group.objects.get_or_create(name="Gestor")
usuario = User.objects.create_user(username="davi", password="troque-esta-senha")
usuario.groups.add(grupo)
```

Acesse `http://127.0.0.1:8000/accounts/login/` para entrar. D07 continua aberta para confirmação do tratamento de perfis não listados e de sessões sem autenticação; nesta implementação, perfil não listado recebe 403 e visitante é encaminhado à tela de login.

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

O UC007 exibe os valores fornecidos em `paineis/data/relatorio_divergencias.json`. Os exemplos são sintéticos e já incluem os campos preparados; a aplicação não calcula divergências nem aplica tolerância. Nos testes, `BVAPP_DIVERGENCIAS_DATA_FILE` aponta a leitura para um JSON temporário.

No UC008, o período usa o texto `MM/AAAA` dos dados e os dois filtros podem ser combinados; campos vazios permanecem opcionais na implementação atual. D09 mantém pendente a confirmação do formato oficial e do uso isolado dos filtros.

No UC009, CSV e XLSX incluem os sete campos visíveis. A exportação segue os filtros atuais como escolha técnica registrada em D10; colunas oficiais e resposta a falhas ainda precisam de confirmação.

O UC010 permite acesso ao relatório e à exportação para contas nos grupos `Gestor` e `Tesoureiro`. Operador de Usina recebe HTTP 403; visitante é redirecionado ao login. A apresentação da negativa segue pendente em D11.

O histórico TDD é descrito em `docs/evidencias-tdd.md`. Ele distingue os commits do trabalho atual do código que já existia antes do ciclo TDD.
