# conversor-de-arquivos

Biblioteca Python para as conversões de arquivo mais comuns no dia a
dia: Word ↔ PDF ↔ imagens, e dados tabulares/texto (CSV, JSON, XLSX,
Markdown). Desenvolvida como exercício da **Aula 9 — Estruturas de
Repositórios, Branches, Tags e Submódulos**, para ser consumida por
outros projetos via `git submodule add`.

- Repositório: https://github.com/LucasMadureiro/conversor-de-arquivos
- App de exemplo que consome esta lib: https://github.com/LucasMadureiro/conversor-app

## Funcionalidades

| Função | Descrição |
|---|---|
| `docx_to_pdf(caminho, pasta_saida=None)` | Word (.docx/.pptx/.xlsx) → PDF |
| `pdf_to_images(caminho, pasta_saida=None, formato="jpeg", dpi=150)` | PDF → uma imagem JPEG/PNG por página |
| `pdf_to_docx(caminho, caminho_saida=None)` | PDF → Word (.docx) editável |
| `image_to_pdf(caminhos, caminho_saida=None)` | Uma ou várias imagens → um único PDF |
| `csv_to_json(caminho, caminho_saida=None)` | CSV → JSON |
| `csv_to_xlsx(caminho, caminho_saida=None)` | CSV → planilha XLSX |
| `markdown_to_html(caminho, caminho_saida=None)` | Markdown → HTML |

## Instalação

### Opção 1 — `pip` direto
```bash
git clone https://github.com/LucasMadureiro/conversor-de-arquivos.git
cd conversor-de-arquivos
pip install -e .
```

### Opção 2 — Como submódulo Git (recomendado para este exercício)
```bash
git submodule add https://github.com/LucasMadureiro/conversor-de-arquivos.git lib/conversor-de-arquivos
git submodule update --init --recursive
```
```python
import sys
sys.path.append("lib/conversor-de-arquivos")
from conversor import docx_to_pdf, pdf_to_images, csv_to_json
```

## Uso rápido

```python
from conversor import docx_to_pdf, pdf_to_images, pdf_to_docx, image_to_pdf, csv_to_json, csv_to_xlsx, markdown_to_html

docx_to_pdf("relatorio.docx")                       # -> relatorio.pdf
pdf_to_images("relatorio.pdf", formato="jpeg")       # -> ['relatorio_pagina_1.jpg', ...]
pdf_to_docx("relatorio.pdf")                         # -> relatorio.docx (editável)
image_to_pdf("foto.jpg")                             # -> foto.pdf
image_to_pdf(["pag1.jpg", "pag2.jpg"], "livro.pdf")  # -> livro.pdf (múltiplas páginas)
csv_to_json("dados.csv")                             # -> dados.json
csv_to_xlsx("dados.csv")                             # -> dados.xlsx
markdown_to_html("README.md")                        # -> README.html
```

## Dependências

```
pdf2image
openpyxl
markdown
Pillow
pdf2docx
```
Instale com `pip install -r requirements.txt`.

Além disso:
- `docx_to_pdf` requer o **LibreOffice** instalado (`soffice` no PATH)
  **ou**, como alternativa automática, o **Microsoft Word** instalado
  (Windows/Mac) com a dependência opcional `docx2pdf`:
  ```bash
  pip install docx2pdf
  ```
  A função detecta sozinha qual dos dois está disponível: tenta o
  LibreOffice primeiro e, se não encontrar, cai para o Word via `docx2pdf`.
- `pdf_to_images` requer o **Poppler** (`pdftoppm` no PATH) — no Ubuntu/Debian: `sudo apt install poppler-utils`; no Mac: `brew install poppler`. No Windows, baixe um build do Poppler (ex: `oschwartz10612/poppler-windows`) e adicione a pasta `bin` ao PATH.

## Rodando os testes

```bash
python3 tests/test_conversor.py
```
(8 testes automatizados cobrem CSV↔JSON/XLSX, Markdown→HTML e
image_to_pdf/pdf_to_docx, que não dependem de binários externos.
`docx_to_pdf` e `pdf_to_images` foram validadas manualmente, já que
dependem de LibreOffice/Poppler instalados na máquina.)

## Versionamento e branches

Segue [Versionamento Semântico](https://semver.org/lang/pt-BR/) e o
modelo **Gitflow** (`main`, `develop`, `feature/*`), com releases
marcadas por tags anotadas (`git tag -a`).

## Licença

MIT
