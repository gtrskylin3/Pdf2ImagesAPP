import os
import fitz  # PyMuPDF
from pathlib import Path


def convert_pdf_to_jpg(pdf_file: bytes, save_dir: Path | str):
    """
    Convert a PDF file to JPG images, one JPG per page, saved in a folder named after the PDF.
    
    Args:
        pdf_path (str): Path to the PDF file
    
    Returns:
        list: List of paths to the created JPG files
    """
    # Get the directory and filename without extension
    pdf_filename = os.path.basename(pdf_path)
    pdf_name = os.path.splitext(pdf_filename)[0]
    
    # Create output directory named after the PDF file
    output_dir = os.path.join(save_dir, pdf_name)
    os.makedirs(output_dir, exist_ok=True)
    
    # Open the PDF
    pdf_document = fitz.open(pdf_path)
    
    jpg_paths = []
    for page_num in range(pdf_document.page_count):
        # Get the page
        page = pdf_document[page_num]
        
        # Convert the page to an image (pixmap)
        mat = fitz.Matrix(2.0, 2.0)  # Scale factor for better quality
        pix = page.get_pixmap(matrix=mat)
        
        # Create output filename: page_X.jpg inside the PDF-named folder
        jpg_filename = f"page_{page_num+1}.jpg"
        jpg_path = os.path.join(output_dir, jpg_filename)
        
        # Save the image
        pix.save(jpg_path)
        jpg_paths.append(jpg_path)
        print(f"Saved: {jpg_path}")
    
    # Close the PDF document
    pdf_document.close()
    
    return jpg_paths
