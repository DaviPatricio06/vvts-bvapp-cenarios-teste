import json

from django.test import Client


def test_endpoint_dashboard_serve_os_dados_mais_recentes_sem_cache(
    tmp_path, monkeypatch, usuario_dashboard
):
    arquivo = tmp_path / "dashboard.json"
    dados = {
        "usina": "Solar Alfa",
        "geracao_atual": {"valor": "184.5", "unidade": "kWh"},
        "inversores": [],
        "indicadores_desempenho": [],
    }
    arquivo.write_text(json.dumps(dados), encoding="utf-8")
    monkeypatch.setenv("BVAPP_DASHBOARD_DATA_FILE", str(arquivo))
    cliente = Client()
    cliente.force_login(usuario_dashboard)

    resposta_inicial = cliente.get("/dashboard/dados/")
    assert resposta_inicial.status_code == 200
    assert resposta_inicial.json()["geracao_atual"]["valor"] == "184.5"
    assert resposta_inicial["Cache-Control"] == "no-store"

    dados["geracao_atual"]["valor"] = "205.7"
    arquivo.write_text(json.dumps(dados), encoding="utf-8")
    resposta_atualizada = cliente.get("/dashboard/dados/")

    assert resposta_atualizada.json()["geracao_atual"]["valor"] == "205.7"
