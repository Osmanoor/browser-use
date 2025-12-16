"""Helper to extract text from PDF for quiz solutions"""
import PyPDF2
from pathlib import Path


def extract_pdf_text(pdf_path: str) -> str:
    """Extract all text from a PDF file"""
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page_num, page in enumerate(pdf_reader.pages, 1):
                text += f"\n--- Page {page_num} ---\n"
                text += page.extract_text()
            return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""


def format_quiz_solutions(pdf_text: str) -> str:
    """Format extracted PDF text for better readability"""
    if not pdf_text:
        return "No quiz solutions available."
    
    return f"""
QUIZ SOLUTIONS REFERENCE:
========================
{pdf_text}
========================
Use the above solutions to answer the quiz questions accurately.
"""
