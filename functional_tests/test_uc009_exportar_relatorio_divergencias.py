"""
UC009 - Exportar relatório de divergências

Objetivo: Verificar a exportação do relatório em formato CSV ou Excel.

Requisitos:
- Feature 23865 - Relatório de divergências (Epic 23763)
- CA04 (24958) - o relatório pode ser exportado em CSV ou Excel

Ator:
- Gestor ou Tesoureiro

Pré-condições:
- O ator acessa o relatório.
- Existem registros listados; filtros podem estar aplicados.
- O ambiente permite obter os arquivos exportados.

Dados de teste:
- Um relatório com pelo menos dois registros.
- Uma execução com CSV e outra com Excel.
- Uma execução adicional com filtro por usina/período, para observar se a exportação acompanha a tela [D10].

Resultado esperado (resumo):
O sistema permite exportar o relatório em CSV ou Excel. O backlog não define se os filtros devem ser aplicados ao arquivo, quais colunas devem constar, nem a resposta a falhas.

Autor: Davi Patricio de Lima

# [FP] - EXPORTAR EM CSV
# ---------------------------------------------------------------

# O ator abre o relatório e seleciona CSV.
# O ator solicita a exportação.
# O sistema gera e disponibiliza um arquivo CSV.
# O ator abre o arquivo e verifica que os dados correspondem ao relatório,
# observando o escopo dos filtros como ponto pendente [D10].

# [A1] - EXPORTAR EM EXCEL
# ---------------------------------------------------------------

# O ator seleciona Excel e solicita a exportação.
# O sistema disponibiliza o arquivo no formato Excel.

# [A2] - EXPORTAR RELATÓRIO FILTRADO
# ---------------------------------------------------------------

# O ator filtra por usina e período antes de exportar.
# Verifica o conteúdo do arquivo; se inclui somente resultados filtrados ou
# todos os resultados precisa de definição [D10].

# [A3] - FALHA NA EXPORTAÇÃO
# ---------------------------------------------------------------

# A geração do arquivo falha.
# Mensagem e recuperação: NÃO DEFINIDAS no CA04 [D10].

# [RN1] - FORMATO DO ARQUIVO
# ---------------------------------------------------------------

# Formatos previstos pelo critério: CSV ou Excel.

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D10] O arquivo deve incluir somente as linhas filtradas ou todo o relatório? Quais colunas devem ser exportadas? Qual mensagem aparece se a geração falhar?


def test_uc009_fp_exporta_relatorio_em_csv(app_server_relatorio_divergencias, tmp_path):
    """Baixa o relatório visível em CSV com os campos apresentados na tela."""
    import csv

    from playwright.sync_api import sync_playwright
    from functional_tests.helpers import autenticar_perfil_relatorio

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page(accept_downloads=True)
            autenticar_perfil_relatorio(
                page, app_server_relatorio_divergencias, "gestor"
            )
            page.goto(f"{app_server_relatorio_divergencias}/relatorio-divergencias/")
            page.get_by_label("Formato de exportação").select_option("csv")
            with page.expect_download() as download_info:
                page.get_by_role("button", name="Exportar relatório").click()
            download = download_info.value
            arquivo = tmp_path / download.suggested_filename
            download.save_as(arquivo)

            assert arquivo.suffix == ".csv"
            with arquivo.open(encoding="utf-8-sig", newline="") as csv_file:
                leitor = csv.DictReader(csv_file)
                linhas = list(leitor)
            assert leitor.fieldnames == [
                "Mês/Ano",
                "Usina",
                "Energia medida",
                "Energia faturada",
                "Diferença absoluta",
                "Diferença percentual",
                "Status",
            ]
            assert [linha["Usina"] for linha in linhas] == ["Solar Alfa", "Solar Beta"]
        finally:
            browser.close()


def test_uc009_a1_exporta_relatorio_em_excel(app_server_relatorio_divergencias, tmp_path):
    """Baixa uma planilha XLSX contendo os registros e os campos visíveis."""
    from xml.etree import ElementTree as ET
    from zipfile import ZipFile

    from playwright.sync_api import sync_playwright
    from functional_tests.helpers import autenticar_perfil_relatorio

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page(accept_downloads=True)
            autenticar_perfil_relatorio(
                page, app_server_relatorio_divergencias, "gestor"
            )
            page.goto(f"{app_server_relatorio_divergencias}/relatorio-divergencias/")
            page.get_by_label("Formato de exportação").select_option("excel")
            with page.expect_download() as download_info:
                page.get_by_role("button", name="Exportar relatório").click()
            download = download_info.value
            arquivo = tmp_path / download.suggested_filename
            download.save_as(arquivo)

            assert arquivo.suffix == ".xlsx"
            with ZipFile(arquivo) as planilha:
                raiz = ET.fromstring(planilha.read("xl/worksheets/sheet1.xml"))
            valores = [item.text for item in raiz.findall(".//{*}c/{*}is/{*}t")]
            assert "Mês/Ano" in valores
            assert "Solar Alfa" in valores
            assert "Solar Beta" in valores
            assert "Fora da tolerância" in valores
        finally:
            browser.close()


def test_uc009_a2_exporta_somente_o_relatorio_filtrado(app_server_relatorio_divergencias, tmp_path):
    """A escolha técnica atual exporta o mesmo subconjunto exibido na tela."""
    import csv

    from playwright.sync_api import sync_playwright
    from functional_tests.helpers import autenticar_perfil_relatorio

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page(accept_downloads=True)
            autenticar_perfil_relatorio(
                page, app_server_relatorio_divergencias, "gestor"
            )
            page.goto(f"{app_server_relatorio_divergencias}/relatorio-divergencias/")
            page.get_by_label("Usina").select_option(label="Solar Alfa")
            page.get_by_label("Período").select_option(label="03/2026")
            page.get_by_role("button", name="Aplicar filtros").click()
            page.get_by_label("Formato de exportação").select_option("csv")
            with page.expect_download() as download_info:
                page.get_by_role("button", name="Exportar relatório").click()
            download = download_info.value
            arquivo = tmp_path / download.suggested_filename
            download.save_as(arquivo)

            with arquivo.open(encoding="utf-8-sig", newline="") as csv_file:
                linhas = list(csv.DictReader(csv_file))
            assert [linha["Usina"] for linha in linhas] == ["Solar Alfa"]
            assert [linha["Mês/Ano"] for linha in linhas] == ["03/2026"]
        finally:
            browser.close()
