"""
conversor-de-arquivos
=====================

Biblioteca Python para conversão de arquivos do dia a dia:
Word/PDF, PDF/imagens e dados tabulares/texto (CSV, JSON, XLSX, Markdown).

Desenvolvida como exercício da Aula 9 (Estruturas de Repositórios,
Branches, Tags e Submódulos), para ser consumida por outros projetos
via `git submodule add`.
"""

from .documentos import docx_to_pdf, pdf_to_images, pdf_to_docx, image_to_pdf
from .tabulares import csv_to_json, csv_to_xlsx, markdown_to_html

__version__ = "1.2.0"

__all__ = [
    "docx_to_pdf",
    "pdf_to_images",
    "pdf_to_docx",
    "image_to_pdf",
    "csv_to_json",
    "csv_to_xlsx",
    "markdown_to_html",
]
