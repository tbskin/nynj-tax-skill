import sys
import json
from pypdf import PdfReader

def discover_fields(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        fields = reader.get_fields()
        
        output = {}
        if fields:
            for field_name, field_data in fields.items():
                field_type = field_data.get('/FT', '')
                field_alt = field_data.get('/TU', '')  # tooltip/alternative text which often has line numbers
                output[field_name] = {
                    "type": str(field_type).replace('/', ''),
                    "description": str(field_alt)
                }
        print(json.dumps(output, indent=2))
    except Exception as e:
        print(f"Error discovering fields in {pdf_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_discover.py <path_to_blank_pdf>")
        sys.exit(1)
    discover_fields(sys.argv[1])
