import pytest
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import Client


@pytest.mark.django_db
@pytest.mark.parametrize(
    "perfil",
    ["Gestor", "Operador de Usina", "Técnico de Manutenção"],
)
def test_perfis_previstos_podem_acessar_dashboard(perfil):
    usuario = get_user_model().objects.create_user(
        username="usuario-teste",
        password="senha-teste",
    )
    usuario.groups.add(Group.objects.create(name=perfil))

    cliente = Client()
    assert cliente.login(username="usuario-teste", password="senha-teste")

    resposta = cliente.get("/dashboard/")

    assert resposta.status_code == 200
    assert b"Dashboard da usina" in resposta.content
    assert cliente.get("/dashboard/dados/").status_code == 200
