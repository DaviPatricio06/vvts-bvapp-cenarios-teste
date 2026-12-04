"""Leitura das medições armazenadas em JSON."""

import os
from pathlib import Path

from paineis.armazenamento_json import ler_arquivo_json


ARQUIVO_PADRAO = Path(__file__).parent / "data" / "medicoes.json"


def carregar_medicoes(caminho=None):
    """Carrega medições do caminho informado, ambiente ou arquivo padrão."""
    origem = caminho or os.environ.get("BVAPP_DATA_FILE") or ARQUIVO_PADRAO
    medicoes = ler_arquivo_json(origem)
    if not isinstance(medicoes, list):
        raise ValueError("O arquivo JSON de medições deve conter uma lista.")
    return medicoes
