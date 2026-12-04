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


def acesso_dashboard_requerido(view):
    """Exige sessão autenticada com um dos perfis previstos no CA05."""

    @wraps(view)
    @login_required
    def _verificar_perfil(request, *args, **kwargs):
        if not request.user.groups.filter(name__in=PERFIS_DASHBOARD).exists():
            raise PermissionDenied
        return view(request, *args, **kwargs)

    return _verificar_perfil
