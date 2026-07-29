"""Conversão de dados tabulares e texto: CSV, JSON, XLSX, Markdown."""

import csv
import json
import os


def csv_to_json(caminho_csv: str, caminho_saida: str = None) -> str:
    """Converte um arquivo CSV em JSON (lista de objetos, uma linha = um objeto).

    Retorna o caminho do arquivo JSON gerado.
    """
    if not os.path.isfile(caminho_csv):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_csv}")

    with open(caminho_csv, newline="", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        linhas = list(leitor)

    caminho_saida = caminho_saida or os.path.splitext(caminho_csv)[0] + ".json"
    with open(caminho_saida, "w", encoding="utf-8") as f:
        json.dump(linhas, f, ensure_ascii=False, indent=2)

    return caminho_saida


def csv_to_xlsx(caminho_csv: str, caminho_saida: str = None) -> str:
    """Converte um arquivo CSV em uma planilha XLSX.

    Retorna o caminho do arquivo XLSX gerado.
    """
    if not os.path.isfile(caminho_csv):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_csv}")

    try:
        from openpyxl import Workbook
    except ImportError as exc:
        raise RuntimeError(
            "Dependência 'openpyxl' não instalada. Rode: pip install openpyxl"
        ) from exc

    wb = Workbook()
    ws = wb.active

    with open(caminho_csv, newline="", encoding="utf-8") as f:
        leitor = csv.reader(f)
        for linha in leitor:
            ws.append(linha)

    caminho_saida = caminho_saida or os.path.splitext(caminho_csv)[0] + ".xlsx"
    wb.save(caminho_saida)

    return caminho_saida


def markdown_to_html(caminho_md: str, caminho_saida: str = None) -> str:
    """Converte um arquivo Markdown em HTML.

    Retorna o caminho do arquivo HTML gerado.
    """
    if not os.path.isfile(caminho_md):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_md}")

    try:
        import markdown as md_lib
    except ImportError as exc:
        raise RuntimeError(
            "Dependência 'markdown' não instalada. Rode: pip install markdown"
        ) from exc

    with open(caminho_md, encoding="utf-8") as f:
        texto_md = f.read()

    html = md_lib.markdown(texto_md, extensions=["tables", "fenced_code"])
    html_completo = (
        "<!DOCTYPE html>\n<html lang=\"pt-BR\">\n<head>\n"
        "<meta charset=\"UTF-8\">\n<title>Documento convertido</title>\n</head>\n"
        f"<body>\n{html}\n</body>\n</html>\n"
    )

    caminho_saida = caminho_saida or os.path.splitext(caminho_md)[0] + ".html"
    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write(html_completo)

    return caminho_saida
