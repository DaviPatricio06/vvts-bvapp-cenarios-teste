"""Leitura, em JSON, dos dados usados no dashboard."""

import os
from pathlib import Path

from paineis.armazenamento_json import ler_arquivo_json


ARQUIVO_PADRAO = Path(__file__).parent / "data" / "dashboard.json"


def carregar_dashboard(caminho=None):
    """Carrega os dados do dashboard do caminho informado ou do padrão."""
    origem = caminho or os.environ.get("BVAPP_DASHBOARD_DATA_FILE") or ARQUIVO_PADRAO
    dados = ler_arquivo_json(origem)
    if not isinstance(dados, dict):
        raise ValueError("O arquivo JSON do dashboard deve conter um objeto.")
    return dados
