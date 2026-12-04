"""Ações reutilizáveis nos testes funcionais do módulo de medições."""


def aplicar_filtros(page, data_inicial, data_final, usina, inversor):
    page.get_by_label("Data inicial").fill(data_inicial)
    page.get_by_label("Data final").fill(data_final)
    page.get_by_label("Usina").select_option(label=usina)
    page.get_by_label("Inversor").select_option(label=inversor)
    page.get_by_role("button", name="Aplicar filtros").click()


def autenticar_perfil_dashboard(page, base_url, username="gestor"):
    """Autentica a conta Gestor criada pelo servidor funcional de dashboard."""
    autenticar_usuario(page, base_url, username, "/dashboard/")


def autenticar_perfil_relatorio(page, base_url, username):
    """Autentica uma conta usada nos fluxos funcionais de relatório."""
    autenticar_usuario(page, base_url, username, "/relatorio-divergencias/")


def autenticar_usuario(page, base_url, username, destino):
    """Autentica um usuário e aguarda o caminho de redirecionamento esperado."""
    page.goto(f"{base_url}/accounts/login/?next={destino}")
    page.get_by_label("Usuário").fill(username)
    page.get_by_label("Senha").fill("teste123")
    page.get_by_role("button", name="Entrar").click()
    page.wait_for_url(f"{base_url}{destino}")
