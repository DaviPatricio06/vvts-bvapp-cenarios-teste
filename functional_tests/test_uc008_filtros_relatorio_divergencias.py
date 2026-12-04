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


def test_uc008_fp_filtra_relatorio_por_usina_e_mes_ano(
    app_server_relatorio_divergencias,
):
    """Mantém somente a linha Solar Alfa de 03/2026 após aplicar ambos filtros."""
    from playwright.sync_api import sync_playwright
    from functional_tests.helpers import autenticar_perfil_relatorio

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page()
            autenticar_perfil_relatorio(
                page, app_server_relatorio_divergencias, "gestor"
            )
            page.goto(f"{app_server_relatorio_divergencias}/relatorio-divergencias/")
            page.get_by_label("Usina").select_option(label="Solar Alfa")
            page.get_by_label("Período").select_option(label="03/2026")
            page.get_by_role("button", name="Aplicar filtros").click()

            linhas = page.locator('[data-testid="registro-divergencia"]')
            assert linhas.count() == 1
            assert linhas.first.locator("td").all_text_contents() == [
                "03/2026",
                "Solar Alfa",
                "1.000 kWh",
                "950 kWh",
                "50 kWh",
                "5,26%",
                "Fora da tolerância",
            ]
        finally:
            browser.close()
