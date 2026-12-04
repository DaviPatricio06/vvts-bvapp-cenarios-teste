"""Ações reutilizáveis nos testes funcionais do módulo de medições."""


def aplicar_filtros(page, data_inicial, data_final, usina, inversor):
    page.get_by_label("Data inicial").fill(data_inicial)
    page.get_by_label("Data final").fill(data_final)
    page.get_by_label("Usina").select_option(label=usina)
    page.get_by_label("Inversor").select_option(label=inversor)
    page.get_by_role("button", name="Aplicar filtros").click()
