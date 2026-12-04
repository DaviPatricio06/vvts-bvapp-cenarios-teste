"""Regras de acesso às páginas e aos dados do dashboard."""
from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


PERFIS_DASHBOARD = frozenset(
    {
        "Gestor",
        "Operador de Usina",
        "Técnico de Manutenção",
    }
)
PERFIS_RELATORIO = frozenset({"Gestor", "Tesoureiro"})


def acesso_por_perfil_requerido(perfis):
    """Cria um controle de acesso para uma coleção de nomes de grupos."""
    def decorar(view):
        @wraps(view)
        @login_required
        def _verificar_perfil(request, *args, **kwargs):
            if not request.user.groups.filter(name__in=perfis).exists():
                raise PermissionDenied
            return view(request, *args, **kwargs)

        return _verificar_perfil

    return decorar


acesso_dashboard_requerido = acesso_por_perfil_requerido(PERFIS_DASHBOARD)
acesso_relatorio_requerido = acesso_por_perfil_requerido(PERFIS_RELATORIO)
