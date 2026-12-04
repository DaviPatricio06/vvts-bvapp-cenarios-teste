from xml.etree import ElementTree as ET
from zipfile import ZipFile

from paineis.repositorio import carregar_medicoes
from paineis.servicos import filtrar_medicoes, gerar_csv, gerar_excel


MEDICOES = [
    {
        "timestamp": "2026-03-05T10:00:00-03:00",
        "inversor": "INV-01",
        "usina": "Solar Alfa",
        "valor": "125.50",
    },
    {
        "timestamp": "2026-03-20T11:30:00-03:00",
        "inversor": "INV-01",
        "usina": "Solar Alfa",
        "valor": "130.25",
    },
    {
        "timestamp": "2026-03-12T09:15:00-03:00",
        "inversor": "INV-03",
        "usina": "Solar Beta",
        "valor": "98.00",
    },
]


def test_carregar_medicoes_usa_o_arquivo_json_configurado(tmp_path, monkeypatch):
    arquivo = tmp_path / "medicoes.json"
    arquivo.write_text('[{"timestamp": "2026-03-01T00:00:00Z"}]', encoding="utf-8")
    monkeypatch.setenv("BVAPP_DATA_FILE", str(arquivo))

    assert carregar_medicoes() == [{"timestamp": "2026-03-01T00:00:00Z"}]


def test_filtrar_medicoes_aplica_periodo_usina_e_inversor():
    resultado = filtrar_medicoes(
        MEDICOES,
        {
            "data_inicial": "2026-03-01",
            "data_final": "2026-03-31",
            "usina": "Solar Alfa",
            "inversor": "INV-01",
        },
    )

    assert resultado == MEDICOES[:2]


def test_filtrar_medicoes_reflete_a_consulta_alterada():
    resultado = filtrar_medicoes(
        MEDICOES,
        {
            "data_inicial": "2026-03-01",
            "data_final": "2026-03-31",
            "usina": "Solar Beta",
            "inversor": "INV-03",
        },
    )

    assert resultado == [MEDICOES[2]]


def test_gerar_csv_contem_cabecalho_e_medicoes_da_consulta():
    conteudo = gerar_csv(MEDICOES[:2]).decode("utf-8-sig")

    assert conteudo.splitlines() == [
        "timestamp,inversor,usina,valor",
        "2026-03-05T10:00:00-03:00,INV-01,Solar Alfa,125.50",
        "2026-03-20T11:30:00-03:00,INV-01,Solar Alfa,130.25",
    ]


def test_gerar_excel_contem_cabecalho_e_medicoes_da_consulta(tmp_path):
    arquivo = tmp_path / "medicoes.xlsx"
    arquivo.write_bytes(gerar_excel(MEDICOES[:2]))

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
