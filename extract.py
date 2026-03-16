import PyPDF2

def extract_links(pdf_path):
    print("Extracting links from:", pdf_path)
    links = []
    try:
        with open(pdf_path, 'rb') as file:
            pdf = PyPDF2.PdfReader(file)
            for page_num in range(len(pdf.pages)):
                page = pdf.pages[page_num]
                if '/Annots' in page:
                    annots = page['/Annots']
                    for annot_ref in annots:
                        try:
                            annot = annot_ref.get_object()
                            if '/A' in annot and '/URI' in annot['/A']:
                                uri = annot['/A']['/URI']
                                rect = annot['/Rect']
                                # Extremely rough heuristic: mapping y pos to roughly where the links are
                                links.append({"uri": uri, "rect": rect})
                        except Exception as e:
                            pass
    except Exception as e:
        print("Error:", e)
    
    # Sort by Y ascending (from top to bottom of page, usually PDF rects are from bottom)
    links.sort(key=lambda x: x['rect'][1], reverse=True)
    for i, l in enumerate(links):
        print(f"Link {i}: {l['uri']}")

extract_links("Joel M.pdf")
