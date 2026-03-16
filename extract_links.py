import PyPDF2
pdf = PyPDF2.PdfReader('Joel M.pdf')
for i, page in enumerate(pdf.pages):
    if '/Annots' in page:
        for annot in page['/Annots']:
            obj = annot.get_object()
            if '/A' in obj and '/URI' in obj['/A']:
                print(f"Page {i} Y {obj['/Rect'][1]}: {obj['/A']['/URI']}")
