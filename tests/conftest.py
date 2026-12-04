import pytest
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group


@pytest.fixture
def usuario_dashboard(db):
    """Usuário autenticado com perfil de acesso válido para testes de dashboard."""
    usuario = get_user_model().objects.create_user(
        username="gestor-teste",
        password="senha-teste",
    )
    usuario.groups.add(Group.objects.create(name="Gestor"))
    return usuario


@pytest.fixture
def usuario_relatorio(db):
    """Conta Gestor para os casos unitários de consulta do relatório."""
    usuario = get_user_model().objects.create_user(
        username="gestor-relatorio-teste",
        password="senha-teste",
    )
    usuario.groups.add(Group.objects.create(name="Gestor"))
    return usuario
