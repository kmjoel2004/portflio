import PyPDF2
import json

def get_links_with_text():
    pdf = PyPDF2.PdfReader('Joel M.pdf')
    results = []
    for i, page in enumerate(pdf.pages):
        text = page.extract_text()
        annots = page.get('/Annots', [])
        page_links = []
        for annot in annots:
            obj = annot.get_object()
            if '/A' in obj and '/URI' in obj['/A']:
                uri = obj['/A']['/URI']
                rect = [float(x) for x in obj['/Rect']]
                page_links.append({'uri': uri, 'rect': rect})
        results.append({'page': i, 'text': text, 'links': page_links})
    
    with open('full_mapping.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)

if __name__ == '__main__':
    get_links_with_text()
