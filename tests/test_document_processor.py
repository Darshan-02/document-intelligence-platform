
from app.services.document_processor import extract_text
from docx import Document
from pypdf import PdfWriter


def test_extract_text_from_txt(tmp_path):

    sample_file = tmp_path / "sample.txt"

    sample_file.write_text(
        "This is my first document processing test.",
        encoding="utf-8"
    )

    result = extract_text(str(sample_file))

    assert result == "This is my first document processing test."

def test_extract_text_from_docx(tmp_path):

    sample_file = tmp_path / "sample.docx"

    document = Document()
    document.add_paragraph("This is a sample Word document.")
    document.save(sample_file)

    result = extract_text(str(sample_file))

    assert "This is a sample Word document." in result

def test_extract_text_from_pdf(tmp_path):

    sample_file = tmp_path / "sample.pdf"

    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)

    with open(sample_file, "wb") as file:
        writer.write(file)

    result = extract_text(str(sample_file))

    assert result == ""