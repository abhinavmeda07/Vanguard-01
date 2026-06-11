import pypdf

def extract_text_from_pdf(pdf_path):
    print(f"[LOG] Opening file: {pdf_path}")
    try:
        # Open the PDF file
        reader = pypdf.PdfReader(pdf_path)
        
        # Initialize an empty string to hold the text
        full_text = ""
        
        # Loop through every page and extract text
        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                full_text += text + "\n"
            else:
                print(f"[WARNING] Could not extract text from page {page_num + 1}")
        
        return full_text

    except Exception as e:
        return f"[ERROR] Failed to read PDF: {str(e)}"

if __name__ == "__main__":
    # Test path - Expects a real resume PDF named 'sample_resume.pdf' in the same folder
    target_pdf = "sample_resume.pdf" 
    
    print("--- STARTING EXTRACTION ---")
    extracted_data = extract_text_from_pdf(target_pdf)
    
    print("\n--- EXTRACTED TEXT RESULT ---")
    print(extracted_data)
    print("----------------------------")

