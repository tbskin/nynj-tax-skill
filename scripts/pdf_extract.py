import sys
import pdfplumber

def extract_text(pdf_path):
    try:
        text = []
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text.append(page_text)
        print("\n--- Page Break ---\n".join(text))
    except Exception as e:
        print(f"Error extracting text from {pdf_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_extract.py <path_to_pdf>")
        sys.exit(1)
    extract_text(sys.argv[1])
