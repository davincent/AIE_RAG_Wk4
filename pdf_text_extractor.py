import re
import os
from pathlib import Path

def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file and save it to Selected_Document.txt
    
    Args:
        pdf_path (str): Path to the PDF file
        
    Returns:
        str: Combined text from all pages of the PDF, or empty string if failed
    """
    try:
        # Try PyPDF2 first
        try:
            import PyPDF2
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Check if PDF is encrypted
                if pdf_reader.is_encrypted:
                    print(f"Error: PDF file '{pdf_path}' is encrypted and cannot be read.")
                    return ""
                
                # Extract text from all pages
                all_text = []
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()
                    if text:
                        all_text.append(text)
                
                combined_text = '\n'.join(all_text)
                
        except ImportError:
            # Fallback to pdfminer.six if PyPDF2 is not available
            try:
                from pdfminer.high_level import extract_text
                print("PyPDF2 not found, using pdfminer.six...")
                combined_text = extract_text(pdf_path)
                
            except ImportError:
                print("Error: Neither PyPDF2 nor pdfminer.six is installed.")
                print("Please install one of them using:")
                print("  pip install PyPDF2")
                print("  or")
                print("  pip install pdfminer.six")
                return ""
        
        # Collapse extra whitespace
        # Replace multiple spaces with single space
        combined_text = re.sub(r' +', ' ', combined_text)
        # Replace multiple newlines with double newline (paragraph separation)
        combined_text = re.sub(r'\n+', '\n\n', combined_text)
        # Strip leading/trailing whitespace
        combined_text = combined_text.strip()
        
        # Write to Selected_Document.txt
        try:
            with open('Selected_Document.txt', 'w', encoding='utf-8') as output_file:
                output_file.write(combined_text)
            
            print(f"Success: Text extracted from '{pdf_path}' and saved to 'Selected_Document.txt'")
            print(f"Total characters extracted: {len(combined_text)}")
            
        except Exception as write_error:
            print(f"Error: Could not write to Selected_Document.txt - {write_error}")
            return ""
            
        return combined_text
        
    except FileNotFoundError:
        print(f"Error: PDF file '{pdf_path}' not found.")
        return ""
    except PermissionError:
        print(f"Error: Permission denied when trying to access '{pdf_path}'.")
        return ""
    except Exception as e:
        print(f"Error: Could not read PDF file '{pdf_path}' - {e}")
        return ""

def main():
    """
    Main function to demonstrate PDF text extraction
    """
    # Replace these with your actual PDF path and filename
    pdf_filename = "CRV_users_manual.pdf"  # Insert your PDF filename here
    pdf_path = "/home/davin/AIE_RAG_Wk4/"      # Insert your PDF path here
    
    # Construct full path
    full_pdf_path = os.path.join(pdf_path, pdf_filename)
    
    # Alternative: If PDF is in the same directory as this script
    # full_pdf_path = pdf_filename
    
    print(f"Attempting to extract text from: {full_pdf_path}")
    
    # Check if file exists before processing
    if not os.path.exists(full_pdf_path):
        print(f"Warning: File '{full_pdf_path}' does not exist.")
        print("Please update the pdf_filename and pdf_path variables in main() function.")
        return
    
    # Extract text from PDF
    extracted_text = extract_text_from_pdf(full_pdf_path)
    
    if extracted_text:
        print("\nFirst 200 characters of extracted text:")
        print("-" * 50)
        print(extracted_text[:200] + "..." if len(extracted_text) > 200 else extracted_text)
    else:
        print("No text was extracted from the PDF.")

if __name__ == '__main__':
    main()