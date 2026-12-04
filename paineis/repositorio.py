"""Leitura das medições armazenadas em JSON."""

import json
import os
from pathlib import Path


ARQUIVO_PADRAO = Path(__file__).parent / "data" / "medicoes.json"


def carregar_medicoes(caminho=None):
    """Carrega medições do caminho informado, ambiente ou arquivo padrão."""
    origem = caminho or os.environ.get("BVAPP_DATA_FILE") or ARQUIVO_PADRAO
    with Path(origem).open(encoding="utf-8") as arquivo:
        medicoes = json.load(arquivo)
    if not isinstance(medicoes, list):
        raise ValueError("O arquivo JSON de medições deve conter uma lista.")
    return medicoes
