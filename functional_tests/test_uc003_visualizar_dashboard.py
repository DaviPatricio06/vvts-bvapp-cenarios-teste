"""
UC003 - Visualizar dashboard e tempo de carregamento

Objetivo: Verificar a apresentação do dashboard com a geração atual, o status dos inversores e os indicadores de desempenho da usina.

Requisitos:
- Feature 23842 - Dashboard de indicadores (Epic 23761)
- CA01 (25110) - exibir métricas de geração atual, status de cada inversor e indicadores de desempenho da usina
- CA03 (25112) - carregar em até 2 segundos conforme RNF-03

Ator:
- Gestor, Operador de Usina ou Técnico de Manutenção (perfis com acesso definidos no CA05; ver UC006)

Pré-condições:
- O ator autenticou-se e tem acesso ao dashboard.
- A usina possui dados de geração e ao menos um inversor cadastrado.
- Estão disponíveis os dados necessários para exibição.

Dados de teste:
- Usina Solar Alfa.
- Inversores INV-01 e INV-02 com status e medições conhecidos.
- Valores de geração do período atual conhecidos para comparação visual.

Resultado esperado (resumo):
O dashboard exibe as categorias indicadas no CA01 e termina de carregar em até 2 segundos. O requisito não enumera os indicadores de desempenho nem as condições de medição do tempo, que ficam registradas como dúvidas.

Autor: Davi Patricio de Lima

# [FP] - ABRIR O DASHBOARD
# ---------------------------------------------------------------

# O ator seleciona a opção do dashboard.
# O sistema apresenta a página com as métricas de geração atual, o status
# individual dos inversores e os indicadores de desempenho da usina [D03].
# O ator confere os valores apresentados com os dados de teste conhecidos.
# Mede-se o intervalo entre a solicitação da página e o carregamento conforme
# condições a esclarecer [D04]; o limite especificado é de 2 segundos.

# [A1] - AUSÊNCIA DE ALGUM DADO
# ---------------------------------------------------------------

# Uma fonte de dados não possui valor para um dos indicadores.
# Resultado esperado para valor ausente: NÃO DEFINIDO no CA01 [D03].
# Não se presume exibição de zero, mensagem ou ocultação do indicador.

# [RN1] - TEMPO DE CARREGAMENTO
# ---------------------------------------------------------------

# O CA03 estabelece até 2 segundos conforme RNF-03. Método e ambiente de
# medição precisam ser definidos para que a verificação seja reproduzível [D04].

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D03] Quais indicadores de desempenho devem aparecer e como são calculados? O que significa “geração atual” (instante, dia ou ciclo)?
# [D04] Em qual ambiente, volume de dados e número de usuários simultâneos deve ser medido o limite de 2 segundos do RNF-03? O tempo inclui toda a página ou apenas os indicadores?

from time import perf_counter

from functional_tests.helpers import autenticar_perfil_dashboard


def test_uc003_fp_exibe_dashboard_e_carrega_em_ate_dois_segundos(
    app_server_dashboard,
):
    """Verifica categorias do CA01 e mede a navegação local completa."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page()
            page.set_default_timeout(3000)
            autenticar_perfil_dashboard(page, app_server_dashboard)
            page.goto(f"{app_server_dashboard}/medicoes/")
            inicio = perf_counter()
            page.get_by_role("link", name="Dashboard").click()
            duracao = perf_counter() - inicio

            assert page.url.endswith("/dashboard/")
            assert duracao <= 2.0
            assert page.get_by_role("heading", name="Dashboard da usina Solar Alfa").is_visible()
            assert page.get_by_test_id("geracao-atual").inner_text() == "184.5 kWh"
            assert page.get_by_text("INV-01").is_visible()
            assert page.get_by_text("INV-02").is_visible()
            assert page.get_by_text("Online", exact=True).count() == 2
            assert page.get_by_role("heading", name="Indicadores de desempenho").is_visible()
            assert page.get_by_text("Indicador A").is_visible()
            assert page.get_by_text("93.2 %").is_visible()
        finally:
            browser.close()
