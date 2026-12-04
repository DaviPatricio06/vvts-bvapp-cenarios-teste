"""
UC010 - Controlar acesso ao relatório por perfil

Objetivo: Verificar o acesso ao relatório de divergências para os perfis Gestor e Tesoureiro.

Requisitos:
- Feature 23865 - Relatório de divergências (Epic 23763)
- CA05 (24959) - somente Gestor e Tesoureiro têm acesso ao relatório

Ator:
- Gestor
- Tesoureiro
- Operador de Usina (perfil não autorizado explicitamente listado)

Pré-condições:
- Há uma conta de teste por perfil.
- O relatório possui registros disponíveis.
- Cada tentativa ocorre em uma sessão independente.

Dados de teste:
- Conta Gestor.
- Conta Tesoureiro.
- Conta Operador de Usina.

Resultado esperado (resumo):
Gestor e Tesoureiro acessam o relatório. O Operador de Usina não deve ter acesso, pois o CA afirma “somente” os dois perfis; a forma da restrição não é especificada.

Autor: Davi Patricio de Lima

# [FP] - ACESSO COMO GESTOR
# ---------------------------------------------------------------

# O Gestor autentica-se e abre o relatório.
# O sistema permite acesso e apresenta os dados disponíveis.

# [A1] - ACESSO COMO TESOUREIRO
# ---------------------------------------------------------------

# O Tesoureiro autentica-se e abre o relatório.
# O sistema permite acesso conforme CA05.

# [A2] - ACESSO COMO OPERADOR DE USINA
# ---------------------------------------------------------------

# O Operador de Usina tenta abrir o relatório.
# O sistema não permite acesso, conforme a restrição “somente Gestor e
# Tesoureiro”. A forma da resposta fica para definição [D11].

# [A3] - ACESSO DIRETO
# ---------------------------------------------------------------

# O Operador tenta acessar o relatório por endereço direto, sem usar o menu.
# O acesso deve continuar restrito; a resposta visual/técnica não está
# especificada [D11].

# [RN1] - PERFIS AUTORIZADOS
# ---------------------------------------------------------------

# Perfis autorizados explicitamente: Gestor e Tesoureiro.

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D11] Como o acesso negado é apresentado: opção ausente, mensagem, redirecionamento ou resposta de bloqueio? Como tratar usuário não autenticado?


def test_uc010_fp_a1_a2_controla_acesso_conforme_perfil(app_server_relatorio_perfil):
    """Gestor e Tesoureiro entram; Operador recebe resposta de bloqueio."""
    from playwright.sync_api import sync_playwright

    from functional_tests.helpers import autenticar_perfil_relatorio

    base_url, username, perfil = app_server_relatorio_perfil
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page()
            autenticar_perfil_relatorio(page, base_url, username)
            resposta = page.goto(f"{base_url}/relatorio-divergencias/")

            if perfil in {"Gestor", "Tesoureiro"}:
                assert resposta.status == 200
                assert page.get_by_role(
                    "heading", name="Relatório de divergências"
                ).is_visible()
            else:
                assert resposta.status == 403
        finally:
            browser.close()
