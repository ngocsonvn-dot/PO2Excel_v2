import re

class TextNormalizer:

    def clean(self, text: str) -> str:
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def extract_po_number(self, text: str):
        match = re.search(r'P/O No\.?:?\s*([A-Z0-9\-]+)', text)
        return match.group(1) if match else None

    def extract_total(self, text: str):
        match = re.search(r'GRAND TOTAL.*?([\d,]+)', text)
        if match:
            return int(match.group(1).replace(",", ""))
        return None