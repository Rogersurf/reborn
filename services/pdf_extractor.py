# app/services/pdf_extractor.py

import pdfplumber

class PDFExtractor:

    def extract(self, file):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
        return text