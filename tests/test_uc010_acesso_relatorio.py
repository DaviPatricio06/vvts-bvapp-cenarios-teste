import pytest
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import Client


@pytest.mark.django_db
@pytest.mark.parametrize("perfil", ["Gestor", "Tesoureiro"])
def test_perfis_autorizados_acessam_relatorio(perfil):
    usuario = get_user_model().objects.create_user(
        username=f"usuario-{perfil}",
        password="senha-teste",
    )
    usuario.groups.add(Group.objects.create(name=perfil))
    cliente = Client()
    cliente.force_login(usuario)

    resposta = cliente.get("/relatorio-divergencias/")

    assert resposta.status_code == 200


@pytest.mark.django_db
def test_operador_nao_acessa_relatorio_nem_exportacao():
    usuario = get_user_model().objects.create_user(
        username="operador-relatorio",
        password="senha-teste",
    )
    usuario.groups.add(Group.objects.create(name="Operador de Usina"))
    cliente = Client()
    cliente.force_login(usuario)

    assert cliente.get("/relatorio-divergencias/").status_code == 403
    assert cliente.post(
        "/relatorio-divergencias/",
        {"formato": "csv"},
    ).status_code == 403
