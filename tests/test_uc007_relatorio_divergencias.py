import json

from django.test import Client

from paineis.repositorio_divergencias import carregar_relatorio_divergencias


REGISTRO_EXEMPLO = {
    "mes_ano": "03/2026",
    "usina": "Solar Alfa",
    "energia_medida": "1.000 kWh",
    "energia_faturada": "950 kWh",
    "diferenca_absoluta": "50 kWh",
    "diferenca_percentual": "5,26%",
    "status": "Fora da tolerância",
}


def _configurar_relatorio_temporario(tmp_path, monkeypatch):
    registros = [REGISTRO_EXEMPLO]
    arquivo = tmp_path / "divergencias.json"
    arquivo.write_text(json.dumps(registros), encoding="utf-8")
    monkeypatch.setenv("BVAPP_DIVERGENCIAS_DATA_FILE", str(arquivo))
    return registros


def test_repositorio_carrega_linhas_do_relatorio_json(tmp_path, monkeypatch):
    registros = _configurar_relatorio_temporario(tmp_path, monkeypatch)

    assert carregar_relatorio_divergencias() == registros


def test_pagina_exibe_os_sete_campos_do_relatorio(
    tmp_path, monkeypatch, usuario_relatorio
):
    registros = _configurar_relatorio_temporario(tmp_path, monkeypatch)

    cliente = Client()
    cliente.force_login(usuario_relatorio)
    resposta = cliente.get("/relatorio-divergencias/")

    assert resposta.status_code == 200
    for valor in registros[0].values():
        assert valor.encode() in resposta.content
