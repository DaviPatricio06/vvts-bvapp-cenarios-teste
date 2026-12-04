"""Filtros de consulta do relatório de divergências."""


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
