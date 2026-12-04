# Evidências de TDD — UC001

O commit inicial `63c067f` contém código de UC001 escrito antes deste ciclo de TDD e não é evidência das etapas RED/GREEN/REFACTOR. Os ciclos abaixo registram a extração testada das regras e do repositório JSON; eles não atribuem retroativamente TDD à implementação inicial.

## Regras de filtragem e exportação

1. **RED — `2b4de8a`** (`test: cobrir regras de exportacao do UC001 - RED`): `uv run pytest -q tests/test_uc001_medicoes.py` falhou na coleta porque `paineis.servicos` ainda não existia.
2. **GREEN — `38b9605`** (`feat: implementar filtros e exportadores do UC001 - GREEN`): criados os serviços de filtragem, CSV e XLSX. O comando passou com `4 passed`.
3. **REFACTOR — `a1cfc97`:** ações repetidas do navegador foram extraídas para `functional_tests/helpers.py`; foi incluída a automação do cenário A2 e atualizadas a rastreabilidade e a observação de A3. Após a refatoração, `uv run pytest -q tests` passou com `5 passed` e `uv run python manage.py check` passou. Na validação local do usuário, os três testes funcionais do UC001 passaram.

## Leitura de medições JSON

1. **RED — `85b2a46`** (`test: cobrir leitura JSON do UC001 - RED`): o mesmo comando falhou na coleta porque `paineis.repositorio` ainda não existia.
2. **GREEN — `d09b115`** (`feat: ler medicoes de repositorio JSON - GREEN`): criado o repositório, arquivo de dados de demonstração e integração com a view. O comando passou com `5 passed`.
3. **REFACTOR — `a1cfc97`:** o teste de leitura JSON e a separação entre repositório e view foram mantidos; a refatoração compartilhada dos testes e da documentação concluiu o ciclo do UC. A verificação unitária passou com `5 passed`, e o Django check não apontou problemas. Na validação local do usuário, os três testes funcionais do UC001 passaram.

Os dois REDs registram a criação das abstrações cobertas pelos testes, não uma falha das telas que já estavam no commit inicial. Os testes funcionais Playwright devem ser executados no ambiente local para validar os fluxos de navegador.

## Falha de exportação — UC002

1. **RED — `2b47994`** (`test: automatizar falhas de exportacao do UC002 - RED`): os testes unitários falharam nos dois formatos porque a view deixava a exceção do exportador propagar; o teste funcional também não encontrou ainda a fixture de falha simulada.
2. **GREEN — `de638a8`** (`feat: informar falhas de exportacao do UC002 - GREEN`): a view passou a renderizar uma mensagem de erro sem cabeçalho de download, e a fixture parametrizada simula falha em CSV e Excel.
3. **REFACTOR — `8ffe9e1`** (`refactor: organizar tratamento de falha do UC002`): a montagem da resposta de download foi extraída para `_resposta_exportacao`; a mensagem foi mantida genérica para não definir política de retentativa enquanto D02 segue em aberto.

Após GREEN e REFACTOR, `uv run pytest -q tests` passou com **7 testes** e `uv run python manage.py check` não apontou problemas. Na validação local do usuário, os testes funcionais de UC001 e UC002 passaram juntos: **5 passed em 4,16 s**.

## Visualização do dashboard — UC003

1. **RED — `7c61575`** (`test: cobrir visualizacao do dashboard UC003 - RED`): o teste unitário falhou na coleta porque `paineis.repositorio_dashboard` ainda não existia; o teste funcional também indicou que a fixture `app_server_dashboard` não havia sido criada.
2. **GREEN — `e158c73`** (`feat: implementar dashboard UC003 - GREEN`): criados a leitura JSON, a rota `/dashboard/`, a interface e a fixture temporária com Solar Alfa, dois inversores e um indicador configurável. `uv run pytest -q tests` passou com **8 testes** e o Django check passou.
3. **REFACTOR — `6e0d111`** (`refactor: compartilhar leitura JSON entre repositorios`): a leitura comum de arquivos JSON foi extraída para `paineis/armazenamento_json.py`. Após a refatoração, os oito testes unitários e o Django check passaram; o Django test client confirmou HTTP 200 e dados renderizados.

Na validação local do usuário, `uv run pytest -q tests` passou com **8 testes**, os testes funcionais de UC001 a UC003 passaram juntos com **6 passed em 4,63 s**, e `uv run python manage.py check` não apontou problemas. O teste funcional mede o clique no link do dashboard até a navegação completa, em ambiente local, e verifica o limite de 2 segundos nesse contexto. D04 mantém em aberto as condições oficiais de carga e ambiente. D03 mantém em aberto quais indicadores e qual semântica de “geração atual” devem ser usados; os nomes e valores da massa atual são dados sintéticos de demonstração, sem cálculo de negócio.

