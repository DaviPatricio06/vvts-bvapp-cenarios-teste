"""Filtros de consulta do relatório de divergências."""

from paineis.servicos import gerar_csv, gerar_excel


CAMPOS_EXPORTACAO_RELATORIO = (
    "mes_ano",
    "usina",
    "energia_medida",
    "energia_faturada",
    "diferenca_absoluta",
    "diferenca_percentual",
    "status",
)
CABECALHOS_EXPORTACAO_RELATORIO = (
    "Mês/Ano",
    "Usina",
    "Energia medida",
    "Energia faturada",
    "Diferença absoluta",
    "Diferença percentual",
    "Status",
)


def filtrar_relatorio_divergencias(registros, usina="", mes_ano=""):
    """Filtra pelo nome da usina e pelo texto de mês/ano fornecido."""
    return [
        registro
        for registro in registros
        if (not usina or registro["usina"] == usina)
        and (not mes_ano or registro["mes_ano"] == mes_ano)
    ]


def opcoes_filtro_relatorio(registros, campo):
    """Retorna valores distintos na ordem em que aparecem na fonte."""
    return list(dict.fromkeys(registro[campo] for registro in registros))


def gerar_csv_relatorio(registros):
    """Gera CSV com os sete campos definidos para as linhas do relatório."""
    return gerar_csv(
        registros,
        CAMPOS_EXPORTACAO_RELATORIO,
        CABECALHOS_EXPORTACAO_RELATORIO,
    )


def gerar_excel_relatorio(registros):
    """Gera planilha XLSX com os sete campos do relatório."""
    return gerar_excel(
        registros,
        CAMPOS_EXPORTACAO_RELATORIO,
        CABECALHOS_EXPORTACAO_RELATORIO,
        nome_folha="Divergências",
    )


def preparar_exportacao_relatorio(registros, formato):
    """Escolhe bytes, MIME type e nome do arquivo para o formato solicitado."""
    if formato == "excel":
        return (
            gerar_excel_relatorio(registros),
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            "relatorio-divergencias.xlsx",
        )
    return (
        gerar_csv_relatorio(registros),
        "text/csv; charset=utf-8",
        "relatorio-divergencias.csv",
    )
