import pdfplumber
from modules.text_normalizer import TextNormalizer

class PDFEngine:

    def __init__(self, file_path):
        self.file_path = file_path
        self.pdf = None
        self.normalizer = TextNormalizer()

    def load(self):
        self.pdf = pdfplumber.open(self.file_path)
        return self

    def extract_pages(self):
        pages = []

        for i, page in enumerate(self.pdf.pages):
            text = page.extract_text()

            pages.append({
                "page": i + 1,
                "raw": text,
                "clean": self.normalizer.clean(text or "")
            })

        return pages

    def to_structured(self):
        pages = self.extract_pages()

        full_text = " ".join([p["clean"] for p in pages])

        return {
            "po_no": self.normalizer.extract_po_number(full_text),
            "total": self.normalizer.extract_total(full_text),
            "pages": len(pages),
            "pages_data": pages
        }