## Atualização automática do dashboard — UC004

1. **RED — `1504ebf`** (`test: automatizar atualizacao periodica UC004 - RED`): o teste unitário recebeu 404 porque `/dashboard/dados/` ainda não existia; o teste funcional falhou na preparação porque a fixture de dados mutáveis ainda não existia.
2. **GREEN — `86f809c`** (`feat: atualizar dashboard automaticamente a cada 15 minutos - GREEN`): criada a API JSON sem cache, o polling de 15 minutos no navegador e a fixture que permite alterar o JSON durante o teste.
3. **REFACTOR — `c8b66c2`** (`refactor: separar atualizacao das secoes do dashboard`): a atualização dos valores, status dos inversores e indicadores foi separada em funções JavaScript menores.

Após GREEN e REFACTOR, `uv run pytest -q tests` passou com **9 testes** e o Django check passou. Na validação local do usuário, UC004 passou junto aos UCs 003, 005 e 006 no conjunto Playwright: **7 passed em 9,95 s**. A1 e A2 permanecem sem expectativas automatizadas enquanto D05 não define o comportamento quando os dados não mudam ou a atualização falha.

## Destaque de inversor offline — UC005

1. **RED — `0609fd3`** (`test: cobrir destaque de inversor offline UC005 - RED`): o teste de renderização falhou porque não havia classes visuais para os status e a fixture offline ainda não existia.
2. **RED adicional — `5814cb9`** (`test: cobrir estado online do UC005 - RED`): adicionados os testes para garantir que inversores online não recebam o destaque offline; ambos falharam antes da implementação.
3. **GREEN — `3c1e3e6`** (`feat: destacar inversores offline no dashboard - GREEN`): status explicitamente igual a `Offline` recebe classe visual de destaque e mantém o texto associado ao código do inversor; o mesmo estilo é atualizado durante o polling do UC004.
4. **REFACTOR — `a50d8c3`** (`refactor: centralizar estilo do status do inversor`): a atualização visual do status foi isolada em função JavaScript compartilhada.

Após GREEN e REFACTOR, `uv run pytest -q tests` passou com **11 testes**, o Django check passou e o test client confirmou o destaque no HTML. Na validação local do usuário, o UC005 passou no conjunto Playwright dos UCs 003 a 006: **7 passed em 9,95 s**. A detecção depende do status explícito no JSON; não foi criada regra baseada em tempo sem comunicação. A cor e o estilo são uma escolha de implementação a confirmar em D06.

## Controle de acesso ao dashboard — UC006

1. **RED — `af412e2`** (`test: adicionar testes de acesso por perfil UC006 - RED`): os testes para Gestor, Operador de Usina e Técnico de Manutenção falharam na coleta porque os apps de autenticação e grupos ainda não estavam registrados no Django.
2. **GREEN — `c3aa75a`** (`feat: controlar acesso ao dashboard por perfil UC006 - GREEN`): habilitados autenticação por sessão, tela de login e verificação dos grupos autorizados na página e na API JSON. Os testes funcionais anteriores do dashboard passaram a autenticar antes de abrir a página.
3. **REFACTOR — `2ce880c`** (`refactor: separar autorizacao do dashboard`): a lista de perfis e a verificação de acesso foram extraídas para `paineis/permissoes.py`.

Após GREEN e REFACTOR, `uv run pytest -q tests` passou com **14 testes** e `uv run python manage.py check` não apontou problemas. Na validação local do usuário, os testes funcionais de UC003 a UC006 passaram juntos com **7 passed em 9,95 s**. A política atual para perfil não listado (403) e usuário anônimo (redirecionamento para login) é uma decisão técnica provisória; D07 permanece para confirmação.

## Consulta do relatório de divergências — UC007

1. **RED — `0f1d099`** (`test: adicionar testes do UC007 - RED`): o teste unitário falhou na coleta porque `paineis.repositorio_divergencias` ainda não existia; foi incluído o cenário Playwright executável para verificar os sete campos do CA02.
2. **GREEN — `c9aa78c`** (`feat: implementar consulta de divergencias UC007 - GREEN`): criada leitura de linhas JSON, rota `/relatorio-divergencias/`, tabela com os sete campos e dados sintéticos de demonstração. O código mostra os valores recebidos sem recalcular percentual, classificar ou filtrar por tolerância.
3. **REFACTOR — `257c34d`** (`refactor: reutilizar massa de teste do UC007`): a massa JSON unitária foi extraída para uma constante e helper compartilhados pelos testes de repositório e view.

