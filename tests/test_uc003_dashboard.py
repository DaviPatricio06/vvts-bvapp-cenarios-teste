import json

from paineis.repositorio_dashboard import carregar_dashboard


def test_carregar_dashboard_le_dados_da_usina_e_inversores(tmp_path):
    dados_esperados = {
        "usina": "Solar Alfa",
        "geracao_atual": {"valor": "184.5", "unidade": "kWh"},
        "inversores": [
            {"codigo": "INV-01", "status": "Online"},
            {"codigo": "INV-02", "status": "Online"},
        ],
        "indicadores_desempenho": [
            {"nome": "Indicador A", "valor": "93.2", "unidade": "%"}
        ],
    }
    arquivo = tmp_path / "dashboard.json"
    arquivo.write_text(json.dumps(dados_esperados), encoding="utf-8")

    assert carregar_dashboard(arquivo) == dados_esperados
