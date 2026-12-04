import json

from django.test import Client


def _carregar_dashboard_com_statuses(tmp_path, monkeypatch, statuses, usuario_dashboard):
    dados = {
        "usina": "Solar Alfa",
        "geracao_atual": {"valor": "184.5", "unidade": "kWh"},
        "inversores": statuses,
        "indicadores_desempenho": [],
    }
    arquivo = tmp_path / "dashboard.json"
    arquivo.write_text(json.dumps(dados), encoding="utf-8")
    monkeypatch.setenv("BVAPP_DASHBOARD_DATA_FILE", str(arquivo))
    cliente = Client()
    cliente.force_login(usuario_dashboard)
    return cliente.get("/dashboard/")


def test_dashboard_destaca_status_offline_no_inversor_correto(
    tmp_path, monkeypatch, usuario_dashboard
):
    resposta = _carregar_dashboard_com_statuses(
        tmp_path,
        monkeypatch,
        [
            {"codigo": "INV-01", "status": "Online"},
            {"codigo": "INV-02", "status": "Offline"},
        ],
        usuario_dashboard,
    )

    assert resposta.status_code == 200
    assert b'<tr data-inversor="INV-02">' in resposta.content
    assert b'class="status-badge status--offline"' in resposta.content
    assert b'>Offline</span>' in resposta.content
    assert b'class="status-badge status--normal"' in resposta.content


def test_dashboard_nao_marca_inversores_online_como_offline(
    tmp_path, monkeypatch, usuario_dashboard
):
    resposta = _carregar_dashboard_com_statuses(
        tmp_path,
        monkeypatch,
        [
            {"codigo": "INV-01", "status": "Online"},
            {"codigo": "INV-02", "status": "Online"},
        ],
        usuario_dashboard,
    )

    assert b'class="status-badge status--offline"' not in resposta.content
    assert resposta.content.count(b'status-badge status--normal') == 2
