import os
import re
import shutil
import fitz  # This is PyMuPDF
import pytesseract
from PIL import Image
import io

# --- CONFIGURATION ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FOLDER = os.path.join(BASE_DIR, "Input")
ARCHIVE_FOLDER = os.path.join(BASE_DIR, "Archive")

# Point to your Tesseract engine
TESSERACT_EXE = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
pytesseract.pytesseract.tesseract_cmd = TESSERACT_EXE

# Tell Tesseract where its data is to avoid the 'eng' error
os.environ['TESSDATA_PREFIX'] = r'C:\Program Files\Tesseract-OCR\tessdata'

def extract_order_info(text):
    pattern = r"(?:Order|ID|No|Num|#)[:\s.]{1,3}([A-Z0-9-]+)"
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(0) if match else "Order ID not found"

def process_next_file():
    if not os.path.exists(INPUT_FOLDER): os.makedirs(INPUT_FOLDER)
    if not os.path.exists(ARCHIVE_FOLDER): os.makedirs(ARCHIVE_FOLDER)
    
    files = [f for f in os.listdir(INPUT_FOLDER) if f.lower().endswith('.pdf')]
    if not files:
        print("📂 No PDFs found in Input folder.")
        return

    target_file = files[0]
    full_path = os.path.join(INPUT_FOLDER, target_file)
    print(f"📄 Processing: {target_file}")

    os.startfile(full_path)

    try:
        # --- NEW PYMUPDF METHOD (NO POPPLER NEEDED) ---
        print("Converting PDF to images...")
        doc = fitz.open(full_path)
        raw_text = ""

        for page_index in range(len(doc)):
            print(f"Scanning page {page_index + 1}...")
            page = doc.load_page(page_index)
            
            # Render page to a high-res image (pixmap)
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2)) 
            
            # Convert pixmap to PIL Image for Tesseract
            img_data = pix.tobytes("png")
            img = Image.open(io.BytesIO(img_data))
            
            # OCR the image
            raw_text += pytesseract.image_to_string(img)
        doc.close()
        
        # --- EXTRACTION & SAVING ---
        extracted_val = extract_order_info(raw_text)
        output_note = os.path.join(BASE_DIR, "extracted_result.txt")
        
        with open(output_note, "w", encoding="utf-8") as f:
            f.write(f"RESULT: {extracted_val}\n\nFULL TEXT:\n{raw_text}")
        
        print(f"✅ Opening Notepad...")
        os.system(f'start notepad.exe "{output_note}"')

        shutil.move(full_path, os.path.join(ARCHIVE_FOLDER, target_file))
        print(f"📦 Moved to Archive.")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    process_next_file()