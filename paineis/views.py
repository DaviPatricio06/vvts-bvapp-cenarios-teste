import csv
import io
import json
import os
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from django.http import HttpResponse
from django.shortcuts import render


def _arquivo_excel(medicoes):
    """Gera uma planilha XLSX simples usando apenas a biblioteca padrão."""
    namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    package_namespace = "http://schemas.openxmlformats.org/package/2006/relationships"
    office_namespace = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    ET.register_namespace("", namespace)

    def elemento(nome, atributos=None, texto=None):
        resultado = ET.Element(f"{{{namespace}}}{nome}", atributos or {})
        resultado.text = texto
        return resultado

    raiz = elemento("worksheet")
    dados = ET.SubElement(raiz, f"{{{namespace}}}sheetData")
    colunas = ["timestamp", "inversor", "usina", "valor"]
    for numero_linha, valores in enumerate(
        [colunas] + [[medicao[coluna] for coluna in colunas] for medicao in medicoes],
        start=1,
    ):
        linha = ET.SubElement(dados, f"{{{namespace}}}row", {"r": str(numero_linha)})
        for numero_coluna, valor in enumerate(valores):
            letra_coluna = chr(ord("A") + numero_coluna)
            celula = ET.SubElement(
                linha,
                f"{{{namespace}}}c",
                {"r": f"{letra_coluna}{numero_linha}", "t": "inlineStr"},
            )
            texto = ET.SubElement(celula, f"{{{namespace}}}is")
            ET.SubElement(texto, f"{{{namespace}}}t").text = str(valor)

    workbook = ET.Element(f"{{{namespace}}}workbook")
    folhas = ET.SubElement(workbook, f"{{{namespace}}}sheets")
    ET.SubElement(
        folhas,
        f"{{{namespace}}}sheet",
        {"name": "Medições", "sheetId": "1", f"{{{office_namespace}}}id": "rId1"},
    )
    workbook_rels = ET.Element(f"{{{package_namespace}}}Relationships")
    ET.SubElement(
        workbook_rels,
        f"{{{package_namespace}}}Relationship",
        {
            "Id": "rId1",
            "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet",
            "Target": "worksheets/sheet1.xml",
        },
    )
    root_rels = ET.Element(f"{{{package_namespace}}}Relationships")
    ET.SubElement(
        root_rels,
        f"{{{package_namespace}}}Relationship",
        {
            "Id": "rId1",
            "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument",
            "Target": "xl/workbook.xml",
        },
    )
    content_types = ET.Element(
        "{http://schemas.openxmlformats.org/package/2006/content-types}Types"
    )
    ET.SubElement(
        content_types,
        "{http://schemas.openxmlformats.org/package/2006/content-types}Default",
        {"Extension": "rels", "ContentType": "application/vnd.openxmlformats-package.relationships+xml"},
    )
    ET.SubElement(
        content_types,
        "{http://schemas.openxmlformats.org/package/2006/content-types}Default",
        {"Extension": "xml", "ContentType": "application/xml"},
    )
    ET.SubElement(
        content_types,
        "{http://schemas.openxmlformats.org/package/2006/content-types}Override",
        {"PartName": "/xl/workbook.xml", "ContentType": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"},
    )
    ET.SubElement(
        content_types,
        "{http://schemas.openxmlformats.org/package/2006/content-types}Override",
        {"PartName": "/xl/worksheets/sheet1.xml", "ContentType": "application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"},
    )

    conteudo = io.BytesIO()
    with zipfile.ZipFile(conteudo, "w", zipfile.ZIP_DEFLATED) as arquivo:
        arquivo.writestr("[Content_Types].xml", ET.tostring(content_types, encoding="utf-8", xml_declaration=True))
        arquivo.writestr("_rels/.rels", ET.tostring(root_rels, encoding="utf-8", xml_declaration=True))
        arquivo.writestr("xl/workbook.xml", ET.tostring(workbook, encoding="utf-8", xml_declaration=True))
        arquivo.writestr("xl/_rels/workbook.xml.rels", ET.tostring(workbook_rels, encoding="utf-8", xml_declaration=True))
        arquivo.writestr("xl/worksheets/sheet1.xml", ET.tostring(raiz, encoding="utf-8", xml_declaration=True))
    return conteudo.getvalue()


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
    filtradas = [
        medicao
        for medicao in medicoes
        if (not filtros["data_inicial"] or medicao["timestamp"][:10] >= filtros["data_inicial"])
        and (not filtros["data_final"] or medicao["timestamp"][:10] <= filtros["data_final"])
        and (not filtros["usina"] or medicao["usina"] == filtros["usina"])
        and (not filtros["inversor"] or medicao["inversor"] == filtros["inversor"])
    ]

    if request.method == "POST":
        formato = request.POST.get("formato", "csv")
        if formato == "excel":
            resposta = HttpResponse(
                _arquivo_excel(filtradas),
                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
            resposta["Content-Disposition"] = 'attachment; filename="medicoes.xlsx"'
            return resposta

        resposta = HttpResponse(content_type="text/csv; charset=utf-8")
        resposta["Content-Disposition"] = 'attachment; filename="medicoes.csv"'
        resposta.write("\ufeff")
        escritor = csv.DictWriter(resposta, fieldnames=["timestamp", "inversor", "usina", "valor"])
        escritor.writeheader()
        escritor.writerows(filtradas)
        return resposta

    usinas = sorted({medicao["usina"] for medicao in medicoes})
    inversores = sorted({medicao["inversor"] for medicao in medicoes})
    return render(
        request,
        "paineis/medicoes.html",
        {"filtros": filtros, "medicoes": filtradas, "usinas": usinas, "inversores": inversores},
    )
