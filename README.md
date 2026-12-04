# BVapp didático: cenários de teste

Mini projeto didático em Python/Django para demonstrar os cenários de teste do módulo BVapp, com interface web, persistência JSON, testes unitários e funcionais Playwright. O escopo vem do backlog e do walkthrough fornecidos e contempla estas quatro features:

- 23838 — Exportação de medições (Epic 23761)
- 23842 — Dashboard de indicadores (Epic 23761)
- 23865 — Relatório de divergências (Epic 23763)
- 28874 — Exportação de geração de Energia (Epic 23763)

**Autor informado no projeto:** Davi Patricio de Lima.

## Estado atual

O projeto foi desenvolvido até o UC010; seus testes funcionais passaram no ambiente local do usuário. **UC011 foi pulado por decisão do usuário** e não possui implementação nem testes executáveis. A feature 28874 não tem critérios de aceitação e o cenário deixa indefinido o comportamento funcional necessário.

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
├── requirements.txt                   # instalação alternativa com pip
├── tests/                             # testes unitários dos UCs implementados
├── functional_tests/
│   ├── conftest.py                    # servidor e dados JSON isolados
│   ├── helpers.py                     # ações compartilhadas do navegador
│   └── test_ucNNN_*.py                # cenários funcionais/documentais
└── docs/
    ├── rastreabilidade.md             # critérios de aceitação x casos de uso
    ├── rastreabilidade-implementacao.md
    ├── evidencias-tdd.md
    ├── roteiro-apresentacao.md
    └── duvidas_stakeholders.md        # lacunas sem regras inventadas
```

Os arquivos `test_ucNNN_*.py` preservam os cenários recebidos. UC001 a UC010 possuem verificações executáveis; UC011 ainda é documentação e não deve ser considerado automação concluída.

As features 23838, 23842 e 23865 somam 14 critérios de aceitação. A feature 28874 não possui CAs no backlog; o UC011 foi pulado por decisão do usuário e permanece registrado como lacuna, sem criar requisitos.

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
| UC011 | Exportar dados de geração por usina e período (requisitos incompletos) | Pulado por decisão do usuário; sem implementação |

## Passo a passo para executar a aplicação

### Pré-requisitos e instalação

- Ubuntu/Linux com Python 3.12 ou superior;
- `uv` instalado;
- Chromium instalado pelo Playwright para rodar os testes funcionais.

1. **Entre na pasta do projeto** depois de extrair o ZIP:

```bash
cd ~/Documentos/vvts-bvapp-cenarios-teste-main
```

2. **Instale as dependências** e o Chromium usado pelos testes:

```bash
uv sync --group dev
uv run playwright install chromium
```

Alternativamente, crie e ative um ambiente virtual e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
```

3. **Prepare o banco de autenticação** aplicando as migrações Django:

```bash
uv run python manage.py migrate
```

4. **Crie uma conta de demonstração** associada aos grupos Gestor e Tesoureiro, para que possa acessar dashboard e relatório:

```bash
uv run python manage.py shell
```

No shell interativo do Django, execute:

```python
from django.contrib.auth.models import Group, User
grupo_gestor, _ = Group.objects.get_or_create(name="Gestor")
grupo_tesoureiro, _ = Group.objects.get_or_create(name="Tesoureiro")
usuario, _ = User.objects.get_or_create(username="davi")
usuario.set_password("troque-esta-senha")
usuario.groups.add(grupo_gestor, grupo_tesoureiro)
usuario.save()
exit()
```

5. **Inicie o servidor** na raiz do projeto:

```bash
uv run python manage.py runserver
```

Deixe o terminal aberto enquanto usa a aplicação. Para encerrar o servidor, pressione `Ctrl+C`.

6. **Abra no navegador** `http://127.0.0.1:8000/medicoes/`. Para entrar, acesse `http://127.0.0.1:8000/accounts/login/` e use `davi` com a senha definida no passo 4. As páginas principais são:

- Consulta de medições: `http://127.0.0.1:8000/medicoes/`;
- Dashboard: `http://127.0.0.1:8000/dashboard/`;
- Relatório de divergências: `http://127.0.0.1:8000/relatorio-divergencias/`.

O dashboard permite os grupos `Gestor`, `Operador de Usina` e `Técnico de Manutenção`. O relatório permite `Gestor` e `Tesoureiro`; a conta de demonstração foi associada aos dois grupos. A autenticação usa as tabelas padrão do Django, enquanto os dados do módulo são lidos dos JSON em `paineis/data/`. Para substituir os dados, defina `BVAPP_DATA_FILE` (medições), `BVAPP_DASHBOARD_DATA_FILE` (dashboard) ou `BVAPP_DIVERGENCIAS_DATA_FILE` (relatório).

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

## Execução das suítes

Os comandos por UC acima permitem rodar etapas isoladas. Para verificar o projeto inteiro:

```bash
uv run pytest -q tests
uv run pytest -q functional_tests
uv run python manage.py check
```

As fixtures funcionais iniciam o Django com JSON e banco de autenticação temporários. Os dados do módulo continuam persistidos em arquivos JSON; SQLite é usado somente para contas e sessões.

## Git e GitHub

O repositório configurado é `https://github.com/DaviPatricio06/vvts-bvapp-cenarios-teste.git`. A branch `main` já possui os commits RED/GREEN/REFACTOR produzidos até UC010. Para revisar histórico e remoto:

```bash
git status
git log --oneline --decorate --graph
git remote -v
```

Em uma cópia nova sem histórico, os comandos iniciais são:

```bash
git init -b main
git add .
git commit -m "chore: iniciar mini projeto BVapp"
git remote add origin https://github.com/DaviPatricio06/vvts-bvapp-cenarios-teste.git
git push -u origin main
```

Para publicar os commits locais já preparados no clone atual:

```bash
git status
git push -u origin main
```

Nos próximos ciclos TDD, cada etapa deve ter seu próprio commit após a execução correspondente:

```bash
git add tests functional_tests
git commit -m "test: adicionar testes do UC - RED"
git add paineis config
git commit -m "feat: implementar UC - GREEN"
git add .
git commit -m "refactor: melhorar implementação do UC"
```

Não repita commits das etapas que já constam no histórico.

## Entrega ZIP e apresentação

O arquivo `bvapp-cenarios-teste-final.zip` reúne o código-fonte, testes e documentação, sem `.git`, `.venv`, caches ou banco local. O roteiro de demonstração está em `docs/roteiro-apresentacao.md`.

O histórico TDD é descrito em `docs/evidencias-tdd.md`. Ele distingue os commits do trabalho atual do código que já existia antes do ciclo TDD.
