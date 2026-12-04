import csv
import io
import json
from zipfile import ZipFile
from xml.etree import ElementTree as ET

from django.test import Client

from paineis.servicos_relatorio import (
    CABECALHOS_EXPORTACAO_RELATORIO,
    gerar_csv_relatorio,
    gerar_excel_relatorio,
)


REGISTROS = [
    {
        "mes_ano": "03/2026",
        "usina": "Solar Alfa",
        "energia_medida": "1.000 kWh",
        "energia_faturada": "950 kWh",
        "diferenca_absoluta": "50 kWh",
        "diferenca_percentual": "5,26%",
        "status": "Fora da tolerância",
    },
    {
        "mes_ano": "04/2026",
        "usina": "Solar Beta",
        "energia_medida": "800 kWh",
        "energia_faturada": "760 kWh",
        "diferenca_absoluta": "40 kWh",
        "diferenca_percentual": "5,26%",
        "status": "Fora da tolerância",
    },
]


def _configurar_dados(tmp_path, monkeypatch):
    arquivo = tmp_path / "relatorio.json"
    arquivo.write_text(json.dumps(REGISTROS), encoding="utf-8")
    monkeypatch.setenv("BVAPP_DIVERGENCIAS_DATA_FILE", str(arquivo))


def test_gerar_csv_relatorio_exporta_cabecalhos_e_registros():
    conteudo = gerar_csv_relatorio(REGISTROS).decode("utf-8-sig")
    leitor = csv.DictReader(io.StringIO(conteudo))

    assert leitor.fieldnames == list(CABECALHOS_EXPORTACAO_RELATORIO)
    assert list(leitor) == [
        {
            "Mês/Ano": "03/2026",
            "Usina": "Solar Alfa",
            "Energia medida": "1.000 kWh",
            "Energia faturada": "950 kWh",
            "Diferença absoluta": "50 kWh",
            "Diferença percentual": "5,26%",
            "Status": "Fora da tolerância",
        },
        {
            "Mês/Ano": "04/2026",
            "Usina": "Solar Beta",
            "Energia medida": "800 kWh",
            "Energia faturada": "760 kWh",
            "Diferença absoluta": "40 kWh",
            "Diferença percentual": "5,26%",
            "Status": "Fora da tolerância",
        },
    ]


def test_gerar_excel_relatorio_cria_planilha_com_sete_colunas():
    with ZipFile(io.BytesIO(gerar_excel_relatorio(REGISTROS))) as arquivo:
        raiz = ET.fromstring(arquivo.read("xl/worksheets/sheet1.xml"))

    valores = [
        elemento.text
        for elemento in raiz.findall(".//{*}sheetData/{*}row/{*}c/{*}is/{*}t")
    ]
    assert valores[:7] == list(CABECALHOS_EXPORTACAO_RELATORIO)
    assert "Solar Alfa" in valores
    assert "Solar Beta" in valores


def test_exportacao_csv_respeita_filtros_da_consulta(
    tmp_path, monkeypatch, usuario_relatorio
):
    _configurar_dados(tmp_path, monkeypatch)

    cliente = Client()
    cliente.force_login(usuario_relatorio)
    resposta = cliente.post(
        "/relatorio-divergencias/",
        {"formato": "csv", "usina": "Solar Alfa", "mes_ano": "03/2026"},
    )

    assert resposta.status_code == 200
    assert resposta["Content-Disposition"] == 'attachment; filename="relatorio-divergencias.csv"'
    leitor = csv.DictReader(io.StringIO(resposta.content.decode("utf-8-sig")))
    assert list(leitor)[0]["Usina"] == "Solar Alfa"
    assert list(csv.DictReader(io.StringIO(resposta.content.decode("utf-8-sig"))))[0]["Mês/Ano"] == "03/2026"
