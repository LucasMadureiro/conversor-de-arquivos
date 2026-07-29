import sys
import os
import csv
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from conversor import csv_to_json, csv_to_xlsx, markdown_to_html, image_to_pdf, pdf_to_docx


def _criar_imagem_temp(nome="conversor_teste_img.jpg"):
    from PIL import Image
    caminho = os.path.join(tempfile.gettempdir(), nome)
    img = Image.new("RGB", (100, 100), color=(120, 180, 220))
    img.save(caminho)
    return caminho


def _criar_csv_temp():
    caminho = os.path.join(tempfile.gettempdir(), "conversor_teste.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["nome", "idade"])
        escritor.writerow(["Ana", "30"])
        escritor.writerow(["Bruno", "25"])
    return caminho


def test_csv_to_json():
    caminho = _criar_csv_temp()
    saida = csv_to_json(caminho)
    assert os.path.isfile(saida)

    import json
    with open(saida, encoding="utf-8") as f:
        dados = json.load(f)
    assert dados[0]["nome"] == "Ana"
    assert dados[1]["idade"] == "25"


def test_csv_to_xlsx():
    caminho = _criar_csv_temp()
    saida = csv_to_xlsx(caminho)
    assert os.path.isfile(saida)


def test_markdown_to_html():
    caminho = os.path.join(tempfile.gettempdir(), "conversor_teste.md")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("# Titulo\n\nTexto **negrito**.")
    saida = markdown_to_html(caminho)
    assert os.path.isfile(saida)
    with open(saida, encoding="utf-8") as f:
        conteudo = f.read()
    assert "<h1>Titulo</h1>" in conteudo
    assert "<strong>negrito</strong>" in conteudo


def test_csv_to_json_arquivo_inexistente():
    try:
        csv_to_json("nao_existe.csv")
        assert False, "deveria ter lançado FileNotFoundError"
    except FileNotFoundError:
        pass


def test_image_to_pdf_uma_imagem():
    caminho_img = _criar_imagem_temp()
    saida = image_to_pdf(caminho_img)
    assert os.path.isfile(saida)


def test_image_to_pdf_multiplas_imagens():
    img1 = _criar_imagem_temp("conversor_teste_img1.jpg")
    img2 = _criar_imagem_temp("conversor_teste_img2.jpg")
    saida = os.path.join(tempfile.gettempdir(), "conversor_teste_multi.pdf")
    resultado = image_to_pdf([img1, img2], saida)
    assert os.path.isfile(resultado)

    from pypdf import PdfReader
    leitor = PdfReader(resultado)
    assert len(leitor.pages) == 2


def test_image_to_pdf_arquivo_inexistente():
    try:
        image_to_pdf("nao_existe.jpg")
        assert False, "deveria ter lançado FileNotFoundError"
    except FileNotFoundError:
        pass


def test_pdf_to_docx():
    caminho_img = _criar_imagem_temp("conversor_teste_pdf2docx.jpg")
    caminho_pdf = image_to_pdf(caminho_img)
    saida = pdf_to_docx(caminho_pdf)
    assert os.path.isfile(saida)


if __name__ == "__main__":
    testes = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    falhas = 0
    for teste in testes:
        try:
            teste()
            print(f"OK   - {teste.__name__}")
        except Exception as e:
            falhas += 1
            print(f"FAIL - {teste.__name__}: {e}")
    total = len(testes)
    print(f"\n{total - falhas}/{total} testes passaram.")
    sys.exit(1 if falhas else 0)
