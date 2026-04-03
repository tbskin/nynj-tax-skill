import sys
import json
from pypdf import PdfReader, PdfWriter

def fill_pdf(input_pdf, output_pdf, json_data_path):
    try:
        # Load the JSON map of field_name -> value
        with open(json_data_path, 'r') as f:
            data = json.load(f)

        reader = PdfReader(input_pdf)
        writer = PdfWriter()

        # Add all pages and fill forms
        for page in reader.pages:
            writer.add_page(page)
        
        writer.update_page_form_field_values(
            writer.pages[0], # Usually pypdf can update fields across the whole document 
            data,
            auto_regenerate=True
        )

        # For completeness, apply to all pages just in case pypdf drops mapping
        for i in range(len(writer.pages)):
            writer.update_page_form_field_values(writer.pages[i], data)

        with open(output_pdf, "wb") as f:
            writer.write(f)
            
        print(f"Successfully wrote filled PDF to {output_pdf}")
    except Exception as e:
        print(f"Error filling PDF {input_pdf}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python pdf_fill.py <input_pdf> <output_pdf> <json_data_path>")
        sys.exit(1)
    fill_pdf(sys.argv[1], sys.argv[2], sys.argv[3])
