import json

from django.test import Client


def test_dashboard_destaca_status_offline_no_inversor_correto(
    tmp_path, monkeypatch
):
    dados = {
        "usina": "Solar Alfa",
        "geracao_atual": {"valor": "184.5", "unidade": "kWh"},
        "inversores": [
            {"codigo": "INV-01", "status": "Online"},
            {"codigo": "INV-02", "status": "Offline"},
        ],
        "indicadores_desempenho": [],
    }
    arquivo = tmp_path / "dashboard.json"
    arquivo.write_text(json.dumps(dados), encoding="utf-8")
    monkeypatch.setenv("BVAPP_DASHBOARD_DATA_FILE", str(arquivo))

    resposta = Client().get("/dashboard/")

    assert resposta.status_code == 200
    assert b'<tr data-inversor="INV-02">' in resposta.content
    assert b'class="status-badge status--offline"' in resposta.content
    assert b'>Offline</span>' in resposta.content
