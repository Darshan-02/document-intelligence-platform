
from app.services.text_processor import clean_text


def test_clean_text_removes_extra_spaces():
    text = "   Hello     World   "

    result = clean_text(text)

    assert result == "Hello World"


def test_clean_text_preserves_paragraphs():
    text = "First paragraph.\n\nSecond paragraph."

    result = clean_text(text)

    assert result == "First paragraph.\n\nSecond paragraph."


def test_clean_text_removes_excessive_newlines():
    text = "First paragraph.\n\n\n\nSecond paragraph."

    result = clean_text(text)

    assert result == "First paragraph.\n\nSecond paragraph."


def test_clean_text_removes_null_characters():
    text = "Hello\x00 World"

    result = clean_text(text)

    assert result == "Hello World"


def test_clean_text_handles_empty_input():
    assert clean_text("") == ""


def test_clean_text_normalizes_line_endings():
    text = "First line.\r\nSecond line.\rThird line."

    result = clean_text(text)

    assert result == "First line.\nSecond line.\nThird line."


def test_clean_text_normalizes_unicode():
    text = "ＡＩ"

    result = clean_text(text)

    assert result == "AI"
