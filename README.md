# BVapp didático: cenários de teste

Projeto individual de organização de cenários de teste do BVapp, elaborado a partir do backlog e do walkthrough de requisitos fornecidos. O escopo contém somente as quatro features indicadas:

- 23838 — Exportação de medições (Epic 23761)
- 23842 — Dashboard de indicadores (Epic 23761)
- 23865 — Relatório de divergências (Epic 23763)
- 28874 — Exportação de geração de Energia (Epic 23763)

**Autor informado no projeto:** Davi Patricio de Lima.

## Estrutura

```
bvapp-didatico/
├── config/                           # configuração do projeto Django
├── paineis/                          # exemplo didático Django original, preservado
├── functional_tests/
│   ├── test_rf001_inclusao_painel.py # arquivo original, com cenários fora do escopo removidos
│   └── test_ucNNN_*.py               # cenários documentais por caso de uso
└── docs/
    ├── rastreabilidade.md             # critérios de aceitação x casos de uso
    └── duvidas_stakeholders.md        # lacunas sem regras inventadas
```

Os arquivos `test_ucNNN_*.py` seguem o estilo narrativo do pacote de referência: objetivo, requisitos, ator, pré-condições, dados, resultado esperado, fluxo principal `[FP]`, fluxos alternativos `[A#]`, regras `[RN#]` e uma seção final de dúvidas para os stakeholders em cada arquivo. Não há código de automação nos cenários. A aplicação Django original foi mantida.

As quatro features somam 14 critérios de aceitação. A feature 28874 não possui CAs no backlog; o cenário registra essa lacuna sem criar requisitos.

## Casos de uso

| UC | Título |
|---|---|
| UC001 | Exportar medições da consulta corrente |
| UC002 | Tratar falha na exportação de medições |
| UC003 | Visualizar dashboard e tempo de carregamento |
| UC004 | Atualizar dashboard automaticamente |
| UC005 | Identificar inversor offline no dashboard |
| UC006 | Controlar acesso ao dashboard por perfil |
| UC007 | Consultar relatório de divergências por usina e período |
| UC008 | Filtrar relatório de divergências |
| UC009 | Exportar relatório de divergências |
| UC010 | Controlar acesso ao relatório por perfil |
| UC011 | Exportar dados de geração por usina e período (requisitos incompletos) |
