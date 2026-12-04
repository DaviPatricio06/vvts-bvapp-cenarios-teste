"""Rotinas compartilhadas para ler arquivos JSON do módulo."""

import json
from pathlib import Path


def ler_arquivo_json(caminho):
    with Path(caminho).open(encoding="utf-8") as arquivo:
        return json.load(arquivo)
