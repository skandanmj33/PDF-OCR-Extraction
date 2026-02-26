import os
import subprocess
import pytesseract
from pdf2image import convert_from_path
from PIL import Image

# --- CONFIGURATION ---
# Change these paths to match your installation
TESSERACT_PATH = r'C:\\Program Files\\Tesseract-OCR\\tesseract.exe'
POPPLER_PATH = r'C:\\Your\\Path\\To\\poppler-xx\\Library\\bin'
# ---------------------

pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

def process_pdf(pdf_file):
    # 1. Open the PDF visually for the user
    print(f"Opening {pdf_file} for viewing...")
    os.startfile(pdf_file)

    # 2. Extract text using OCR
    print("Performing OCR extraction... please wait.")
    try:
        pages = convert_from_path(pdf_file, 300, poppler_path=POPPLER_PATH)
        full_text = ""
        
        for i, page in enumerate(pages):
            text = pytesseract.image_to_string(page)
            full_text += f"--- Page {i+1} ---\n{text}\n\n"
        
        # 3. Save to a temporary file and open in Notepad
        output_file = "extracted_content.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(full_text)
        
        print(f"Extraction complete. Opening Notepad...")
        subprocess.run(["notepad.exe", output_file])

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        process_pdf(sys.argv[1])
    else:
        print("Usage: python extract_pdf.py <path_to_pdf>")