"""Conversão de documentos: Word/PDF/imagens."""

import os
import subprocess
import shutil


def docx_to_pdf(caminho_docx: str, pasta_saida: str = None) -> str:
    """Converte um arquivo .docx (ou .doc/.pptx/.xlsx) em PDF.

    Usa o **LibreOffice** (`soffice`) se estiver disponível no PATH.
    Se não estiver, tenta usar o **Microsoft Word** instalado (via
    `docx2pdf`, disponível apenas no Windows/Mac com Word instalado).

    Retorna o caminho do PDF gerado.

    Exemplo:
        >>> docx_to_pdf("relatorio.docx")
        'relatorio.pdf'
    """
    if not os.path.isfile(caminho_docx):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_docx}")

    pasta_saida = pasta_saida or os.path.dirname(os.path.abspath(caminho_docx)) or "."
    os.makedirs(pasta_saida, exist_ok=True)

    nome_base = os.path.splitext(os.path.basename(caminho_docx))[0]
    caminho_pdf = os.path.join(pasta_saida, f"{nome_base}.pdf")

    if shutil.which("soffice") is not None:
        return _converter_com_libreoffice(caminho_docx, pasta_saida, caminho_pdf)

    return _converter_com_word(caminho_docx, caminho_pdf)


def _converter_com_libreoffice(caminho_docx: str, pasta_saida: str, caminho_pdf: str) -> str:
    resultado = subprocess.run(
        ["soffice", "--headless", "--convert-to", "pdf", "--outdir", pasta_saida, caminho_docx],
        capture_output=True,
        text=True,
        timeout=120,
    )

    if resultado.returncode != 0:
        raise RuntimeError(f"Falha ao converter documento: {resultado.stderr}")

    if not os.path.isfile(caminho_pdf):
        raise RuntimeError("Conversão concluída, mas o PDF de saída não foi encontrado.")

    return caminho_pdf


def _converter_com_word(caminho_docx: str, caminho_pdf: str) -> str:
    try:
        from docx2pdf import convert
    except ImportError as exc:
        raise RuntimeError(
            "Nem o LibreOffice ('soffice') nem a dependência 'docx2pdf' foram encontrados. "
            "Instale o LibreOffice (recomendado, multiplataforma) OU, se você tem o "
            "Microsoft Word instalado (Windows/Mac), rode: pip install docx2pdf"
        ) from exc

    try:
        convert(caminho_docx, caminho_pdf)
    except Exception as exc:
        raise RuntimeError(
            f"Falha ao converter usando o Microsoft Word: {exc}. "
            "Confirme que o Word está instalado e que nenhum diálogo do Word "
            "está aberto esperando confirmação."
        ) from exc

    if not os.path.isfile(caminho_pdf):
        raise RuntimeError("Conversão concluída, mas o PDF de saída não foi encontrado.")

    return caminho_pdf


def pdf_to_images(caminho_pdf: str, pasta_saida: str = None, formato: str = "jpeg", dpi: int = 150) -> list:
    """Converte cada página de um PDF em uma imagem (JPEG/PNG).

    Retorna a lista de caminhos das imagens geradas, uma por página.

    Exemplo:
        >>> pdf_to_images("relatorio.pdf")
        ['relatorio_pagina_1.jpeg', 'relatorio_pagina_2.jpeg']
    """
    if not os.path.isfile(caminho_pdf):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_pdf}")

    formato = formato.lower()
    if formato not in ("jpeg", "jpg", "png"):
        raise ValueError("formato deve ser 'jpeg', 'jpg' ou 'png'")
    formato = "jpeg" if formato == "jpg" else formato

    try:
        from pdf2image import convert_from_path
    except ImportError as exc:
        raise RuntimeError(
            "Dependência 'pdf2image' não instalada. Rode: pip install pdf2image"
        ) from exc

    pasta_saida = pasta_saida or os.path.dirname(os.path.abspath(caminho_pdf)) or "."
    os.makedirs(pasta_saida, exist_ok=True)

    paginas = convert_from_path(caminho_pdf, dpi=dpi)
    nome_base = os.path.splitext(os.path.basename(caminho_pdf))[0]

    caminhos_gerados = []
    for i, pagina in enumerate(paginas, start=1):
        extensao = "jpg" if formato == "jpeg" else "png"
        caminho_saida = os.path.join(pasta_saida, f"{nome_base}_pagina_{i}.{extensao}")
        pagina.save(caminho_saida, formato.upper())
        caminhos_gerados.append(caminho_saida)

    return caminhos_gerados
