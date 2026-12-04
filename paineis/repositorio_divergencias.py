"""Leitura dos resultados já preparados para o relatório de divergências."""

import os
from pathlib import Path

from paineis.armazenamento_json import ler_arquivo_json


ARQUIVO_PADRAO = Path(__file__).parent / "data" / "relatorio_divergencias.json"


def carregar_relatorio_divergencias(caminho=None):
    """Retorna as linhas fornecidas pela fonte JSON, sem recalcular os valores."""
    origem = (
        caminho
        or os.environ.get("BVAPP_DIVERGENCIAS_DATA_FILE")
        or ARQUIVO_PADRAO
    )
    registros = ler_arquivo_json(origem)
    if not isinstance(registros, list):
        raise ValueError("O arquivo de divergências deve conter uma lista.")
    return registros
