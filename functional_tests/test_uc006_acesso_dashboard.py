"""
UC006 - Controlar acesso ao dashboard por perfil

Feature 23842, CA05 (25114). Verifica acesso dos três perfis explicitamente
listados. O cenário não presume a resposta para perfil não listado ou anônimo
enquanto D07 não for esclarecida.
"""

from playwright.sync_api import sync_playwright


def test_uc006_fp_a1_a2_perfis_autorizados_acessam_dashboard(
    app_server_dashboard_perfil,
):
    """Cada perfil permitido autentica e visualiza o dashboard."""
    base_url, username = app_server_dashboard_perfil

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page()
            page.goto(f"{base_url}/accounts/login/")
            page.get_by_label("Usuário").fill(username)
            page.get_by_label("Senha").fill("teste123")
            page.get_by_role("button", name="Entrar").click()

            page.wait_for_url(f"{base_url}/dashboard/")
            assert page.get_by_role("heading", name="Dashboard da usina Solar Alfa").is_visible()
            assert page.request.get(f"{base_url}/dashboard/dados/").status == 200
        finally:
            browser.close()