Após GREEN e REFACTOR, o teste unitário do UC007 passou com **2 passed**, a suíte unitária completa com **16 passed**, o Django check passou e o teste funcional passou com **1 passed em 0,65 s** na validação local do usuário. Os valores do JSON são demonstração sintética; D08 mantém indefinidos a tolerância, a fórmula percentual e quais registros devem compor a listagem.

## Filtros do relatório de divergências — UC008

1. **RED — `68cb334`** (`test: adicionar filtros do UC008 - RED`): a coleta dos testes unitários falhou porque `paineis.servicos_relatorio` ainda não existia. O cenário funcional foi automatizado para selecionar Solar Alfa e 03/2026.
2. **GREEN — `1cdea85`** (`feat: filtrar divergencias por usina e periodo UC008 - GREEN`): adicionados filtros combinados por usina e pelo texto mês/ano, com opções derivadas das linhas disponíveis no JSON.
3. **REFACTOR — `c92b7ba`** (`refactor: centralizar opcoes de filtro do relatorio`): extraída a geração de opções distintas para uma função reutilizável que mantém a ordem da fonte.

Após GREEN e REFACTOR, `uv run pytest -q tests` passou com **18 testes**, o Django check passou e os testes funcionais de UC007/UC008 foram coletados. Na validação local do usuário, UC007 e UC008 passaram juntos com **2 passed em 1,33 s**. D09 registra que o formato mostrado no cenário (`MM/AAAA`) foi adotado como escolha técnica e que campos isolados também são aceitos, sem cenário automatizado para esses fluxos.

## Exportação do relatório de divergências — UC009

1. **RED — `2ed93d7`** (`test: adicionar exportacao do UC009 - RED`): os testes unitários falharam na coleta porque os geradores de relatório ainda não existiam; foram adicionados cenários Playwright para CSV, Excel e exportação após filtro.
2. **GREEN — `6f0b7bd`** (`feat: exportar relatorio em CSV e Excel UC009 - GREEN`): implementados downloads CSV/XLSX com os sete campos apresentados na tela. A exportação usa os filtros atuais, escolha técnica provisória enquanto D10 está aberta.
3. **REFACTOR — `b77e6a0`** (`refactor: centralizar montagem da exportacao do UC009`): a seleção de conteúdo, MIME type e nome do arquivo foi centralizada no serviço do relatório.

Após GREEN e REFACTOR, `uv run pytest -q tests` passou com **21 testes**, incluindo três testes unitários de exportação, e o Django check passou. Na validação local do usuário, a suíte funcional de UC007 a UC009 passou com **5 passed em 3,41 s**. O cenário de falha não recebeu expectativa automatizada porque D10 não define a resposta; a view ainda não trata esse erro.

## Controle de acesso ao relatório — UC010

1. **RED — `4d8935a`** (`test: adicionar controle de acesso ao relatorio UC010 - RED`): o teste do Operador falhou porque a view pública do relatório respondia HTTP 200 em vez de restringir o perfil, inclusive no POST de exportação.
2. **GREEN — `60ac0e2`** (`feat: controlar acesso ao relatorio UC010 - GREEN`): adicionada autorização dos grupos Gestor e Tesoureiro à rota do relatório e exportação; Operador recebe HTTP 403. Os testes de UC007–UC009 passaram a autenticar uma conta Gestor.
3. **REFACTOR — `5c5c859`** (`refactor: compartilhar massa JSON dos testes do relatorio`): a fixture JSON usada pelos testes funcionais de relatório foi compartilhada.

Após GREEN e REFACTOR, `uv run pytest -q tests` passou com **24 testes** e o Django check passou. Na validação local do usuário, os testes funcionais de UC007 a UC010 passaram juntos com **8 passed em 12,07 s**. D11 mantém pendente a confirmação do formato da negativa e do comportamento anônimo.

## Exportação de geração — UC011

O UC011 foi pulado por decisão do usuário e não iniciou um ciclo RED/GREEN/REFACTOR. A feature 28874 não possui critérios de aceitação; o cenário identifica apenas referências técnicas a um endpoint GET e a um modal, sem definir ator, dados retornados, formato do arquivo, filtros ou resultados verificáveis. D12 lista as decisões necessárias caso o caso de uso volte ao escopo. Nenhum teste ou código foi criado para UC011.
