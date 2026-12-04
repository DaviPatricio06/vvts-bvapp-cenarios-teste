import os

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

from paineis.repositorio import carregar_medicoes
from paineis.repositorio_dashboard import carregar_dashboard
from paineis.servicos import filtrar_medicoes, gerar_csv, gerar_excel
from paineis.permissoes import acesso_dashboard_requerido
from paineis.repositorio_divergencias import carregar_relatorio_divergencias
from paineis.servicos_relatorio import (
    filtrar_relatorio_divergencias,
    gerar_csv_relatorio,
    gerar_excel_relatorio,
    opcoes_filtro_relatorio,
)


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


def visualizar_relatorio_divergencias(request):
    todos_registros = carregar_relatorio_divergencias()
    parametros = request.POST if request.method == "POST" else request.GET
    filtros = {
        "usina": parametros.get("usina", ""),
        "mes_ano": parametros.get("mes_ano", ""),
    }
    registros = filtrar_relatorio_divergencias(todos_registros, **filtros)

    if request.method == "POST":
        formato = request.POST.get("formato", "csv")
        if formato == "excel":
            resposta = HttpResponse(
                gerar_excel_relatorio(registros),
                content_type=(
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                ),
            )
            resposta["Content-Disposition"] = (
                'attachment; filename="relatorio-divergencias.xlsx"'
            )
            return resposta

        resposta = HttpResponse(
            gerar_csv_relatorio(registros),
            content_type="text/csv; charset=utf-8",
        )
        resposta["Content-Disposition"] = (
            'attachment; filename="relatorio-divergencias.csv"'
        )
        return resposta

    return render(
        request,
        "paineis/relatorio_divergencias.html",
        {
            "registros": registros,
            "filtros": filtros,
            "usinas": opcoes_filtro_relatorio(todos_registros, "usina"),
            "periodos": opcoes_filtro_relatorio(todos_registros, "mes_ano"),
        },
    )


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
