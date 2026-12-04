# Roteiro de apresentação

## 1. Objetivo e escopo

Apresente o mini projeto didático do BVapp e informe que ele implementa os UC001 a UC010 das features 23838, 23842 e 23865. O UC011, referente à feature 28874, foi pulado por decisão do usuário porque não há critérios de aceitação que definam um resultado funcional verificável.

## 2. Requisitos implementados

- **UC001 e UC002:** consulta de medições, filtros e exportação CSV/Excel, incluindo tratamento da falha de exportação descrita no cenário.
- **UC003 a UC006:** dashboard, atualização periódica, destaque de inversores offline e controle de acesso por perfil.
- **UC007 a UC009:** consulta, filtragem e exportação do relatório de divergências.
- **UC010:** acesso ao relatório para Gestor e Tesoureiro; Operador de Usina recebe HTTP 403.

Explique que as lacunas D01–D11 estão listadas em `docs/duvidas_stakeholders.md`. As decisões provisórias da implementação não substituem a confirmação dos stakeholders.

## 3. Demonstração da aplicação

1. Inicie a aplicação com `uv run python manage.py runserver` e abra `http://127.0.0.1:8000/medicoes/`.
2. Aplique filtros de usina e período e exporte a consulta em CSV ou Excel.
3. Acesse o dashboard com uma conta associada ao grupo `Gestor`, `Operador de Usina` ou `Técnico de Manutenção`.
4. Mostre o status dos inversores e o destaque do estado `Offline`.
5. Acesse `/relatorio-divergencias/` com uma conta `Gestor` ou `Tesoureiro`; filtre por usina e período e exporte CSV/Excel.
6. Mostre que uma conta Operador de Usina recebe HTTP 403 ao acessar o relatório.

Os dados em `paineis/data/` são exemplos sintéticos. Os testes usam arquivos JSON temporários.

## 4. Persistência e organização

As medições, os dados do dashboard e as linhas de demonstração do relatório ficam em arquivos JSON. Os arquivos temporários das fixtures isolam os testes. O SQLite configurado pelo Django serve somente às contas e sessões de autenticação; não armazena registros do módulo.

Mostre `paineis/repositorio.py`, `paineis/repositorio_dashboard.py`, `paineis/repositorio_divergencias.py`, os serviços e as views para explicar a separação de responsabilidades. Os templates Django ficam em `paineis/templates/`.

## 5. Testes automatizados

```bash
uv run pytest -q tests
uv run pytest -q functional_tests
uv run python manage.py check
```

Explique que os testes unitários verificam serviços, repositórios e permissões. Os testes funcionais usam Playwright/Chromium e interagem com a interface pelo navegador.

## 6. TDD e histórico de commits

Mostre `docs/evidencias-tdd.md` e consulte o histórico:

```bash
git log --oneline --decorate --graph
```

Explique os commits RED (teste falhando), GREEN (implementação mínima) e REFACTOR (melhoria com testes preservados). Os ciclos documentados para UC004–UC010 possuem commits próprios. O histórico de UC001–UC003 também registra a distinção entre código preexistente e trabalho feito em TDD. UC011 não tem ciclo TDD porque foi pulado e não possui critérios de aceitação.

## 7. Decisões técnicas e limitações

- UC007 recebe linhas com valores e status já preparados; não calcula diferença percentual nem aplica tolerância (D08).
- UC008 usa `MM/AAAA` e permite filtros isolados como escolha provisória (D09).
- UC009 exporta os sete campos visíveis e acompanha os filtros como escolha provisória; resposta a falha precisa de decisão (D10).
- UC010 bloqueia o perfil Operador com HTTP 403 e encaminha visitantes ao login; a apresentação final da negativa precisa de confirmação (D11).
- UC011 foi pulado por decisão do usuário. A feature 28874 não tem critérios de aceitação e ainda precisa definir ator, dados, contrato do endpoint, arquivo, filtros e feedback (D12).

## 8. Publicação

O repositório GitHub configurado para o projeto é `https://github.com/DaviPatricio06/vvts-bvapp-cenarios-teste.git`. Consulte `README.md` para os comandos de sincronização e envio. Confirme que a branch principal e os commits TDD estão publicados antes de apresentar o histórico no GitHub.
