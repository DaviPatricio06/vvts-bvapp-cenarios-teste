"""
UC005 - Identificar inversor offline no dashboard

Objetivo: Verificar que inversores offline podem ser identificados visualmente no dashboard.

Requisitos:
- Feature 23842 - Dashboard de indicadores (Epic 23761)
- CA04 (25113) - inversores offline são identificados visualmente de forma destacada

Ator:
- Gestor, Operador de Usina ou Técnico de Manutenção

Pré-condições:
- O ator acessa o dashboard da Usina Solar Alfa.
- INV-01 está online e INV-02 está no estado que o ambiente de teste considera offline.

Dados de teste:
- INV-01: online.
- INV-02: offline, segundo o estado configurado para o teste.
- Outros indicadores permanecem disponíveis.

Resultado esperado (resumo):
O dashboard diferencia visualmente o inversor offline e mantém identificável a qual inversor o status se refere. O critério não define a regra de determinação do estado offline nem a aparência exata do destaque.

Autor: Davi Patricio de Lima

# [FP] - EXIBIR INVERSOR OFFLINE
# ---------------------------------------------------------------

# O ator abre o dashboard.
# O sistema apresenta a lista/status dos inversores da usina.
# O ator localiza INV-02 e verifica um destaque visual que permita distingui-lo
# do INV-01 online [D06].
# O ator confirma que o destaque está associado ao inversor correto.

# [A1] - TODOS OS INVERSORES ONLINE
# ---------------------------------------------------------------

# INV-01 e INV-02 estão online.
# O ator confere que nenhum deles é apresentado como offline.

# [A2] - ESTADO INDEFINIDO OU SEM RESPOSTA
# ---------------------------------------------------------------

# O inversor deixa de responder, mas ainda não há regra acordada para o tempo
# que caracteriza offline. Resultado: NÃO DEFINIDO [D06].

# [RN1] - DESTAQUE VISUAL
# ---------------------------------------------------------------

# O CA requer identificação visual destacada; a forma específica precisa de
# definição para permitir validação uniforme [D06].

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D06] Qual evento ou intervalo sem comunicação caracteriza “offline”? Qual elemento visual deve destacar o inversor (rótulo, ícone, cor ou combinação)?

from functional_tests.helpers import autenticar_perfil_dashboard


def test_uc005_fp_destaca_visualmente_o_inversor_offline(
    app_server_dashboard_inversor_offline,
):
    """Confere destaque e associação do status offline ao INV-02."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page()
            autenticar_perfil_dashboard(page, app_server_dashboard_inversor_offline)
            page.goto(f"{app_server_dashboard_inversor_offline}/dashboard/")

            online = page.get_by_test_id("status-inversor-INV-01")
            offline = page.get_by_test_id("status-inversor-INV-02")
            linha_offline = page.locator('[data-inversor="INV-02"]')

            assert online.inner_text() == "Online"
            assert "status--normal" in online.get_attribute("class")
            assert offline.inner_text() == "Offline"
            assert "status--offline" in offline.get_attribute("class")
            assert linha_offline.get_by_text("INV-02").is_visible()
            assert offline.evaluate("element => getComputedStyle(element).backgroundColor") != (
                online.evaluate("element => getComputedStyle(element).backgroundColor")
            )
        finally:
            browser.close()


def test_uc005_a1_inversores_online_nao_recebem_destaque_offline(
    app_server_dashboard,
):
    """Confere o fluxo A1: ambos os inversores permanecem online."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page()
            autenticar_perfil_dashboard(page, app_server_dashboard)
            page.goto(f"{app_server_dashboard}/dashboard/")

            for codigo in ("INV-01", "INV-02"):
                status = page.get_by_test_id(f"status-inversor-{codigo}")
                assert status.inner_text() == "Online"
                assert "status--offline" not in status.get_attribute("class")
        finally:
            browser.close()
