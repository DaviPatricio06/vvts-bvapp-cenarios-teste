from django.test import Client

from paineis.servicos_relatorio import filtrar_relatorio_divergencias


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


def test_filtrar_relatorio_combina_usina_e_mes_ano():
    resultado = filtrar_relatorio_divergencias(
        REGISTROS,
        usina="Solar Alfa",
        mes_ano="03/2026",
    )

    assert resultado == [REGISTROS[0]]


def test_pagina_aplica_filtros_selecionados(
    tmp_path, monkeypatch, usuario_relatorio
):
    import json

    arquivo = tmp_path / "relatorio.json"
    arquivo.write_text(json.dumps(REGISTROS), encoding="utf-8")
    monkeypatch.setenv("BVAPP_DIVERGENCIAS_DATA_FILE", str(arquivo))

    cliente = Client()
    cliente.force_login(usuario_relatorio)
    resposta = cliente.get(
        "/relatorio-divergencias/",
        {"usina": "Solar Alfa", "mes_ano": "03/2026"},
    )

    assert resposta.status_code == 200
    assert resposta.context["registros"] == [REGISTROS[0]]
    assert resposta.context["filtros"] == {
        "usina": "Solar Alfa",
        "mes_ano": "03/2026",
    }
