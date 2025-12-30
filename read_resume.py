import pypdfium2 as pdfium

def read_pdf(file_path: str) -> str:
    """Reads a PDF file and extracts text from all pages."""
    pdf = pdfium.PdfDocument(file_path)
    full_text = []
    
    for i in range(len(pdf)):
        page = pdf.get_page(i)
        text_page = page.get_textpage()
        text = text_page.get_text_bounded()
        full_text.append(text)
        
    return "\n".join(full_text)

if __name__ == "__main__":
    file_path = "Aarav_Patel_Resume.pdf"
    try:
        content = read_pdf(file_path)
        print("--- Resume Content ---")
        print(content)
        print("--- End of Content ---")
    except Exception as e:
        print(f"Error reading PDF: {e}")
