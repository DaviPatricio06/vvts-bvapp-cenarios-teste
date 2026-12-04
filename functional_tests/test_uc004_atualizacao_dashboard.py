"""
UC004 - Atualizar dashboard automaticamente

Objetivo: Verificar que as informações do dashboard se atualizam periodicamente sem recarregamento manual.

Requisitos:
- Feature 23842 - Dashboard de indicadores (Epic 23761)
- CA02 (25111) - atualização automática a cada 15 minutos, sem necessidade de recarregamento manual

Ator:
- Gestor, Operador de Usina ou Técnico de Manutenção

Pré-condições:
- O ator está com o dashboard aberto e autorizado.
- O ambiente de teste permite controlar o tempo e alterar os dados de geração ou status de um inversor.

Dados de teste:
- Valor inicialmente exibido para a Usina Solar Alfa.
- Novo valor de geração ou novo status persistido durante a espera.
- Intervalo esperado: 15 minutos.

Resultado esperado (resumo):
Sem ação manual do ator, os dados do dashboard refletem a atualização após o ciclo de 15 minutos. O CA não define o que ocorre se a atualização falhar nem a tolerância do intervalo.

Autor: Davi Patricio de Lima

# [FP] - ATUALIZAÇÃO AUTOMÁTICA
# ---------------------------------------------------------------

# O ator abre o dashboard e registra o valor atual exibido.
# Uma nova medição é disponibilizada durante o período de observação.
# O ator mantém a página aberta, sem recarregar e sem acionar controles.
# Após o ciclo de 15 minutos, o sistema atualiza os dados exibidos.
# O ator verifica que o valor atualizado corresponde ao novo dado.

# [A1] - ATUALIZAÇÃO SEM MUDANÇA NOS DADOS
# ---------------------------------------------------------------

# Não há novo valor para um indicador no ciclo observado.
# O comportamento específico não está definido no CA; registrar o que ocorre
# sem assumir mensagem ou valor substituto [D05].

# [A2] - FALHA NA ATUALIZAÇÃO
# ---------------------------------------------------------------

# A atualização automática não consegue obter os novos dados.
# Resultado esperado: NÃO DEFINIDO no backlog [D05].

# [RN1] - PERIODICIDADE
# ---------------------------------------------------------------

# Atualizar automaticamente a cada 15 minutos sem exigir recarga manual.

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D05] Qual tolerância é aceita em torno dos 15 minutos? O que o usuário vê quando uma atualização falha ou os dados permanecem indisponíveis?

import json

from functional_tests.helpers import autenticar_perfil_dashboard


def test_uc004_fp_atualiza_sem_recarregar_a_pagina(app_server_dashboard_atualizacao):
    """Controla o relógio do navegador e verifica o ciclo de 15 minutos."""
    from playwright.sync_api import sync_playwright

    base_url, arquivo_dashboard = app_server_dashboard_atualizacao
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page()
            page.set_default_timeout(5000)
            autenticar_perfil_dashboard(page, base_url)
            page.clock.install()
            page.goto(f"{base_url}/dashboard/")

            geracao = page.get_by_test_id("geracao-atual")
            assert "184.5 kWh" in geracao.inner_text()
            url_inicial = page.url
            navegacoes = []
            page.on(
                "framenavigated",
                lambda frame: navegacoes.append(frame.url)
                if frame == page.main_frame
                else None,
            )

            dados = json.loads(arquivo_dashboard.read_text(encoding="utf-8"))
            dados["geracao_atual"]["valor"] = "205.7"
            arquivo_dashboard.write_text(json.dumps(dados), encoding="utf-8")
            page.clock.fast_forward(15 * 60 * 1000)
            page.wait_for_function(
                "document.querySelector('[data-testid=geracao-atual]').textContent.includes('205.7')"
            )

            assert "205.7 kWh" in geracao.inner_text()
            assert page.url == url_inicial
            assert navegacoes == []
        finally:
            browser.close()
