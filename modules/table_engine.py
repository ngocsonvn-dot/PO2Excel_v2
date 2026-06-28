"""
Table Extraction Engine
Sprint 3 - Commit 1
"""

import pdfplumber


class TableEngine:
    """
    Engine dùng để trích xuất bảng từ PDF.
    """

    def __init__(self):
        pass

    def extract_tables(self, pdf_path):
        """
        Trả về toàn bộ bảng tìm được trong PDF.
        """

        all_tables = []

        with pdfplumber.open(pdf_path) as pdf:

            for page_index, page in enumerate(pdf.pages, start=1):

                tables = page.extract_tables()

                all_tables.append(
                    {
                        "page": page_index,
                        "table_count": len(tables),
                        "tables": tables
                    }
                )

        return all_tables