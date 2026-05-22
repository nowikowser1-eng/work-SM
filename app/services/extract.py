from pathlib import Path
import pdfplumber, pytesseract
from PIL import Image
from docx import Document
import openpyxl

def extract_text(path: str) -> str:
    p=Path(path)
    ext=p.suffix.lower()
    if ext==".pdf":
        txt=""
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages[:20]: txt += (page.extract_text() or "") + "\n"
        return txt.strip()
    if ext==".docx":
        return "\n".join(x.text for x in Document(path).paragraphs)
    if ext==".xlsx":
        wb=openpyxl.load_workbook(path, data_only=True)
        out=[]
        for ws in wb.worksheets:
            for row in ws.iter_rows(values_only=True): out.append(" ".join(str(c or "") for c in row))
        return "\n".join(out)
    if ext in (".jpg", ".jpeg", ".png"):
        return pytesseract.image_to_string(Image.open(path), lang="rus+eng")
    return ""
