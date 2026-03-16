import PyPDF2

try:
    pdf = PyPDF2.PdfReader('Joel M.pdf')
    for i, page in enumerate(pdf.pages):
        text = page.extract_text()
        print(f"--- Page {i} text ---")
        print(text)
except Exception as e:
    print(f"Error: {e}")
