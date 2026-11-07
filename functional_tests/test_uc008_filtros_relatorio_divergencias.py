"""
UC008 - Filtrar relatório de divergências

Objetivo: Verificar que o usuário consegue restringir o relatório por usina e período.

Requisitos:
- Feature 23865 - Relatório de divergências (Epic 23763)
- CA03 (24956) - filtrar o relatório por usina e período

Ator:
- Gestor ou Tesoureiro

Pré-condições:
- O relatório contém dados de pelo menos duas usinas e mais de um período.
- O ator está autorizado a abrir o relatório.

Dados de teste:
- Usinas Solar Alfa e Solar Beta.
- Períodos com divergências em 03/2026 e 04/2026.
- Filtro com Solar Alfa e um período que contenha dados.

Resultado esperado (resumo):
Com filtros aplicados, o relatório contém os registros correspondentes à usina e ao período informados. A forma do período e o comportamento sem filtro não são especificados.

Autor: Davi Patricio de Lima

# [FP] - FILTRAR POR USINA E PERÍODO
# ---------------------------------------------------------------

# O ator abre o relatório.
# O ator seleciona a usina Solar Alfa e informa o período de 03/2026 [D09].
# O ator aplica os filtros.
# O sistema apresenta somente os registros correspondentes aos critérios
# informados.
# O ator verifica que nenhuma linha da Solar Beta ou de outro período aparece.

# [A1] - SOMENTE USINA
# ---------------------------------------------------------------

# O ator seleciona Solar Alfa e deixa o período vazio.
# Comportamento esperado: NÃO DEFINIDO no CA03 [D09].

# [A2] - SOMENTE PERÍODO
# ---------------------------------------------------------------

# O ator informa um período sem selecionar usina.
# Comportamento esperado: NÃO DEFINIDO no CA03 [D09].

# [A3] - FILTRO SEM RESULTADO
# ---------------------------------------------------------------

# O ator aplica filtros para combinação sem registros.
# O CA não descreve mensagem ou estado vazio; registrar o comportamento
# observado sem fixar expectativa adicional.

# [RN1] - COMBINAÇÃO DOS FILTROS
# ---------------------------------------------------------------

# O CA cita filtro por usina e período, mas não define obrigatoriedade nem
# formato temporal [D09].

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D09] O campo período representa um mês/ano, um intervalo de meses, datas inicial/final ou outro formato? Os filtros podem ser usados isoladamente?
