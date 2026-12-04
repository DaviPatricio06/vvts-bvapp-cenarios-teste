import json
import os
from pathlib import Path

from django.http import HttpResponse
from django.shortcuts import render
from paineis.servicos import filtrar_medicoes, gerar_csv, gerar_excel


def pagina_inclusao_painel(request):
    return render(request, "paineis/inclusao.html")


def consulta_medicoes(request):
    """Exibe medições filtradas e exporta a consulta corrente em CSV."""
    caminho_dados = os.environ.get("BVAPP_DATA_FILE")
    medicoes = []
    if caminho_dados:
        try:
            medicoes = json.loads(Path(caminho_dados).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            medicoes = []

    parametros = request.POST if request.method == "POST" else request.GET
    filtros = {
        "data_inicial": parametros.get("data_inicial", ""),
        "data_final": parametros.get("data_final", ""),
        "usina": parametros.get("usina", ""),
        "inversor": parametros.get("inversor", ""),
    }
    filtradas = filtrar_medicoes(medicoes, filtros)

    if request.method == "POST":
        formato = request.POST.get("formato", "csv")
        if formato == "excel":
            resposta = HttpResponse(
                gerar_excel(filtradas),
                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
            resposta["Content-Disposition"] = 'attachment; filename="medicoes.xlsx"'
            return resposta

        resposta = HttpResponse(gerar_csv(filtradas), content_type="text/csv; charset=utf-8")
        resposta["Content-Disposition"] = 'attachment; filename="medicoes.csv"'
        return resposta

    usinas = sorted({medicao["usina"] for medicao in medicoes})
    inversores = sorted({medicao["inversor"] for medicao in medicoes})
    return render(
        request,
        "paineis/medicoes.html",
        {"filtros": filtros, "medicoes": filtradas, "usinas": usinas, "inversores": inversores},
    )
