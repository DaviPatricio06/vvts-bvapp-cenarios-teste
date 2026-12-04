import pytest
from django.test import Client

from paineis import views


@pytest.mark.parametrize(
    ("formato", "funcao_exportacao"),
    (("csv", "gerar_csv"), ("excel", "gerar_excel")),
)
def test_falha_no_exportador_mostra_erro_sem_anexar_arquivo(
    monkeypatch, formato, funcao_exportacao
):
    def falhar(_medicoes):
        raise OSError("Falha de geração simulada")

    monkeypatch.setattr(views, funcao_exportacao, falhar)
    resposta = Client().post("/medicoes/", {"formato": formato})

    assert resposta.status_code == 200
    assert b'role="alert"' in resposta.content
    assert "Não foi possível exportar as medições".encode() in resposta.content
    assert "Content-Disposition" not in resposta
