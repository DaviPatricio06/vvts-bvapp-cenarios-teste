"""Regras de consulta e geração dos arquivos do UC001."""

import csv
import io
import zipfile
from xml.etree import ElementTree as ET


CAMPOS_EXPORTACAO = ("timestamp", "inversor", "usina", "valor")


def filtrar_medicoes(medicoes, filtros):
    """Retorna as medições que correspondem aos filtros informados."""
    data_inicial = filtros.get("data_inicial", "")
    data_final = filtros.get("data_final", "")
    usina = filtros.get("usina", "")
    inversor = filtros.get("inversor", "")

    return [
        medicao
        for medicao in medicoes
        if (not data_inicial or medicao["timestamp"][:10] >= data_inicial)
        and (not data_final or medicao["timestamp"][:10] <= data_final)
        and (not usina or medicao["usina"] == usina)
        and (not inversor or medicao["inversor"] == inversor)
    ]


def gerar_csv(medicoes, campos=CAMPOS_EXPORTACAO, cabecalhos=None):
    """Gera CSV UTF-8 com BOM para os campos solicitados."""
    conteudo = io.StringIO(newline="")
    escritor = csv.writer(conteudo)
    escritor.writerow(cabecalhos or campos)
    escritor.writerows([[registro[campo] for campo in campos] for registro in medicoes])
    return ("\ufeff" + conteudo.getvalue()).encode("utf-8")


def gerar_excel(
    medicoes,
    campos=CAMPOS_EXPORTACAO,
    cabecalhos=None,
    nome_folha="Medições",
):
    """Gera uma planilha XLSX com os campos solicitados."""
    namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    package_namespace = "http://schemas.openxmlformats.org/package/2006/relationships"
    office_namespace = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    ET.register_namespace("", namespace)

    planilha = ET.Element(f"{{{namespace}}}worksheet")
    dados = ET.SubElement(planilha, f"{{{namespace}}}sheetData")
    linhas = [cabecalhos or campos]
    linhas.extend(
        [medicao[campo] for campo in campos]
        for medicao in medicoes
    )
    for numero_linha, valores in enumerate(linhas, start=1):
        linha = ET.SubElement(dados, f"{{{namespace}}}row", {"r": str(numero_linha)})
        for numero_coluna, valor in enumerate(valores):
            coluna = chr(ord("A") + numero_coluna)
            celula = ET.SubElement(
                linha,
                f"{{{namespace}}}c",
                {"r": f"{coluna}{numero_linha}", "t": "inlineStr"},
            )
            texto = ET.SubElement(celula, f"{{{namespace}}}is")
            ET.SubElement(texto, f"{{{namespace}}}t").text = str(valor)

    workbook = ET.Element(f"{{{namespace}}}workbook")
    folhas = ET.SubElement(workbook, f"{{{namespace}}}sheets")
    ET.SubElement(
        folhas,
        f"{{{namespace}}}sheet",
        {"name": nome_folha, "sheetId": "1", f"{{{office_namespace}}}id": "rId1"},
    )

    relacionamentos = ET.Element(f"{{{package_namespace}}}Relationships")
    ET.SubElement(
        relacionamentos,
        f"{{{package_namespace}}}Relationship",
        {
            "Id": "rId1",
            "Type": f"{office_namespace}/worksheet",
            "Target": "worksheets/sheet1.xml",
        },
    )
    relacionamentos_pacote = ET.Element(f"{{{package_namespace}}}Relationships")
    ET.SubElement(
        relacionamentos_pacote,
        f"{{{package_namespace}}}Relationship",
        {
            "Id": "rId1",
            "Type": f"{office_namespace}/officeDocument",
            "Target": "xl/workbook.xml",
        },
    )
    tipos_conteudo = ET.Element(
        "{http://schemas.openxmlformats.org/package/2006/content-types}Types"
    )
    ns_tipos = "{http://schemas.openxmlformats.org/package/2006/content-types}"
    ET.SubElement(
        tipos_conteudo,
        f"{ns_tipos}Default",
        {
            "Extension": "rels",
            "ContentType": "application/vnd.openxmlformats-package.relationships+xml",
        },
    )
    ET.SubElement(
        tipos_conteudo,
        f"{ns_tipos}Default",
        {"Extension": "xml", "ContentType": "application/xml"},
    )
    ET.SubElement(
        tipos_conteudo,
        f"{ns_tipos}Override",
        {
            "PartName": "/xl/workbook.xml",
            "ContentType": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml",
        },
    )
    ET.SubElement(
        tipos_conteudo,
        f"{ns_tipos}Override",
        {
            "PartName": "/xl/worksheets/sheet1.xml",
            "ContentType": "application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml",
        },
    )

    conteudo = io.BytesIO()
    with zipfile.ZipFile(conteudo, "w", zipfile.ZIP_DEFLATED) as arquivo:
        partes = {
            "[Content_Types].xml": tipos_conteudo,
            "_rels/.rels": relacionamentos_pacote,
            "xl/workbook.xml": workbook,
            "xl/_rels/workbook.xml.rels": relacionamentos,
            "xl/worksheets/sheet1.xml": planilha,
        }
        for caminho, elemento in partes.items():
            arquivo.writestr(
                caminho,
                ET.tostring(elemento, encoding="utf-8", xml_declaration=True),
            )
    return conteudo.getvalue()
