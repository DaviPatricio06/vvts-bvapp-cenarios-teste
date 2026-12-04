"""
UC001 - Exportar medições da consulta corrente

Objetivo: Permitir que o usuário exporte em CSV ou Excel os dados da consulta de medições que está visualizando.

Requisitos:
- Feature 23838 - Exportação de medições (Epic 23761)
- CA01 (25101) - seleção do formato CSV ou Excel e geração do arquivo com os dados da consulta corrente
- CA02 (25103) - mesmos dados exibidos na consulta filtrada, incluindo timestamp, inversor, usina e valor
- CA03 (25104) - arquivo disponível para download sem recarregar a página

Ator:
- Usuário com acesso à consulta de medições (o CA não restringe perfil)

Pré-condições:
- O usuário está autenticado e na consulta de medições.
- A consulta foi preenchida com filtros válidos e exibe resultados.
- Existem registros de pelo menos dois inversores e/ou usinas no período, para permitir conferir que os filtros foram respeitados.

Dados de teste:
- Período: 01/03/2026 a 31/03/2026
- Usina: Solar Alfa
- Inversor: INV-01
- Formatos: CSV e Excel
- Campos mínimos esperados: timestamp, inversor, usina e valor

Resultado esperado (resumo):
O sistema gera e disponibiliza o arquivo no formato escolhido, sem recarregar a página. Os dados exportados correspondem à consulta corrente e incluem as quatro colunas indicadas no CA02. A extensão e o conteúdo refletem o formato selecionado.

Autor: Davi Patricio de Lima

# [FP] - EXPORTAR CONSULTA EM CSV
# ---------------------------------------------------------------

# O ator acessa a consulta histórica de medições.
# O ator informa período de 01/03/2026 a 31/03/2026, seleciona Solar Alfa e
# INV-01 e aplica os filtros.
# O sistema apresenta os resultados correspondentes aos filtros.
# O ator seleciona CSV e solicita a exportação.
# O sistema disponibiliza um arquivo CSV sem recarregar a página.
# O ator abre o arquivo e verifica timestamp, inversor, usina e valor em cada
# registro, conforme CA02.
# O ator compara as linhas exportadas com a consulta corrente [D01].

# [A1] - EXPORTAR EM EXCEL
# ---------------------------------------------------------------

# O ator mantém a consulta corrente e seleciona Excel.
# O ator solicita a exportação e recebe um arquivo Excel sem recarregar a página.
# O ator verifica os mesmos campos mínimos exigidos pelo CA02.

# [A2] - ALTERAR OS FILTROS DA CONSULTA
# ---------------------------------------------------------------

# O ator altera os filtros para Solar Beta e INV-03 e solicita novo arquivo.
# O conteúdo exportado acompanha a consulta corrente. A abrangência entre
# páginas permanece pendente de esclarecimento [D01].

# [A3] - CONSULTA SEM RESULTADOS
# ---------------------------------------------------------------

# O ator aplica filtros para os quais não há medições.
# A exportação sem linhas não foi definida; registrar o comportamento observado
# sem presumir mensagem nem arquivo vazio.
# Observação obtida nesta versão: a página mostra "Nenhuma medição encontrada";
# CSV e Excel iniciam o download com somente o cabeçalho. Isso não é um critério
# de aceitação e permanece sujeito à decisão dos stakeholders.

# [RN1] - CORRESPONDÊNCIA DA CONSULTA
# ---------------------------------------------------------------

# O CA02 exige os mesmos dados da consulta filtrada e as colunas timestamp,
# inversor, usina e valor. Paginação, colunas extras e unidade permanecem
# pendentes [D01].

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D01] O arquivo contém todos os resultados da consulta filtrada ou somente os registros da página atual? Há colunas adicionais? Qual unidade representa o campo valor?

import csv
import os
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from functional_tests.helpers import aplicar_filtros


def test_uc001_fp_exportar_consulta_filtrada_em_csv(app_server, tmp_path):
    """Automatiza o FP do UC001 por navegador, do filtro ao download CSV."""
    from playwright.sync_api import sync_playwright

    base_url = os.getenv("BVAPP_BASE_URL", app_server).rstrip("/")
    campos_obrigatorios = {"timestamp", "inversor", "usina", "valor"}

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page(accept_downloads=True)
            page.set_default_timeout(2000)
            page.goto(f"{base_url}/medicoes/")

            aplicar_filtros(page, "2026-03-01", "2026-03-31", "Solar Alfa", "INV-01")

            tabela = page.get_by_role("table")
            cabecalhos = [
                texto.strip().casefold()
                for texto in tabela.locator("thead th").all_inner_texts()
            ]
            assert campos_obrigatorios <= set(cabecalhos)

            indices = {campo: cabecalhos.index(campo) for campo in campos_obrigatorios}
            linhas_visiveis = []
            for linha in tabela.locator("tbody tr").all():
                celulas = [
                    texto.strip() for texto in linha.locator("td").all_inner_texts()
                ]
                linhas_visiveis.append(
                    {campo: celulas[indice] for campo, indice in indices.items()}
                )

            assert linhas_visiveis
            assert all(linha["usina"] == "Solar Alfa" for linha in linhas_visiveis)
            assert all(linha["inversor"] == "INV-01" for linha in linhas_visiveis)

            url_consulta = page.url
            navegacoes = []
            page.on(
                "framenavigated",
                lambda frame: navegacoes.append(frame.url)
                if frame == page.main_frame
                else None,
            )
            page.get_by_label("Formato de exportação").select_option("csv")
            with page.expect_download() as download_info:
                page.get_by_role("button", name="Exportar").click()

            download = download_info.value
            arquivo = tmp_path / download.suggested_filename
            download.save_as(arquivo)

            assert arquivo.suffix.casefold() == ".csv"
            assert page.url == url_consulta
            assert navegacoes == []

            with arquivo.open(encoding="utf-8-sig", newline="") as csv_file:
                leitor = csv.DictReader(csv_file)
                nomes_colunas_csv = {
                    campo.strip().casefold(): campo for campo in leitor.fieldnames or []
                }
                linhas_csv = list(leitor)

            assert campos_obrigatorios <= set(nomes_colunas_csv)
            linhas_exportadas = [
                {
                    campo: linha[nomes_colunas_csv[campo]]
                    for campo in campos_obrigatorios
                }
                for linha in linhas_csv
            ]
            assert linhas_exportadas == linhas_visiveis
        finally:
            browser.close()


def test_uc001_a1_exportar_consulta_filtrada_em_excel(app_server, tmp_path):
    """Confere o formato XLSX, os dados filtrados e o download sem navegação."""
    from playwright.sync_api import sync_playwright

    base_url = os.getenv("BVAPP_BASE_URL", app_server).rstrip("/")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page(accept_downloads=True)
            page.set_default_timeout(2000)
            page.goto(f"{base_url}/medicoes/")
            aplicar_filtros(page, "2026-03-01", "2026-03-31", "Solar Alfa", "INV-01")

            url_consulta = page.url
            navegacoes = []
            page.on(
                "framenavigated",
                lambda frame: navegacoes.append(frame.url)
                if frame == page.main_frame
                else None,
            )
            page.get_by_label("Formato de exportação").select_option("excel")
            with page.expect_download() as download_info:
                page.get_by_role("button", name="Exportar").click()
            download = download_info.value
            arquivo = tmp_path / download.suggested_filename
            download.save_as(arquivo)

            assert arquivo.suffix.casefold() == ".xlsx"
            assert page.url == url_consulta
            assert navegacoes == []
            with ZipFile(arquivo) as planilha:
                raiz = ET.fromstring(planilha.read("xl/worksheets/sheet1.xml"))
            valores = [
                elemento.text or ""
                for elemento in raiz.iter()
                if elemento.tag.endswith("}t")
            ]
            assert valores == [
                "timestamp", "inversor", "usina", "valor",
                "2026-03-05T10:00:00-03:00", "INV-01", "Solar Alfa", "125.50",
                "2026-03-20T11:30:00-03:00", "INV-01", "Solar Alfa", "130.25",
            ]
        finally:
            browser.close()


def test_uc001_a2_exportar_consulta_apos_alterar_filtros(app_server, tmp_path):
    """Garante que uma nova exportação acompanhe os filtros atualizados."""
    from playwright.sync_api import sync_playwright

    base_url = os.getenv("BVAPP_BASE_URL", app_server).rstrip("/")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        try:
            page = browser.new_page(accept_downloads=True)
            page.set_default_timeout(2000)
            page.goto(f"{base_url}/medicoes/")
            aplicar_filtros(page, "2026-03-01", "2026-03-31", "Solar Alfa", "INV-01")

            aplicar_filtros(page, "2026-03-01", "2026-03-31", "Solar Beta", "INV-03")
            linhas = page.get_by_role("table").locator("tbody tr").all_inner_texts()
            assert linhas == ["2026-03-12T09:15:00-03:00\tINV-03\tSolar Beta\t98.00"]

            page.get_by_label("Formato de exportação").select_option("csv")
            with page.expect_download() as download_info:
                page.get_by_role("button", name="Exportar").click()
            download = download_info.value
            arquivo = tmp_path / download.suggested_filename
            download.save_as(arquivo)

            with arquivo.open(encoding="utf-8-sig", newline="") as csv_file:
                leitor = csv.DictReader(csv_file)
                assert list(leitor) == [
                    {
                        "timestamp": "2026-03-12T09:15:00-03:00",
                        "inversor": "INV-03",
                        "usina": "Solar Beta",
                        "valor": "98.00",
                    }
                ]
        finally:
            browser.close()
