import fitz


def reader(pdf_path: str) -> str:
    try:
        document = fitz.open(pdf_path)
    except Exception as e:
        raise Exception(f"Unable to Open PDf: {e}")
    
    full_text = ""

    for page_num in range(document.page_count):
        page = document.load_page(page_num)
        page_text = page.get_text("text")
        if not isinstance(page_text, str):
            raise TypeError(f"Expected text from PDF page {page_num + 1}")
        full_text += page_text

    document.close()

    return full_text