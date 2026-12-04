import os
from functools import wraps

from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

from paineis.repositorio import carregar_medicoes
from paineis.repositorio_dashboard import carregar_dashboard
from paineis.servicos import filtrar_medicoes, gerar_csv, gerar_excel


PERFIS_DASHBOARD = {
    "Gestor",
    "Operador de Usina",
    "Técnico de Manutenção",
}


def acesso_dashboard_requerido(view):
    """Exige sessão autenticada com um dos perfis previstos no CA05."""
    @wraps(view)
    @login_required
    def _verificar_perfil(request, *args, **kwargs):
        if not request.user.groups.filter(name__in=PERFIS_DASHBOARD).exists():
            raise PermissionDenied
        return view(request, *args, **kwargs)

    return _verificar_perfil


def pagina_inclusao_painel(request):
    return render(request, "paineis/inclusao.html")


def _resposta_exportacao(formato, medicoes):
    """Monta a resposta de download após gerar o arquivo por completo."""
    if formato == "excel":
        conteudo = gerar_excel(medicoes)
        resposta = HttpResponse(
            conteudo,
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
        resposta["Content-Disposition"] = 'attachment; filename="medicoes.xlsx"'
        return resposta

    conteudo = gerar_csv(medicoes)
    resposta = HttpResponse(conteudo, content_type="text/csv; charset=utf-8")
    resposta["Content-Disposition"] = 'attachment; filename="medicoes.csv"'
    return resposta


def consulta_medicoes(request):
    """Exibe medições filtradas e exporta a consulta corrente em CSV."""
    try:
        medicoes = carregar_medicoes()
    except (OSError, ValueError):
        medicoes = []

    parametros = request.POST if request.method == "POST" else request.GET
    filtros = {
        "data_inicial": parametros.get("data_inicial", ""),
        "data_final": parametros.get("data_final", ""),
        "usina": parametros.get("usina", ""),
        "inversor": parametros.get("inversor", ""),
    }
    filtradas = filtrar_medicoes(medicoes, filtros)
    contexto = {
        "filtros": filtros,
        "medicoes": filtradas,
        "usinas": sorted({medicao["usina"] for medicao in medicoes}),
        "inversores": sorted({medicao["inversor"] for medicao in medicoes}),
    }

    if request.method == "POST":
        formato = request.POST.get("formato", "csv")
        try:
            if os.environ.get("BVAPP_TEST_EXPORT_FAILURE_FORMAT") == formato:
                raise OSError("Falha de exportação simulada pelo ambiente de teste.")
            return _resposta_exportacao(formato, filtradas)
        except Exception:
            contexto["erro_exportacao"] = "Não foi possível exportar as medições."

    return render(request, "paineis/medicoes.html", contexto)


@acesso_dashboard_requerido
def visualizar_dashboard(request):
    dados_dashboard = carregar_dashboard()
    return render(
        request,
        "paineis/dashboard.html",
        {"dashboard": dados_dashboard},
    )


@acesso_dashboard_requerido
def obter_dados_dashboard(request):
    resposta = JsonResponse(carregar_dashboard())
    resposta["Cache-Control"] = "no-store"
    return resposta
